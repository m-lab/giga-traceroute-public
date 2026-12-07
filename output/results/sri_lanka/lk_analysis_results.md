# Sri Lanka School Traceroute Analysis Results

**Country:** Sri Lanka (LK)  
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
| School measurements | 5,375 | 14,798 | 13,424 | 18,067 | 23,692 | 67,308 | 87,265 | 29,714 | 25,002 | 29,694 | 10,953 | 11,805 | 23,400 | 16,480 | 26,839 | 20,858 | 30,059 | 10,453 | 66,106 | 46,438 | 91,125 | 10,880 | 6,704 |
| …with a usable traceroute | 5,375 (100.0%) | 14,798 (100.0%) | 13,424 (100.0%) | 18,067 (100.0%) | 23,692 (100.0%) | 67,308 (100.0%) | 87,265 (100.0%) | 29,714 (100.0%) | 25,002 (100.0%) | 29,694 (100.0%) | 10,953 (100.0%) | 11,805 (100.0%) | 23,400 (100.0%) | 16,480 (100.0%) | 26,839 (100.0%) | 20,858 (100.0%) | 30,059 (100.0%) | 10,453 (100.0%) | 66,106 (100.0%) | 46,438 (100.0%) | 91,125 (100.0%) | 10,880 (100.0%) | 6,704 (100.0%) |
| Total rows | 5,375 | 14,798 | 13,424 | 18,067 | 23,692 | 67,308 | 87,265 | 29,714 | 25,002 | 29,694 | 10,953 | 11,805 | 23,400 | 16,480 | 26,839 | 20,858 | 30,059 | 10,453 | 66,106 | 46,438 | 91,125 | 10,880 | 6,704 |
| Unique school IPs | 530 | 1,070 | 923 | 1,400 | 1,531 | 3,225 | 5,067 | 3,905 | 4,679 | 4,825 | 2,509 | 3,001 | 5,244 | 4,175 | 6,188 | 5,156 | 6,796 | 3,004 | 18,347 | 16,176 | 27,706 | 4,813 | 4,139 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 258 | 786 | 2,135 | 1,876 | 3,379 | 2,975 | 3,866 | 1,529 | 24,682 | 19,203 | 34,055 | 3,438 | 3,570 |
| …from schools geolocated abroad | 0 | 33 | 0 | 0 | 0 | 121 | 69 | 46 | 9 | 8 | 0 | 11 | 177 | 15 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 5,375 | 14,798 | 13,424 | 18,067 | 23,692 | 67,308 | 87,265 | 29,714 | 25,002 | 29,694 | 10,224 | 9,045 | 14,938 | 9,087 | 13,381 | 9,433 | 13,659 | 2,413 | 564 | 0 | 0 | 0 | 0 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

> **July 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-07, so this period is filtered with the IPs listed through 2026-06. Schools that changed address since then are not counted.

> **August 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-08, so this period is filtered with the IPs listed through 2026-06. Schools that changed address since then are not counted.

> **September 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-09, so this period is filtered with the IPs listed through 2026-06. Schools that changed address since then are not counted.

> **October 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-10, so this period is filtered with the IPs listed through 2026-06. Schools that changed address since then are not counted.

> **November 2026 has no school-IP list of its own.** GIGA's school-IP table has nothing for 2026-11, so this period is filtered with the IPs listed through 2026-06. Schools that changed address since then are not counted.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 56 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 57 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 61 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bom02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cok138754 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 58,685 | 42,748 | 59,956 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 88.8% | 92.1% | 65.8% | 0.0% | 0.0% |
| del04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dub01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra03 | -- | -- | -- | -- | -- | 11 | 12 | 1 | 1 | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra04 | -- | -- | -- | -- | -- | -- | 7 | 5 | 3 | -- | -- | 1 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra08 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 1 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra174 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra54825 | -- | -- | -- | -- | -- | -- | 15 | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ixe136308 | -- | -- | -- | -- | -- | -- | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ixm149251 | -- | -- | -- | -- | -- | -- | -- | -- | 897 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| lga06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% |
| lga08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| maa01 | 1,842 | 4,877 | 4,469 | 6,026 | 8,040 | 22,054 | 35,660 | 14,377 | 7,352 | 12,636 | 5,157 | 5,468 | 11,903 | 8,457 | 13,845 | 11,023 | 15,366 | 4,891 | 2,631 | 1,293 | 17,712 | 6,105 | 3,479 | 34.3% | 33.0% | 33.3% | 33.4% | 33.9% | 32.8% | 40.9% | 48.4% | 29.4% | 42.6% | 47.1% | 46.3% | 50.9% | 51.3% | 51.6% | 52.8% | 51.1% | 46.8% | 4.0% | 2.8% | 19.4% | 56.1% | 51.9% |
| maa02 | 1,765 | 4,955 | 4,554 | 6,195 | 7,972 | 22,440 | 15,912 | 373 | 6,444 | 1,497 | 485 | -- | -- | -- | -- | -- | -- | 1,102 | 2,766 | 988 | 1 | -- | -- | 32.8% | 33.5% | 33.9% | 34.3% | 33.6% | 33.3% | 18.2% | 1.3% | 25.8% | 5.0% | 4.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 10.5% | 4.2% | 2.1% | 0.0% | 0.0% | 0.0% |
| maa03 | 1,768 | 4,933 | 4,401 | 5,846 | 7,680 | 22,693 | 35,619 | 14,917 | 8,452 | 13,298 | 5,228 | 6,326 | 11,320 | 8,008 | 12,994 | 9,832 | 14,693 | 4,460 | 2,005 | 1,406 | 13,449 | 4,763 | 3,184 | 32.9% | 33.3% | 32.8% | 32.4% | 32.4% | 33.7% | 40.8% | 50.2% | 33.8% | 44.8% | 47.7% | 53.6% | 48.4% | 48.6% | 48.4% | 47.1% | 48.9% | 42.7% | 3.0% | 3.0% | 14.8% | 43.8% | 47.5% |
| maa45117 | -- | -- | -- | -- | -- | -- | -- | -- | 315 | 1,903 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 6.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9 | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 9 | -- | -- | 2 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mnl01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ord03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| par05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin01 | -- | 33 | -- | -- | -- | 70 | 20 | 23 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin03 | -- | -- | -- | -- | -- | 17 | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin54825 | -- | -- | -- | -- | -- | 23 | 10 | 14 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sxv134863 | -- | -- | -- | -- | -- | -- | -- | -- | 71 | 360 | 83 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 1.2% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| trv132976 | -- | -- | -- | -- | -- | -- | -- | -- | 1,462 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 5.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yyz03 | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yyz06 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 4,487 | 413 | 11,455 | 694 | 9,309 | 591 | 14,741 | 913 | 19,884 | 1,062 | 54,049 | 1,936 | 67,798 | 2,883 | 23,485 | 2,270 | 19,796 | 2,589 | 23,548 | 2,649 | 7,850 | 1,527 | 6,973 | 1,743 | 15,811 | 2,882 | 11,184 | 2,341 | 19,178 | 3,435 | 14,906 | 2,847 | 21,567 | 3,552 | 9,223 | 2,093 | 49,563 | 9,335 | 31,976 | 7,948 | 67,775 | 14,339 | 9,059 | 3,329 | 5,614 | 3,077 |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 616 | 81 | 1,571 | 247 | 1,773 | 220 | 2,114 | 344 | 2,240 | 354 | 5,882 | 749 | 7,450 | 1,275 | 2,257 | 939 | 2,302 | 1,268 | 2,525 | 1,194 | 1,033 | 514 | 1,511 | 750 | 2,899 | 1,439 | 2,201 | 1,128 | 3,157 | 1,738 | 2,703 | 1,509 | 3,875 | 2,120 | 802 | 586 | 11,566 | 6,487 | 9,987 | 5,759 | 15,810 | 9,268 | 1,172 | 951 | 786 | 769 |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake Mawa. | 91 | 18 | 552 | 64 | 1,140 | 56 | 563 | 70 | 599 | 59 | 4,946 | 411 | 7,918 | 666 | 3,051 | 554 | 2,170 | 617 | 2,785 | 771 | 1,772 | 405 | 2,757 | 435 | 3,477 | 773 | 2,449 | 600 | 3,589 | 860 | 2,496 | 647 | 3,326 | 918 | 347 | 279 | 4,122 | 2,146 | 3,233 | 1,904 | 5,711 | 3,155 | 512 | 422 | 236 | 228 |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka (Pri. | 49 | 4 | 597 | 32 | 665 | 41 | 430 | 47 | 367 | 22 | 1,197 | 67 | 2,173 | 138 | 560 | 75 | 231 | 71 | 329 | 85 | 156 | 28 | 297 | 36 | 581 | 70 | 428 | 66 | 705 | 99 | 579 | 103 | 988 | 132 | 10 | 4 | 518 | 234 | 588 | 250 | 751 | 386 | 71 | 58 | 34 | 33 |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 132 | 14 | 590 | 32 | 537 | 15 | 219 | 26 | 602 | 34 | 1,108 | 58 | 1,741 | 96 | 295 | 59 | 483 | 128 | 499 | 125 | 142 | 35 | 256 | 36 | 455 | 79 | 203 | 38 | 210 | 56 | 171 | 49 | 303 | 74 | 71 | 42 | 330 | 141 | 473 | 221 | 836 | 439 | 52 | 42 | 23 | 22 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 4 | 178 | 93 | 242 | 119 | 14 | 11 | 11 | 10 |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 177 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | -- | -- | 33 | 1 | -- | -- | -- | -- | -- | -- | 121 | 3 | 62 | 3 | 46 | 4 | 9 | 2 | -- | -- | -- | -- | 11 | 1 | -- | -- | 15 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS132124](https://asrank.caida.org/asns/132124) | Information and Communication Technolog. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | 105 | 1 | 9 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | -- | -- | -- | -- | -- | -- |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11 | 4 | 11 | 3 | 11 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS8560](https://asrank.caida.org/asns/8560) | 1&1 Internet SE | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS5650](https://asrank.caida.org/asns/5650) | Frontier Communications of America, Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS55836](https://asrank.caida.org/asns/55836) | Reliance Jio Infocomm Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS17665](https://asrank.caida.org/asns/17665) | AS Number of Indusind Media and communi. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS45284](https://asrank.caida.org/asns/45284) | Wireline Solution India Pvt Ltd. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 17 autonomous systems connected by 29 observed edges, built from 5,242 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 69 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 29 | 5,242 |
| AS-city | 69 | 99 | 5,256 |
- IXP nodes in AS-city graph: **1**

### February 2025

The AS-level graph for this period contains 18 autonomous systems connected by 32 observed edges, built from 14,345 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 91 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 32 | 14,345 |
| AS-city | 91 | 146 | 14,484 |
- IXP nodes in AS-city graph: **2**

### March 2025

The AS-level graph for this period contains 19 autonomous systems connected by 46 observed edges, built from 12,947 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 106 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 46 | 12,947 |
| AS-city | 106 | 178 | 13,232 |
- IXP nodes in AS-city graph: **3**

### April 2025

The AS-level graph for this period contains 19 autonomous systems connected by 37 observed edges, built from 17,771 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 84 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 37 | 17,771 |
| AS-city | 84 | 131 | 17,882 |
- IXP nodes in AS-city graph: **2**

### May 2025

The AS-level graph for this period contains 20 autonomous systems connected by 42 observed edges, built from 23,479 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 112 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 42 | 23,479 |
| AS-city | 112 | 167 | 23,617 |
- IXP nodes in AS-city graph: **2**

### June 2025

The AS-level graph for this period contains 24 autonomous systems connected by 47 observed edges, built from 65,659 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 135 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 47 | 65,659 |
| AS-city | 135 | 214 | 66,862 |
- IXP nodes in AS-city graph: **3**

### July 2025

The AS-level graph for this period contains 26 autonomous systems connected by 61 observed edges, built from 85,692 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 150 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 61 | 85,692 |
| AS-city | 150 | 246 | 86,754 |
- IXP nodes in AS-city graph: **4**

### August 2025

The AS-level graph for this period contains 24 autonomous systems connected by 55 observed edges, built from 29,573 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 191 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 55 | 29,573 |
| AS-city | 191 | 294 | 29,586 |
- IXP nodes in AS-city graph: **2**

### September 2025

The AS-level graph for this period contains 32 autonomous systems connected by 68 observed edges, built from 24,597 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 154 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 32 | 68 | 24,597 |
| AS-city | 154 | 274 | 24,817 |
- IXP nodes in AS-city graph: **6**

### October 2025

The AS-level graph for this period contains 35 autonomous systems connected by 79 observed edges, built from 29,586 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 181 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 35 | 79 | 29,586 |
| AS-city | 181 | 316 | 29,642 |
- IXP nodes in AS-city graph: **7**

### November 2025

The AS-level graph for this period contains 18 autonomous systems connected by 47 observed edges, built from 10,880 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 119 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 47 | 10,880 |
| AS-city | 119 | 234 | 10,894 |
- IXP nodes in AS-city graph: **6**

### December 2025

The AS-level graph for this period contains 21 autonomous systems connected by 56 observed edges, built from 11,643 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 97 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 56 | 11,643 |
| AS-city | 97 | 240 | 11,644 |
- IXP nodes in AS-city graph: **4**

### January 2026

The AS-level graph for this period contains 26 autonomous systems connected by 61 observed edges, built from 23,104 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 201 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 61 | 23,104 |
| AS-city | 201 | 436 | 23,108 |
- IXP nodes in AS-city graph: **4**

### February 2026

The AS-level graph for this period contains 24 autonomous systems connected by 54 observed edges, built from 16,327 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 190 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 54 | 16,327 |
| AS-city | 190 | 443 | 16,478 |
- IXP nodes in AS-city graph: **3**

### March 2026

The AS-level graph for this period contains 19 autonomous systems connected by 51 observed edges, built from 26,520 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 242 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 51 | 26,520 |
| AS-city | 242 | 554 | 26,529 |
- IXP nodes in AS-city graph: **3**

### April 2026

The AS-level graph for this period contains 20 autonomous systems connected by 54 observed edges, built from 20,518 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 95 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 54 | 20,518 |
| AS-city | 95 | 240 | 20,521 |
- IXP nodes in AS-city graph: **2**

### May 2026

The AS-level graph for this period contains 20 autonomous systems connected by 52 observed edges, built from 29,657 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 98 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 52 | 29,657 |
| AS-city | 98 | 268 | 30,043 |
- IXP nodes in AS-city graph: **4**

### June 2026

The AS-level graph for this period contains 22 autonomous systems connected by 61 observed edges, built from 10,290 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 112 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 61 | 10,290 |
| AS-city | 112 | 321 | 10,453 |
- IXP nodes in AS-city graph: **8**

### July 2026

The AS-level graph for this period contains 34 autonomous systems connected by 101 observed edges, built from 65,394 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 304 location-specific nodes, of which **11** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 34 | 101 | 65,394 |
| AS-city | 304 | 769 | 65,523 |
- IXP nodes in AS-city graph: **11**

### August 2026

The AS-level graph for this period contains 30 autonomous systems connected by 74 observed edges, built from 45,217 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 206 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 74 | 45,217 |
| AS-city | 206 | 517 | 45,239 |
- IXP nodes in AS-city graph: **8**

### September 2026

The AS-level graph for this period contains 30 autonomous systems connected by 94 observed edges, built from 88,960 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 229 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 94 | 88,960 |
| AS-city | 229 | 603 | 88,960 |
- IXP nodes in AS-city graph: **8**

### October 2026

The AS-level graph for this period contains 26 autonomous systems connected by 66 observed edges, built from 10,143 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 153 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 66 | 10,143 |
| AS-city | 153 | 312 | 10,143 |
- IXP nodes in AS-city graph: **5**

### November 2026

The AS-level graph for this period contains 28 autonomous systems connected by 59 observed edges, built from 5,298 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 176 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 59 | 5,298 |
| AS-city | 176 | 327 | 5,298 |
- IXP nodes in AS-city graph: **2**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **8.9 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,389 km (median 5,687 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.9 / 8.0 | 8.9 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5388.6 / 5687.4 | 5388.6 / 5687.4 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **8.8 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,488 km (median 5,687 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.8 / 8.0 | 8.8 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5487.5 / 5686.6 | 5487.5 / 5686.6 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **8.8 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,649 km (median 5,664 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.8 / 8.0 | 8.8 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5648.7 / 5664.4 | 5648.7 / 5664.4 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **9.0 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,450 km (median 5,662 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.0 / 8.0 | 9.0 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5449.7 / 5661.5 | 5449.7 / 5661.5 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **8.8 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,463 km (median 5,662 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.8 / 8.0 | 8.8 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5462.7 / 5662.0 | 5462.7 / 5662.0 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **8.6 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,645 km (median 5,667 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.6 / 8.0 | 8.6 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 5645.1 / 5667.4 | 5645.1 / 5667.4 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **9.0 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 5,559 km (median 5,681 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.0 / 8.0 | 9.0 / 8.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 5558.7 / 5681.4 | 5558.7 / 5681.4 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 4,991 km (median 5,663 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 8.0 | 9.4 / 8.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 4990.7 / 5662.8 | 4990.7 / 5662.8 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 5,571 km (median 5,705 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 8.0 | 9.1 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 5571.4 / 5704.8 | 5571.4 / 5704.8 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **9.6 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 5,111 km (median 5,696 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.6 / 8.0 | 9.6 / 8.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 5111.0 / 5696.5 | 5111.0 / 5696.5 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 7,206 km (median 5,884 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 9.0 | 9.4 / 9.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 7205.8 / 5884.0 | 7205.8 / 5884.0 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 9,385 km (median 5,683 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 10.0 | 9.5 / 10.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 9385.0 / 5683.3 | 9385.0 / 5683.3 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **9.5 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 9,650 km (median 5,705 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.5 / 10.0 | 9.5 / 10.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 9650.0 / 5704.8 | 9650.0 / 5704.8 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **9.3 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 9,654 km (median 5,704 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.3 / 9.0 | 9.3 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 9654.0 / 5704.2 | 9654.0 / 5704.2 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **9.3 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 9,482 km (median 5,717 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.3 / 9.0 | 9.3 / 9.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 9482.0 / 5716.8 | 9482.0 / 5716.8 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **10.3 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 12,411 km (median 7,746 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.3 / 10.0 | 10.3 / 10.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 12410.7 / 7746.1 | 12410.7 / 7746.1 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **11.2 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 14,018 km (median 17,034 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.2 / 10.0 | 11.2 / 10.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 14018.0 / 17033.7 | 14018.0 / 17033.7 |
| **Countries Traversed** | 3.3 / 4.0 | 3.3 / 4.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 14,125 km (median 17,243 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 10.0 | 11.1 / 10.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 14124.8 / 17242.6 | 14124.8 / 17242.6 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **8.8 IP hops** and cross **3.5 autonomous systems** on average. The mean geographic path distance is 11,082 km (median 16,342 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.8 / 9.0 | 8.8 / 9.0 |
| **AS Path Length** | 3.5 / 4.0 | 3.5 / 4.0 |
| **Geographic Distance (km)** | 11082.5 / 16342.4 | 11082.5 / 16342.4 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **9.4 IP hops** and cross **3.4 autonomous systems** on average. The mean geographic path distance is 9,840 km (median 8,119 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.4 / 10.0 | 9.4 / 10.0 |
| **AS Path Length** | 3.4 / 4.0 | 3.4 / 4.0 |
| **Geographic Distance (km)** | 9839.8 / 8118.8 | 9839.8 / 8118.8 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **10.7 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 8,173 km (median 5,896 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.7 / 11.0 | 10.7 / 11.0 |
| **AS Path Length** | 3.8 / 3.0 | 3.8 / 3.0 |
| **Geographic Distance (km)** | 8172.5 / 5895.6 | 8172.5 / 5895.6 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **11.2 IP hops** and cross **3.1 autonomous systems** on average. The mean geographic path distance is 8,030 km (median 5,755 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.2 / 11.0 | 11.2 / 11.0 |
| **AS Path Length** | 3.1 / 3.0 | 3.1 / 3.0 |
| **Geographic Distance (km)** | 8029.7 / 5755.3 | 8029.7 / 5755.3 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **10.6 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 6,363 km (median 4,824 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 10.6 / 12.0 | 10.6 / 12.0 |
| **AS Path Length** | 3.3 / 4.0 | 3.3 / 4.0 |
| **Geographic Distance (km)** | 6363.3 / 4823.8 | 6363.3 / 4823.8 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

With a crossing rate of $f_{\text{IXP}} = 3,314 / 5,375 = 61.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 61.7% of tests cross at least one IXP (3,314 / 5,375)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 1,842 |
| maa02 | 98.8% | 0.99 | 1,765 |
| maa03 | 88.8% | 0.89 | 1,768 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | **77.6%** | 49 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (77.6%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **66.5%** | 4,487 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (66.5%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | **60.6%** | 132 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (60.6%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 33.1% | 616 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (33.1%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 7.7% | 91 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (7.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 3,314 | SG | maa02, maa03 |

### February 2025

With a crossing rate of $f_{\text{IXP}} = 8,689 / 14,798 = 58.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 58.7% of tests cross at least one IXP (8,689 / 14,798)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 4,877 |
| maa02 | 89.9% | 0.90 | 4,955 |
| maa03 | 85.8% | 0.86 | 4,933 |
| sin01 | 0.0% | 0.00 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **66.6%** | 11,455 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (66.6%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 47.4% | 597 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (43.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.9%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 38.1% | 590 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.6%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 33.5% | 1,571 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (33.5%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 4.7% | 552 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (4.7%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 0.0% | 33 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 8,645 | SG | maa02, maa03 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 44 | DE | maa02 |

### March 2025

With a crossing rate of $f_{\text{IXP}} = 7,336 / 13,424 = 54.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 54.6% of tests cross at least one IXP (7,336 / 13,424)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 4,469 |
| maa02 | 85.3% | 0.85 | 4,554 |
| maa03 | 78.4% | 0.78 | 4,401 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **67.1%** | 9,309 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (67.1%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | **50.2%** | 665 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (39.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (11.0%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 42.3% | 537 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (29.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (13.0%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.6%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 29.7% | 1,773 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (29.7%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 0.0% | 1,140 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 7,193 | SG | maa02, maa03 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 143 | DE | maa02, maa03 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 3 | NL | maa03 |

### April 2025

With a crossing rate of $f_{\text{IXP}} = 10,861 / 18,067 = 60.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 60.1% of tests cross at least one IXP (10,861 / 18,067)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 6,026 |
| maa02 | 93.9% | 0.94 | 6,195 |
| maa03 | 86.3% | 0.86 | 5,846 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **66.1%** | 14,741 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (66.1%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 46.0% | 430 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (45.1%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.9%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 39.7% | 2,114 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (39.7%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 38.8% | 219 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (38.8%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 0.0% | 563 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 10,857 | SG | maa02, maa03 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 4 | DE | maa02 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 14,588 / 23,692 = 61.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 61.6% of tests cross at least one IXP (14,588 / 23,692)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 8,040 |
| maa02 | 92.2% | 0.92 | 7,972 |
| maa03 | 94.2% | 0.94 | 7,680 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **66.4%** | 19,884 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (66.4%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 48.1% | 2,240 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (48.1%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 34.1% | 367 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.1%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 29.9% | 602 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (29.7%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.2%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 0.0% | 599 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 14,587 | SG | maa02, maa03 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 1 | DE | maa03 |

### June 2025

With a crossing rate of $f_{\text{IXP}} = 40,525 / 67,308 = 60.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 60.2% of tests cross at least one IXP (40,525 / 67,308)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra03 | 0.0% | 0.00 | 11 |
| maa01 | 0.0% | 0.00 | 22,054 |
| maa02 | 89.3% | 0.89 | 22,440 |
| maa03 | 90.2% | 0.90 | 22,693 |
| sin01 | 0.0% | 0.00 | 70 |
| sin03 | 0.0% | 0.00 | 17 |
| sin54825 | 100.0% | 1.00 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS132124](https://asrank.caida.org/asns/132124) | Information and Communication Tech. | **100.0%** | 5 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (100.0%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **67.3%** | 54,049 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (67.3%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | **56.5%** | 5,882 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (56.5%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 34.3% | 1,197 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (33.4%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.7%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.2%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 32.6% | 1,108 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (31.0%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.6%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 19.0% | 121 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (19.0%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 0.6% | 4,946 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 40,497 | SG | maa02, maa03, sin54825 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 26 | DE | maa02, maa03 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 2 | NL | maa03 |

### July 2025

With a crossing rate of $f_{\text{IXP}} = 45,371 / 87,265 = 52.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 52.0% of tests cross at least one IXP (45,371 / 87,265)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra03 | 0.0% | 0.00 | 12 |
| fra04 | 0.0% | 0.00 | 7 |
| fra54825 | 100.0% | 1.00 | 15 |
| ixe136308 | 0.0% | 0.00 | 5 |
| maa01 | 0.0% | 0.00 | 35,660 |
| maa02 | 87.6% | 0.88 | 15,912 |
| maa03 | 88.2% | 0.88 | 35,619 |
| sin01 | 0.0% | 0.00 | 20 |
| sin03 | 0.0% | 0.00 | 5 |
| sin54825 | 100.0% | 1.00 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **59.1%** | 67,798 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (59.1%) |
| [AS8560](https://asrank.caida.org/asns/8560) | 1&1 Internet SE | **57.1%** | 7 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (42.9%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (14.3%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 46.7% | 7,450 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (46.7%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 44.9% | 1,741 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (42.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 42.4% | 2,173 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (42.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.2%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.2%) |
| [AS132124](https://asrank.caida.org/asns/132124) | Information and Communication Tech. | 40.0% | 105 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (40.0%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 33.9% | 62 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (16.1%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (9.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (8.1%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 0.6% | 7,918 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.6%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 11 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 45,311 | SG | maa02, maa03, sin54825 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 40 | DE | fra54825, maa03 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 20 | DE | fra54825, maa03 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 4 | NL | maa03 |

### August 2025

With a crossing rate of $f_{\text{IXP}} = 13,418 / 29,714 = 45.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 45.2% of tests cross at least one IXP (13,418 / 29,714)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra03 | 0.0% | 0.00 | 1 |
| fra04 | 0.0% | 0.00 | 5 |
| fra54825 | 100.0% | 1.00 | 2 |
| ixe136308 | 0.0% | 0.00 | 1 |
| maa01 | 0.0% | 0.00 | 14,377 |
| maa02 | 91.2% | 0.91 | 373 |
| maa03 | 87.6% | 0.88 | 14,917 |
| sin01 | 0.0% | 0.00 | 23 |
| sin03 | 0.0% | 0.00 | 1 |
| sin54825 | 100.0% | 1.00 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **50.8%** | 23,485 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (50.8%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 48.8% | 560 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (48.8%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 47.1% | 295 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (45.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.7%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 34.8% | 46 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (30.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.3%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 34.7% | 2,257 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.7%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 9.3% | 3,051 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (9.3%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 11 | -- |
| [AS132124](https://asrank.caida.org/asns/132124) | Information and Communication Tech. | 0.0% | 9 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 13,411 | SG | maa02, maa03, sin54825 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 7 | DE | fra54825, maa03 |

### September 2025

With a crossing rate of $f_{\text{IXP}} = 14,158 / 25,002 = 56.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 56.6% of tests cross at least one IXP (14,158 / 25,002)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra03 | 0.0% | 0.00 | 1 |
| fra04 | 0.0% | 0.00 | 3 |
| fra08 | 0.0% | 0.00 | 1 |
| fra54825 | 100.0% | 1.00 | 1 |
| ixm149251 | 99.0% | 0.99 | 897 |
| maa01 | 0.0% | 0.00 | 7,352 |
| maa02 | 91.3% | 0.91 | 6,444 |
| maa03 | 86.8% | 0.87 | 8,452 |
| maa45117 | 0.0% | 0.00 | 315 |
| sxv134863 | 73.2% | 0.73 | 71 |
| trv132976 | 0.0% | 0.00 | 1,462 |
| yyz03 | 0.0% | 0.00 | 2 |
| yyz06 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **63.9%** | 19,796 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (63.7%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (0.1%), [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) (0.0%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 42.9% | 2,302 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (40.0%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (2.9%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 32.5% | 483 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (29.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.3%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.2%), [Any2West](https://www.peeringdb.com/search?q=Any2West) (0.2%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 32.5% | 231 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (28.1%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (3.0%), [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) (1.3%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 13.5% | 2,170 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (13.5%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 11.1% | 9 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (11.1%) |
| [AS13335](https://asrank.caida.org/asns/13335) | Cloudflare, Inc. | 0.0% | 11 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 14,040 | SG | ixm149251, maa02, maa03, sxv134863 |
| [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) | 98 | IN | ixm149251, sxv134863 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 12 | DE | fra54825, maa03 |
| [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) | 6 | IN | ixm149251 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 1 | FR | ixm149251 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 1 | US | ixm149251 |

### October 2025

With a crossing rate of $f_{\text{IXP}} = 13,265 / 29,694 = 44.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 44.7% of tests cross at least one IXP (13,265 / 29,694)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 12,636 |
| maa02 | 91.4% | 0.91 | 1,497 |
| maa03 | 86.8% | 0.87 | 13,298 |
| maa45117 | 0.0% | 0.00 | 1,903 |
| sxv134863 | 98.6% | 1.01 | 360 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS17488](https://asrank.caida.org/asns/17488) | Hathway IP Over Cable Internet | **100.0%** | 1 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (100.0%), [NIXI Chennai](https://www.peeringdb.com/search?q=NIXI%20Chennai) (100.0%) |
| [AS17665](https://asrank.caida.org/asns/17665) | AS Number of Indusind Media and co. | **100.0%** | 1 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (100.0%) |
| [AS24186](https://asrank.caida.org/asns/24186) | RailTel Corporation is an Internet. | **100.0%** | 1 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (100.0%) |
| [AS45284](https://asrank.caida.org/asns/45284) | Wireline Solution India Pvt Ltd. | **100.0%** | 1 | [Extreme IX Chennai](https://www.peeringdb.com/search?q=Extreme%20IX%20Chennai) (100.0%) |
| [AS53813](https://asrank.caida.org/asns/53813) | ZSCALER, INC. | **100.0%** | 1 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (100.0%) |
| [AS55836](https://asrank.caida.org/asns/55836) | Reliance Jio Infocomm Limited | **100.0%** | 3 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (66.7%), [NIXI Chennai](https://www.peeringdb.com/search?q=NIXI%20Chennai) (66.7%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 49.7% | 23,548 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (49.7%), [NIXI Chennai](https://www.peeringdb.com/search?q=NIXI%20Chennai) (0.0%), [Extreme IX Chennai](https://www.peeringdb.com/search?q=Extreme%20IX%20Chennai) (0.0%), [DE-CIX Chennai: DE-CIX Chennai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Chennai%3A%20DE-CIX%20Chennai%20Peering%20LAN) (0.0%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 47.1% | 329 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (46.8%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (0.3%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 41.1% | 499 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (39.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.2%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 35.3% | 2,525 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (32.0%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (3.2%), [NIXI Chennai](https://www.peeringdb.com/search?q=NIXI%20Chennai) (0.1%), [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) (0.0%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 11.0% | 2,785 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (11.0%), [NIXI Chennai](https://www.peeringdb.com/search?q=NIXI%20Chennai) (0.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 13,170 | SG | maa02, maa03, sxv134863 |
| [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) | 82 | IN | sxv134863 |
| [NIXI Chennai](https://www.peeringdb.com/search?q=NIXI%20Chennai) | 9 | IN | sxv134863 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 6 | DE | maa03, sxv134863 |
| [Extreme IX Chennai](https://www.peeringdb.com/search?q=Extreme%20IX%20Chennai) | 3 | IN | sxv134863 |
| [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) | 1 | IN | sxv134863 |
| [DE-CIX Chennai: DE-CIX Chennai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Chennai%3A%20DE-CIX%20Chennai%20Peering%20LAN) | 1 | IN | sxv134863 |

### November 2025

With a crossing rate of $f_{\text{IXP}} = 3,948 / 10,953 = 36.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 36.0% of tests cross at least one IXP (3,948 / 10,953)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.2% | 0.00 | 5,157 |
| maa02 | 94.0% | 0.94 | 485 |
| maa03 | 65.1% | 0.65 | 5,228 |
| sxv134863 | 100.0% | 1.00 | 83 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 44.4% | 7,850 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.1%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (10.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 34.5% | 142 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (16.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (15.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.8%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 27.3% | 1,033 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (25.7%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (1.5%), [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) (0.2%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 9.0% | 156 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (7.7%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (1.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.6%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 6.4% | 1,772 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (3.6%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (2.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 3,043 | SG | maa01, maa02, maa03, sxv134863 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 876 | FR | maa03 |
| [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) | 15 | IN | sxv134863 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 11 | DE | maa03, sxv134863 |
| [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) | 2 | IN | sxv134863 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 2 | NL | maa03 |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 2,945 / 11,805 = 24.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 24.9% of tests cross at least one IXP (2,945 / 11,805)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra04 | 0.0% | 0.00 | 1 |
| fra08 | 0.0% | 0.00 | 1 |
| fra15830 | 100.0% | 1.00 | 4 |
| fra174 | 0.0% | 0.00 | 3 |
| fra396982 | 0.0% | 0.00 | 2 |
| maa01 | 0.1% | 0.00 | 5,468 |
| maa03 | 46.4% | 0.46 | 6,326 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 36.4% | 11 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (36.4%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 34.6% | 6,973 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (34.5%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.1%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 33.2% | 256 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (32.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 22.4% | 1,511 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (22.4%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 3.6% | 2,757 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (3.6%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 1.3% | 297 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (1.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 2,591 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 345 | SG | maa01, maa03 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 5 | DE | fra15830, maa03 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 4 | NL | maa03 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 6,105 / 23,400 = 26.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 26.1% of tests cross at least one IXP (6,105 / 23,400)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 56 |
| ams11 | 0.0% | 0.00 | 3 |
| ams15830 | 100.0% | 1.00 | 57 |
| ams396982 | 0.0% | 0.00 | 61 |
| maa01 | 0.0% | 0.00 | 11,903 |
| maa03 | 53.4% | 0.53 | 11,320 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 33.0% | 15,811 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (33.0%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 32.3% | 455 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (32.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.2%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 32.2% | 177 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (32.2%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 18.7% | 2,899 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (18.7%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 4.0% | 3,477 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (4.0%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 581 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 5,505 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 542 | SG | maa03 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 57 | NL | ams15830 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | maa03 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 3,689 / 16,480 = 22.4\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 22.4% of tests cross at least one IXP (3,689 / 16,480)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| fra03 | 0.0% | 0.00 | 2 |
| fra04 | 0.0% | 0.00 | 2 |
| fra08 | 0.0% | 0.00 | 2 |
| fra15830 | 100.0% | 1.00 | 5 |
| fra174 | 0.0% | 0.00 | 2 |
| fra396982 | 0.0% | 0.00 | 2 |
| maa01 | 0.0% | 0.00 | 8,457 |
| maa03 | 46.0% | 0.46 | 8,008 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 33.3% | 15 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (33.3%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 28.3% | 11,184 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (28.3%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 25.1% | 203 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (25.1%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 17.6% | 2,201 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (17.6%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 3.5% | 2,449 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (3.5%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 428 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 3,296 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 388 | SG | maa03 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 5 | DE | fra15830 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 5,730 / 26,839 = 21.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 21.3% of tests cross at least one IXP (5,730 / 26,839)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 13,845 |
| maa03 | 44.1% | 0.44 | 12,994 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 43.3% | 210 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (38.6%), [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (4.8%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 25.2% | 19,178 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (25.2%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 22.5% | 3,157 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (22.5%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 2.8% | 3,589 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (2.8%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 705 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 5,010 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 710 | SG | maa03 |
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 10 | US | maa03 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 4,494 / 20,858 = 21.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 21.5% of tests cross at least one IXP (4,494 / 20,858)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| lax04 | 0.0% | 0.00 | 1 |
| lax06 | 0.0% | 0.00 | 1 |
| lax396982 | 0.0% | 0.00 | 1 |
| maa01 | 0.0% | 0.00 | 11,023 |
| maa03 | 45.7% | 0.46 | 9,832 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 34.5% | 171 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (34.5%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 25.1% | 14,906 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (25.1%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 22.5% | 2,703 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (22.5%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 3.2% | 2,496 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (3.2%) |
| [AS5650](https://asrank.caida.org/asns/5650) | Frontier Communications of America. | 0.0% | 3 | -- |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 579 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 3,886 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 608 | SG | maa03 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 6,767 / 30,059 = 22.5\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 22.5% of tests cross at least one IXP (6,767 / 30,059)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 15,366 |
| maa03 | 46.1% | 0.46 | 14,693 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 31.4% | 303 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (29.4%), [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) (1.3%), [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) (0.7%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 25.9% | 3,875 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (25.9%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 25.9% | 21,567 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (25.9%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 2.8% | 3,326 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (2.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.0%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 988 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 5,756 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 1,005 | SG | maa03 |
| [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) | 4 | FR | maa03 |
| [Equinix Los Angeles](https://www.peeringdb.com/search?q=Equinix%20Los%20Angeles) | 2 | US | maa03 |

### June 2026

With a crossing rate of $f_{\text{IXP}} = 3,259 / 10,453 = 31.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 31.2% of tests cross at least one IXP (3,259 / 10,453)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| maa01 | 0.0% | 0.00 | 4,891 |
| maa02 | 83.1% | 0.83 | 1,102 |
| maa03 | 52.5% | 0.53 | 4,460 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 32.9% | 802 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (30.5%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (2.2%), [Equinix Hong Kong](https://www.peeringdb.com/search?q=Equinix%20Hong%20Kong) (0.1%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 32.4% | 71 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (23.9%), [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) (5.6%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (2.8%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 31.8% | 9,223 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (23.6%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (7.0%), [Any2West](https://www.peeringdb.com/search?q=Any2West) (1.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.0%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 20.0% | 10 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (20.0%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 11.0% | 347 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (10.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 2,230 | FR | maa02, maa03 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 646 | NL | maa02 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 247 | SG | maa01, maa02, maa03 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 109 | US | maa02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 18 | NL | maa02 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 4 | BG | maa03 |
| [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) | 4 | FR | maa03 |
| [Equinix Hong Kong](https://www.peeringdb.com/search?q=Equinix%20Hong%20Kong) | 1 | HK | maa02 |

### July 2026

A crossing rate this high ($f_{\text{IXP}} = 50,061 / 66,106 = 75.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 75.7% of tests cross at least one IXP (50,061 / 66,106)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cok138754 | 79.8% | 0.80 | 58,685 |
| maa01 | 0.0% | 0.00 | 2,631 |
| maa02 | 76.0% | 0.76 | 2,766 |
| maa03 | 55.4% | 0.55 | 2,005 |
| mia04 | 0.0% | 0.00 | 9 |
| mia05 | 0.0% | 0.00 | 9 |
| ord03 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | **94.4%** | 4,122 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (94.3%), [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) (0.1%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | **87.5%** | 11,566 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (76.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (8.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.3%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.7%), [NetIX: NetIX](https://www.peeringdb.com/search?q=NetIX%3A%20NetIX) (0.5%), [Equinix Hong Kong](https://www.peeringdb.com/search?q=Equinix%20Hong%20Kong) (0.0%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **72.7%** | 49,563 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (39.3%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (22.2%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (8.0%), [Any2West](https://www.peeringdb.com/search?q=Any2West) (3.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.0%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 10.6% | 330 | [Any2West](https://www.peeringdb.com/search?q=Any2West) (9.4%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.9%), [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) (0.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 7 | -- |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 518 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) | 19,800 | IN | cok138754 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 19,467 | FR | cok138754, maa02, maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 4,912 | SG | cok138754, maa02, maa03 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 3,971 | NL | cok138754, maa02 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 1,580 | US | cok138754, maa02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 192 | DE | cok138754, maa02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 78 | NL | maa02 |
| [NetIX: NetIX](https://www.peeringdb.com/search?q=NetIX%3A%20NetIX) | 54 | BG | cok138754 |
| [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) | 4 | IN | cok138754 |
| [Equinix Hong Kong](https://www.peeringdb.com/search?q=Equinix%20Hong%20Kong) | 2 | HK | cok138754 |
| [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) | 1 | FR | maa03 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 41,669 / 46,438 = 89.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 89.7% of tests cross at least one IXP (41,669 / 46,438)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cok138754 | 94.6% | 0.95 | 42,748 |
| del04 | 0.0% | 0.00 | 1 |
| maa01 | 0.0% | 0.00 | 1,293 |
| maa02 | 86.9% | 0.87 | 988 |
| maa03 | 26.7% | 0.27 | 1,406 |
| sin15830 | 100.0% | 1.00 | 1 |
| sin396982 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | **96.5%** | 3,233 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (96.5%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | **95.2%** | 9,987 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (84.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (9.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.4%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | **90.6%** | 31,976 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (55.7%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (24.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (8.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%), [Any2West](https://www.peeringdb.com/search?q=Any2West) (0.4%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.2%), +1 more |
| [AS132124](https://asrank.caida.org/asns/132124) | Information and Communication Tech. | **66.7%** | 3 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (66.7%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 11.6% | 588 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (11.6%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 1.1% | 473 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (1.1%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.6% | 178 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 17,817 | FR | cok138754, maa02, maa03 |
| [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) | 16,504 | IN | cok138754 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 4,110 | SG | cok138754, maa02, maa03, sin15830 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 2,727 | NL | cok138754, maa02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 319 | DE | cok138754, maa02 |
| [Any2West](https://www.peeringdb.com/search?q=Any2West) | 136 | US | cok138754, maa02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 42 | NL | cok138754, maa02 |
| [DE-CIX Chennai](https://www.peeringdb.com/search?q=DE-CIX%20Chennai) | 14 | IN | cok138754 |

### September 2026

With a crossing rate of $f_{\text{IXP}} = 37,925 / 91,125 = 41.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 41.6% of tests cross at least one IXP (37,925 / 91,125)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bom02 | 0.0% | 0.00 | 1 |
| cok138754 | 51.9% | 0.52 | 59,956 |
| ixe136308 | 50.0% | 0.50 | 4 |
| lax04 | 0.0% | 0.00 | 1 |
| lax06 | 0.0% | 0.00 | 1 |
| maa01 | 0.0% | 0.00 | 17,712 |
| maa02 | 0.0% | 0.00 | 1 |
| maa03 | 50.5% | 0.51 | 13,449 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | **75.1%** | 15,810 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (68.8%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (6.3%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | **74.2%** | 5,711 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (39.9%), [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (33.1%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (1.3%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 31.9% | 67,775 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (18.7%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (12.4%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.6%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.1%), [DE-CIX Chennai](https://www.peeringdb.com/search?q=DE-CIX%20Chennai) (0.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.0%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 11.6% | 751 | [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) (9.6%), [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) (2.0%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 8.3% | 836 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (7.9%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.2%), [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) (0.1%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 5.0% | 242 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (5.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Mumbai](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai) | 25,520 | IN | cok138754, ixe136308 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 8,570 | FR | cok138754, maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 3,375 | SG | cok138754, maa03 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 400 | NL | cok138754 |
| [DE-CIX Chennai](https://www.peeringdb.com/search?q=DE-CIX%20Chennai) | 32 | IN | cok138754 |
| [DE-CIX Mumbai: DE-CIX Mumbai Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Mumbai%3A%20DE-CIX%20Mumbai%20Peering%20LAN) | 15 | IN | cok138754 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 12 | DE | cok138754 |
| [France-IX Marseille](https://www.peeringdb.com/search?q=France-IX%20Marseille) | 1 | FR | maa03 |

### October 2026

The low crossing rate ($f_{\text{IXP}} = 2,385 / 10,880 = 21.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 21.9% of tests cross at least one IXP (2,385 / 10,880)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dfw03 | 0.0% | 0.00 | 1 |
| dub01 | 100.0% | 2.00 | 1 |
| ixe136308 | 0.0% | 0.00 | 1 |
| lga04 | 0.0% | 0.00 | 1 |
| maa01 | 0.0% | 0.00 | 6,105 |
| maa03 | 50.0% | 0.50 | 4,763 |
| mia02 | 0.0% | 0.00 | 3 |
| mia04 | 0.0% | 0.00 | 1 |
| mia05 | 0.0% | 0.00 | 2 |
| mnl01 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 28.6% | 14 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (28.6%) |
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 26.9% | 52 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (25.0%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.9%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 24.0% | 9,059 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (23.9%), [HKIX](https://www.peeringdb.com/search?q=HKIX) (0.0%), [INEX LAN2](https://www.peeringdb.com/search?q=INEX%20LAN2) (0.0%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.0%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 15.6% | 1,172 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (15.6%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 2.5% | 512 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (2.5%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 0.0% | 71 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 2,194 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 188 | SG | maa03 |
| [HKIX](https://www.peeringdb.com/search?q=HKIX) | 2 | HK | mnl01 |
| [INEX LAN2](https://www.peeringdb.com/search?q=INEX%20LAN2) | 1 | IE | dub01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 1 | NL | dub01 |

### November 2026

The low crossing rate ($f_{\text{IXP}} = 740 / 6,704 = 11.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 11.0% of tests cross at least one IXP (740 / 6,704)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dfw02 | 0.0% | 0.00 | 3 |
| dfw03 | 0.0% | 0.00 | 1 |
| dfw08 | 0.0% | 0.00 | 3 |
| dfw396982 | 0.0% | 0.00 | 1 |
| lga04 | 0.0% | 0.00 | 3 |
| lga05 | 0.0% | 0.00 | 7 |
| lga06 | 0.0% | 0.00 | 13 |
| lga08 | 0.0% | 0.00 | 7 |
| maa01 | 0.0% | 0.00 | 3,479 |
| maa03 | 23.2% | 0.23 | 3,184 |
| oma03 | 0.0% | 0.00 | 1 |
| par05 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS17470](https://asrank.caida.org/asns/17470) | Etisalat Lanka (Pvt) Ltd. | 30.4% | 23 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (26.1%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (4.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 18.2% | 11 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (18.2%) |
| [AS45356](https://asrank.caida.org/asns/45356) | IS Group, No:108, W A D Ramanayake. | 14.0% | 236 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (14.0%) |
| [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | 11.2% | 5,614 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (11.2%) |
| [AS18001](https://asrank.caida.org/asns/18001) | Dialog Telekom Ltd | 8.7% | 786 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (8.7%) |
| [AS132447](https://asrank.caida.org/asns/132447) | Hutchison Telecommunications Lanka. | 2.9% | 34 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 635 | FR | maa03 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 105 | SG | maa03 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 71.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 71.1% **DOMINANT** | 3,824 |
| HK | 4.0% | 217 |
| AE | 0.9% | 47 |
| GB | 0.5% | 29 |
| FR | 0.5% | 29 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 32.8% | 1,765 |
| US | 32.1% | 1,726 |
| AE | 0.8% | 45 |
| HK | 0.5% | 29 |
| SE | 0.3% | 15 |
| GB | 0.0% | 2 |

### February 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 71.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 71.9% **DOMINANT** | 10,643 |
| AE | 4.1% | 603 |
| HK | 2.7% | 397 |
| FR | 1.3% | 197 |
| GB | 0.9% | 127 |
| DE | 0.3% | 44 |
| NL | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 33.3% | 4,934 |
| US | 31.3% | 4,629 |
| GB | 4.1% | 601 |
| SE | 0.4% | 53 |
| HK | 0.3% | 43 |
| AE | 0.1% | 10 |

### March 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 72.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 72.3% **DOMINANT** | 9,709 |
| HK | 4.4% | 585 |
| FR | 3.2% | 423 |
| AE | 1.3% | 174 |
| DE | 1.1% | 145 |
| US | 0.2% | 32 |
| GB | 0.1% | 13 |
| IT | 0.1% | 10 |
| MY | 0.0% | 5 |
| NL | 0.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 33.2% | 4,451 |
| SG | 32.8% | 4,403 |
| GB | 4.4% | 588 |
| SE | 2.1% | 278 |
| HK | 0.6% | 84 |
| AE | 0.0% | 6 |

### April 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 69.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 69.9% **DOMINANT** | 12,635 |
| HK | 2.4% | 441 |
| FR | 1.1% | 206 |
| US | 1.0% | 188 |
| IT | 0.6% | 105 |
| AE | 0.5% | 82 |
| DE | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 32.8% | 5,931 |
| SG | 32.4% | 5,848 |
| GB | 1.9% | 345 |
| SE | 1.0% | 178 |
| AE | 0.1% | 23 |
| HK | 0.0% | 4 |

### May 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 69.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 69.6% **DOMINANT** | 16,489 |
| HK | 2.0% | 483 |
| FR | 1.2% | 291 |
| US | 1.0% | 240 |
| GB | 0.8% | 198 |
| IT | 0.5% | 113 |
| AE | 0.4% | 85 |
| DE | 0.0% | 4 |
| AT | 0.0% | 3 |
| CH | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 34.0% | 8,048 |
| SG | 32.7% | 7,750 |
| GB | 2.7% | 645 |
| SE | 1.0% | 241 |
| AE | 0.4% | 85 |

### June 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 69.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 69.7% **DOMINANT** | 46,899 |
| FR | 3.3% | 2,193 |
| GB | 2.4% | 1,605 |
| HK | 1.7% | 1,157 |
| AE | 0.5% | 330 |
| DE | 0.1% | 46 |
| US | 0.0% | 15 |
| ES | 0.0% | 4 |
| NL | 0.0% | 2 |
| IT | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 33.7% | 22,709 |
| US | 32.9% | 22,161 |
| SE | 2.4% | 1,618 |
| GB | 2.1% | 1,438 |
| AE | 0.1% | 37 |
| NL | 0.0% | 23 |
| EU | 0.0% | 11 |

### July 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 63.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 63.1% **DOMINANT** | 55,052 |
| FR | 4.6% | 4,037 |
| GB | 3.4% | 2,975 |
| HK | 0.9% | 818 |
| AE | 0.5% | 455 |
| DE | 0.1% | 54 |
| US | 0.0% | 8 |
| ES | 0.0% | 7 |
| PK | 0.0% | 5 |
| NL | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 40.8% | 35,580 |
| US | 40.7% | 35,533 |
| MV | 10.5% | 9,158 |
| SE | 3.4% | 2,956 |
| GB | 2.3% | 2,044 |
| AE | 0.1% | 58 |
| EU | 0.0% | 12 |
| NL | 0.0% | 1 |

### August 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 56.3% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 56.3% **DOMINANT** | 16,732 |
| FR | 3.7% | 1,088 |
| GB | 2.9% | 853 |
| AE | 0.6% | 169 |
| NL | 0.3% | 90 |
| DE | 0.1% | 22 |
| CN | 0.1% | 22 |
| HK | 0.1% | 22 |
| PK | 0.0% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 50.1% **DOMINANT** | 14,892 |
| US | 48.3% | 14,345 |
| MV | 18.5% | 5,494 |
| SE | 1.6% | 477 |
| GB | 1.4% | 429 |
| AE | 0.3% | 89 |
| NL | 0.0% | 2 |
| EU | 0.0% | 1 |

### September 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 66.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 66.9% **DOMINANT** | 16,731 |
| FR | 2.7% | 678 |
| GB | 0.8% | 206 |
| US | 0.4% | 96 |
| CA | 0.3% | 67 |
| HK | 0.3% | 66 |
| CN | 0.2% | 48 |
| AE | 0.2% | 43 |
| JP | 0.1% | 24 |
| IT | 0.1% | 21 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 36.2% | 9,056 |
| SG | 33.8% | 8,448 |
| GB | 1.9% | 466 |
| EU | 0.1% | 20 |
| AE | 0.1% | 18 |
| HK | 0.1% | 17 |
| NL | 0.0% | 1 |

### October 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 54.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 54.0% **DOMINANT** | 16,028 |
| FR | 4.7% | 1,388 |
| MY | 4.1% | 1,211 |
| AE | 0.3% | 86 |
| HK | 0.2% | 67 |
| CN | 0.2% | 65 |
| DE | 0.2% | 59 |
| GB | 0.2% | 58 |
| US | 0.1% | 44 |
| CA | 0.1% | 37 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 48.5% | 14,393 |
| SG | 44.8% | 13,295 |
| GB | 1.3% | 396 |
| AE | 0.1% | 36 |
| SE | 0.0% | 2 |
| EU | 0.0% | 1 |

### November 2025

By IP geolocation, **SG** is the dominant transit country, appearing in 56.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 56.7% **DOMINANT** | 6,206 |
| FR | 15.1% | 1,658 |
| MY | 0.4% | 44 |
| AE | 0.2% | 23 |
| CN | 0.2% | 23 |
| HK | 0.2% | 23 |
| DE | 0.1% | 15 |
| GB | 0.1% | 6 |
| NL | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 47.1% | 5,163 |
| US | 46.4% | 5,085 |
| GB | 1.4% | 158 |
| SE | 0.4% | 41 |
| AE | 0.2% | 22 |

### December 2025

By IP geolocation, **SG** is the most common transit country (43.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 43.3% | 5,111 |
| FR | 33.1% | 3,913 |
| HK | 0.7% | 85 |
| AE | 0.4% | 42 |
| CN | 0.3% | 32 |
| DE | 0.1% | 13 |
| NL | 0.1% | 7 |
| US | 0.0% | 4 |
| UK | 0.0% | 3 |
| GB | 0.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 51.8% **DOMINANT** | 6,112 |
| US | 45.3% | 5,346 |
| GB | 2.0% | 240 |
| HK | 1.3% | 154 |
| AE | 0.2% | 27 |
| SE | 0.1% | 15 |
| NL | 0.0% | 4 |

### January 2026

By IP geolocation, **SG** is the dominant transit country, appearing in 62.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 62.4% **DOMINANT** | 14,591 |
| FR | 30.7% | 7,191 |
| HK | 1.8% | 411 |
| US | 1.2% | 275 |
| CN | 0.4% | 92 |
| AE | 0.3% | 69 |
| GB | 0.1% | 13 |
| AT | 0.0% | 9 |
| UK | 0.0% | 9 |
| NL | 0.0% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 50.2% **DOMINANT** | 11,751 |
| SG | 46.2% | 10,808 |
| HK | 31.8% | 7,432 |
| GB | 2.1% | 496 |
| SE | 0.6% | 134 |
| EU | 0.2% | 56 |
| AE | 0.1% | 31 |

### February 2026

By IP geolocation, **SG** is the dominant transit country, appearing in 62.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 62.5% **DOMINANT** | 10,302 |
| FR | 27.6% | 4,541 |
| US | 3.4% | 561 |
| HK | 0.8% | 127 |
| CN | 0.7% | 115 |
| AE | 0.2% | 30 |
| DE | 0.1% | 19 |
| AT | 0.1% | 9 |
| UK | 0.1% | 9 |
| GB | 0.1% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 51.1% **DOMINANT** | 8,415 |
| SG | 46.0% | 7,575 |
| HK | 31.3% | 5,163 |
| GB | 1.8% | 289 |
| SE | 0.7% | 114 |
| AE | 0.2% | 29 |
| EU | 0.0% | 2 |

### March 2026

By IP geolocation, **SG** is the dominant transit country, appearing in 63.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 63.8% **DOMINANT** | 17,135 |
| FR | 25.8% | 6,920 |
| US | 3.1% | 825 |
| HK | 0.5% | 144 |
| CN | 0.4% | 108 |
| DE | 0.2% | 53 |
| AE | 0.2% | 49 |
| AT | 0.1% | 16 |
| UK | 0.1% | 16 |
| GB | 0.1% | 16 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 50.8% **DOMINANT** | 13,627 |
| SG | 45.6% | 12,226 |
| HK | 33.2% | 8,907 |
| GB | 1.6% | 426 |
| SE | 0.7% | 191 |
| AE | 0.2% | 45 |

### April 2026

By IP geolocation, **SG** is the dominant transit country, appearing in 65.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 65.6% **DOMINANT** | 13,692 |
| FR | 39.5% | 8,231 |
| GB | 8.9% | 1,856 |
| US | 3.1% | 653 |
| HK | 0.7% | 143 |
| NL | 0.5% | 94 |
| CN | 0.4% | 80 |
| AE | 0.2% | 41 |
| AT | 0.0% | 8 |
| UK | 0.0% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 51.2% **DOMINANT** | 10,689 |
| SG | 44.0% | 9,181 |
| HK | 19.1% | 3,984 |
| SE | 15.8% | 3,290 |
| GB | 1.6% | 338 |
| AE | 0.1% | 30 |

### May 2026

By IP geolocation, **SG** is the dominant transit country, appearing in 54.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 54.5% **DOMINANT** | 16,386 |
| FR | 52.2% **DOMINANT** | 15,702 |
| GB | 29.7% | 8,933 |
| US | 2.7% | 802 |
| NL | 1.4% | 408 |
| HK | 1.0% | 305 |
| AT | 0.5% | 153 |
| CN | 0.4% | 121 |
| AE | 0.3% | 85 |
| UK | 0.0% | 13 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 50.3% **DOMINANT** | 15,118 |
| SG | 46.1% | 13,858 |
| SE | 27.6% | 8,284 |
| HK | 6.3% | 1,883 |
| GB | 2.1% | 635 |
| AE | 0.2% | 64 |

### June 2026

By IP geolocation, **FR** is the dominant transit country, appearing in 56.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 56.7% **DOMINANT** | 5,925 |
| SG | 35.4% | 3,702 |
| GB | 22.7% | 2,368 |
| NL | 6.6% | 690 |
| US | 1.5% | 154 |
| AE | 0.5% | 53 |
| UK | 0.2% | 26 |
| HK | 0.2% | 23 |
| MY | 0.2% | 18 |
| AT | 0.1% | 10 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 46.6% | 4,874 |
| SG | 39.5% | 4,125 |
| SE | 17.4% | 1,817 |
| HK | 5.8% | 611 |
| AE | 0.4% | 42 |
| GB | 0.4% | 37 |
| DE | 0.1% | 8 |
| ID | 0.1% | 7 |
| BG | 0.0% | 4 |

### July 2026

By IP geolocation, **FR** is the most common transit country (41.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 41.5% | 27,406 |
| SG | 14.4% | 9,548 |
| NL | 6.1% | 4,053 |
| US | 2.4% | 1,588 |
| AE | 0.7% | 473 |
| DE | 0.3% | 201 |
| GB | 0.2% | 145 |
| HK | 0.1% | 88 |
| BG | 0.1% | 54 |
| AU | 0.0% | 9 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 4.6% | 3,056 |
| SG | 2.5% | 1,677 |
| SE | 2.3% | 1,515 |
| HK | 1.2% | 781 |
| AE | 0.6% | 429 |
| GB | 0.5% | 326 |
| ID | 0.1% | 63 |
| DE | 0.0% | 15 |
| AU | 0.0% | 7 |
| TW | 0.0% | 2 |

### August 2026

By IP geolocation, **FR** is the most common transit country (39.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 39.6% | 18,397 |
| SG | 15.3% | 7,120 |
| NL | 6.0% | 2,771 |
| MY | 2.1% | 969 |
| DE | 0.7% | 319 |
| US | 0.5% | 249 |
| LV | 0.4% | 167 |
| AE | 0.3% | 152 |
| AU | 0.1% | 61 |
| GB | 0.1% | 51 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 3.2% | 1,494 |
| SG | 1.3% | 612 |
| HK | 1.2% | 560 |
| GB | 1.0% | 452 |
| SE | 0.4% | 188 |
| AU | 0.4% | 169 |
| AE | 0.2% | 82 |
| NL | 0.0% | 1 |

### September 2026

By IP geolocation, **SG** is the most common transit country (49.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 49.8% | 45,358 |
| HK | 30.6% | 27,863 |
| FR | 11.4% | 10,402 |
| ES | 3.1% | 2,782 |
| MY | 1.3% | 1,212 |
| US | 1.0% | 889 |
| NL | 0.4% | 400 |
| AE | 0.2% | 152 |
| CN | 0.1% | 101 |
| AU | 0.1% | 95 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HK | 31.7% | 28,862 |
| GB | 28.1% | 25,645 |
| US | 18.8% | 17,095 |
| SG | 11.9% | 10,848 |
| AU | 0.2% | 167 |
| SE | 0.1% | 74 |
| AE | 0.1% | 65 |

### October 2026

By IP geolocation, **SG** is the most common transit country (41.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 41.7% | 4,533 |
| FR | 21.0% | 2,285 |
| HK | 14.3% | 1,551 |
| CN | 0.3% | 29 |
| AE | 0.2% | 21 |
| ES | 0.0% | 3 |
| US | 0.0% | 2 |
| NL | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 48.2% | 5,246 |
| SG | 33.9% | 3,690 |
| HK | 15.2% | 1,651 |
| GB | 0.3% | 34 |
| AE | 0.2% | 19 |
| SE | 0.1% | 10 |

### November 2026

By IP geolocation, **SG** is the most common transit country (41.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SG | 41.2% | 2,761 |
| HK | 18.9% | 1,264 |
| FR | 10.5% | 705 |
| AE | 0.3% | 18 |
| GB | 0.2% | 16 |
| DE | 0.2% | 11 |
| US | 0.1% | 7 |
| IN | 0.0% | 3 |
| CA | 0.0% | 3 |
| JP | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 51.9% **DOMINANT** | 3,478 |
| HK | 22.3% | 1,496 |
| SG | 21.8% | 1,459 |
| GB | 0.5% | 36 |
| AE | 0.3% | 18 |
| SE | 0.2% | 14 |
| EU | 0.0% | 2 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from LK is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

5,375 of 5,375 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 67.1% | 3,605 |
| `LK -> IN` | 28.1% | 1,510 |
| `LK -> SG -> HK -> IN` | 2.7% | 143 |
| `LK -> AE -> HK -> SG -> IN` | 0.8% | 45 |
| `LK -> HK -> SG -> IN` | 0.5% | 29 |
| `LK -> FR -> GB -> IN` | 0.3% | 17 |
| `LK -> GB -> IN` | 0.2% | 12 |
| `LK -> FR -> IN` | 0.2% | 12 |
| `LK -> AE -> SG -> IN` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 69.7% | 3,748 |
| SG → IN | 68.5% | 3,681 |
| LK → IN | 28.1% | 1,510 |
| SG → HK | 2.7% | 143 |
| HK → IN | 2.7% | 143 |
| HK → SG | 1.4% | 74 |
| LK → AE | 0.9% | 47 |
| AE → HK | 0.8% | 45 |
| LK → FR | 0.5% | 29 |
| GB → IN | 0.5% | 29 |
| LK → HK | 0.5% | 29 |
| FR → GB | 0.3% | 17 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 5,375 | 5 | SG (68%) | -- |
| SG | 3,824 | 3 | LK (98%) *(first hop)* | -- |
| HK | 217 | 3 | SG (66%) | -- |
| AE | 47 | 1 | LK (100%) *(first hop)* | -- |
| FR | 29 | 1 | LK (100%) *(first hop)* | -- |
| GB | 29 | 2 | FR (59%) | -- |


### February 2025

14,798 of 14,798 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 65.5% | 9,697 |
| `LK -> IN` | 26.5% | 3,925 |
| `LK -> AE -> SG -> IN` | 3.7% | 549 |
| `LK -> SG -> HK -> IN` | 2.4% | 350 |
| `LK -> FR -> GB -> IN` | 0.8% | 123 |
| `LK -> AE -> FR -> DE -> IN` | 0.3% | 44 |
| `LK -> HK -> SG -> IN` | 0.3% | 37 |
| `LK -> SG` | 0.2% | 33 |
| `LK -> FR -> IN` | 0.2% | 26 |
| `LK -> AE -> HK -> SG -> IN` | 0.1% | 10 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 69.6% | 10,293 |
| LK → SG | 68.1% | 10,080 |
| LK → IN | 26.5% | 3,925 |
| LK → AE | 4.1% | 603 |
| AE → SG | 3.7% | 549 |
| SG → HK | 2.4% | 350 |
| HK → IN | 2.4% | 350 |
| LK → FR | 1.0% | 153 |
| GB → IN | 0.9% | 127 |
| FR → GB | 0.8% | 123 |
| HK → SG | 0.3% | 47 |
| AE → FR | 0.3% | 44 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 14,765 | 6 | SG (70%) | -- |
| SG | 10,676 | 3 | LK (94%) *(first hop)* | -- |
| AE | 603 | 1 | LK (100%) *(first hop)* | -- |
| HK | 397 | 3 | SG (88%) **gated** | -- |
| FR | 197 | 2 | LK (78%) *(first hop)* | -- |
| GB | 127 | 2 | FR (97%) **gated** | FR |
| DE | 44 | 1 | FR (100%) **gated** | AE, FR |
| NL | 4 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **HK** behind **SG** (88%), **GB** behind **FR** (97%), **DE** behind **FR** (100%), **NL** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

13,424 of 13,424 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 67.6% | 9,070 |
| `LK -> IN` | 24.6% | 3,300 |
| `LK -> SG -> HK -> IN` | 3.7% | 501 |
| `LK -> FR -> IN` | 1.9% | 249 |
| `LK -> AE -> FR -> DE -> IN` | 1.0% | 139 |
| `LK -> HK -> SG -> IN` | 0.6% | 84 |
| `LK -> SG -> US -> IN` | 0.1% | 17 |
| `LK -> AE -> SG -> IN` | 0.1% | 16 |
| `LK -> FR -> GB -> IN` | 0.1% | 13 |
| `LK -> AE -> FR -> IT -> SG -> IN` | 0.1% | 9 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 71.5% | 9,593 |
| SG → IN | 68.4% | 9,186 |
| LK → IN | 24.6% | 3,300 |
| SG → HK | 3.7% | 501 |
| HK → IN | 3.7% | 501 |
| LK → FR | 2.0% | 265 |
| FR → IN | 1.9% | 249 |
| LK → AE | 1.3% | 174 |
| AE → FR | 1.2% | 158 |
| DE → IN | 1.1% | 144 |
| FR → DE | 1.1% | 142 |
| LK → HK | 0.6% | 84 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 13,424 | 7 | SG (68%) | -- |
| SG | 9,709 | 7 | LK (99%) *(first hop)* | -- |
| HK | 585 | 2 | SG (86%) **gated** | -- |
| FR | 423 | 2 | LK (63%) *(first hop)* | -- |
| AE | 174 | 1 | LK (100%) *(first hop)* | -- |
| DE | 145 | 2 | FR (98%) **gated** | FR |
| US | 32 | 5 | SG (53%) | -- |
| GB | 13 | 1 | FR (100%) **gated** | FR |
| IT | 10 | 1 | FR (100%) **gated** | AE, FR |
| MY | 5 | 1 | SG (100%) **gated** | SG |
| NL | 3 | 1 | FR (100%) **gated** | AE, FR |
| JP | 1 | 1 | US (100%) **gated** | AE, FR, IT, US |

Gated relationships found: **HK** behind **SG** (86%), **DE** behind **FR** (98%), **GB** behind **FR** (100%), **IT** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

18,067 of 18,067 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 67.0% | 12,109 |
| `LK -> IN` | 28.9% | 5,224 |
| `LK -> SG -> HK -> IN` | 1.5% | 262 |
| `LK -> US -> SG -> HK -> IN` | 1.0% | 179 |
| `LK -> IT -> FR -> IN` | 0.6% | 105 |
| `LK -> FR -> IN` | 0.5% | 97 |
| `LK -> AE -> SG -> IN` | 0.4% | 78 |
| `LK -> US -> SG -> IN` | 0.0% | 7 |
| `LK -> AE -> FR -> DE -> IN` | 0.0% | 4 |
| `LK -> US -> IN` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 68.5% | 12,371 |
| SG → IN | 67.5% | 12,194 |
| LK → IN | 28.9% | 5,224 |
| SG → HK | 2.4% | 441 |
| HK → IN | 2.4% | 441 |
| FR → IN | 1.1% | 202 |
| LK → US | 1.0% | 188 |
| US → SG | 1.0% | 186 |
| LK → IT | 0.6% | 105 |
| IT → FR | 0.6% | 105 |
| LK → FR | 0.5% | 97 |
| LK → AE | 0.5% | 82 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 18,067 | 6 | SG (67%) | -- |
| SG | 12,635 | 3 | LK (98%) *(first hop)* | -- |
| HK | 441 | 1 | SG (100%) **gated** | SG |
| FR | 206 | 3 | IT (51%) | -- |
| US | 188 | 1 | LK (100%) *(first hop)* | -- |
| IT | 105 | 1 | LK (100%) *(first hop)* | -- |
| AE | 82 | 1 | LK (100%) *(first hop)* | -- |
| DE | 4 | 1 | FR (100%) **gated** | AE, FR |

Gated relationships found: **HK** behind **SG** (100%), **DE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

23,692 of 23,692 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 67.1% | 15,896 |
| `LK -> IN` | 29.2% | 6,908 |
| `LK -> SG -> HK -> IN` | 1.1% | 268 |
| `LK -> US -> SG -> HK -> IN` | 0.9% | 215 |
| `LK -> FR -> GB -> IN` | 0.6% | 148 |
| `LK -> AE -> SG -> IN` | 0.3% | 82 |
| `LK -> IT -> FR -> IN` | 0.2% | 52 |
| `LK -> IT -> FR -> GB -> IN` | 0.1% | 35 |
| `LK -> FR -> IN` | 0.1% | 34 |
| `LK -> FR -> US -> IN` | 0.1% | 19 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 68.3% | 16,181 |
| SG → IN | 67.5% | 15,986 |
| LK → IN | 29.2% | 6,908 |
| SG → HK | 2.0% | 483 |
| HK → IN | 2.0% | 483 |
| LK → US | 0.9% | 218 |
| US → SG | 0.9% | 218 |
| LK → FR | 0.8% | 201 |
| GB → IN | 0.8% | 193 |
| FR → GB | 0.8% | 183 |
| LK → IT | 0.4% | 94 |
| IT → FR | 0.4% | 87 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 23,692 | 7 | SG (67%) | -- |
| SG | 16,489 | 6 | LK (98%) *(first hop)* | -- |
| HK | 483 | 1 | SG (100%) **gated** | SG |
| FR | 291 | 3 | LK (69%) *(first hop)* | -- |
| US | 240 | 3 | LK (91%) *(first hop)* | -- |
| GB | 198 | 5 | FR (92%) **gated** | -- |
| IT | 113 | 3 | LK (83%) *(first hop)* | -- |
| AE | 85 | 1 | LK (100%) *(first hop)* | -- |
| DE | 4 | 2 | US (75%) | -- |
| AT | 3 | 1 | DE (100%) **gated** | AE, DE, SG, US |
| CH | 1 | 1 | AT (100%) **gated** | AE, AT, DE, SG, US |

Gated relationships found: **HK** behind **SG** (100%), **GB** behind **FR** (92%), **AT** behind **DE** (100%), **CH** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

67,308 of 67,308 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 67.5% | 45,402 |
| `LK -> IN` | 26.9% | 18,131 |
| `LK -> FR -> GB -> IN` | 2.4% | 1,586 |
| `LK -> SG -> HK -> IN` | 1.7% | 1,157 |
| `LK -> FR -> IN` | 0.8% | 542 |
| `LK -> AE -> SG -> IN` | 0.4% | 300 |
| `LK -> SG` | 0.1% | 95 |
| `LK -> US -> SG` | 0.0% | 15 |
| `LK -> AE -> FR -> DE -> SG -> IN` | 0.0% | 15 |
| `LK -> AE -> FR -> SG -> IN` | 0.0% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 69.3% | 46,654 |
| SG → IN | 68.0% | 45,742 |
| LK → IN | 26.9% | 18,131 |
| LK → FR | 3.2% | 2,136 |
| GB → IN | 2.4% | 1,591 |
| FR → GB | 2.4% | 1,587 |
| SG → HK | 1.7% | 1,157 |
| HK → IN | 1.7% | 1,157 |
| FR → IN | 0.8% | 554 |
| LK → AE | 0.5% | 330 |
| AE → SG | 0.4% | 300 |
| AE → FR | 0.0% | 30 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 67,187 | 6 | SG (68%) | -- |
| SG | 47,009 | 6 | LK (99%) *(first hop)* | -- |
| FR | 2,193 | 5 | LK (97%) *(first hop)* | -- |
| GB | 1,605 | 3 | FR (99%) **gated** | -- |
| HK | 1,157 | 1 | SG (100%) **gated** | SG |
| AE | 330 | 1 | LK (100%) *(first hop)* | -- |
| DE | 57 | 2 | FR (53%) | -- |
| US | 15 | 1 | LK (100%) *(first hop)* | -- |
| ES | 4 | 1 | FR (100%) **gated** | FR |
| NL | 2 | 1 | FR (100%) **gated** | AE, FR |
| IT | 1 | 1 | LK (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **FR** (99%), **HK** behind **SG** (100%), **ES** behind **FR** (100%), **NL** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

87,265 of 87,265 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 61.7% | 53,837 |
| `LK -> IN` | 32.2% | 28,107 |
| `LK -> FR -> GB -> IN` | 3.4% | 2,951 |
| `LK -> FR -> IN` | 1.1% | 1,002 |
| `LK -> SG -> HK -> IN` | 0.9% | 814 |
| `LK -> AE -> SG -> IN` | 0.4% | 320 |
| `LK -> AE -> IN` | 0.1% | 58 |
| `LK -> AE -> FR -> DE -> SG -> IN` | 0.0% | 40 |
| `LK -> SG` | 0.0% | 35 |
| `LK -> AE -> FR -> SG -> IN` | 0.0% | 26 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 62.7% | 54,686 |
| SG → IN | 62.2% | 54,236 |
| LK → IN | 32.2% | 28,107 |
| LK → FR | 4.5% | 3,962 |
| GB → IN | 3.4% | 2,968 |
| FR → GB | 3.4% | 2,951 |
| FR → IN | 1.1% | 1,002 |
| SG → HK | 0.9% | 816 |
| HK → IN | 0.9% | 816 |
| LK → AE | 0.5% | 455 |
| AE → SG | 0.4% | 322 |
| AE → FR | 0.1% | 71 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 87,196 | 8 | SG (62%) | -- |
| SG | 55,087 | 6 | LK (99%) *(first hop)* | -- |
| FR | 4,037 | 3 | LK (98%) *(first hop)* | -- |
| GB | 2,975 | 3 | FR (99%) **gated** | -- |
| HK | 818 | 2 | SG (100%) **gated** | -- |
| AE | 455 | 1 | LK (100%) *(first hop)* | -- |
| DE | 88 | 5 | FR (58%) | -- |
| US | 8 | 2 | LK (62%) *(first hop)* | -- |
| ES | 7 | 1 | LK (100%) *(first hop)* | -- |
| PK | 5 | 2 | FR (80%) **gated** | AE, FR |
| NL | 4 | 1 | AE (100%) **gated** | AE |
| CN | 2 | 1 | LK (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **FR** (99%), **HK** behind **SG** (100%), **PK** behind **FR** (80%), **NL** behind **AE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

29,714 of 29,714 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 55.9% | 16,621 |
| `LK -> IN` | 39.3% | 11,683 |
| `LK -> FR -> GB -> IN` | 2.7% | 788 |
| `LK -> FR -> IN` | 0.9% | 268 |
| `LK -> AE -> IN` | 0.3% | 89 |
| `LK -> AE -> SG -> IN` | 0.2% | 66 |
| `LK -> NL -> IN` | 0.2% | 51 |
| `LK -> SG` | 0.1% | 38 |
| `LK -> NL -> GB -> IN` | 0.1% | 22 |
| `LK -> GB -> SG -> IN` | 0.1% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 56.3% | 16,728 |
| LK → SG | 56.1% | 16,663 |
| LK → IN | 39.3% | 11,683 |
| LK → FR | 3.6% | 1,073 |
| GB → IN | 2.8% | 835 |
| FR → GB | 2.7% | 788 |
| FR → IN | 0.9% | 269 |
| LK → AE | 0.6% | 169 |
| AE → IN | 0.3% | 89 |
| LK → NL | 0.2% | 73 |
| AE → SG | 0.2% | 66 |
| NL → IN | 0.2% | 51 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 29,668 | 8 | SG (56%) | -- |
| SG | 16,770 | 6 | LK (99%) *(first hop)* | -- |
| FR | 1,088 | 3 | LK (99%) *(first hop)* | -- |
| GB | 853 | 4 | FR (92%) **gated** | -- |
| AE | 169 | 1 | LK (100%) *(first hop)* | -- |
| NL | 90 | 2 | LK (81%) *(first hop)* | -- |
| DE | 30 | 2 | FR (73%) | -- |
| CN | 22 | 1 | LK (100%) *(first hop)* | -- |
| HK | 22 | 1 | CN (100%) **gated** | CN |
| PK | 5 | 2 | FR (80%) **gated** | AE, FR |

Gated relationships found: **GB** behind **FR** (92%), **HK** behind **CN** (100%), **PK** behind **FR** (80%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

25,002 of 25,002 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 65.8% | 16,459 |
| `LK -> IN` | 30.8% | 7,697 |
| `LK -> FR -> IN` | 1.3% | 323 |
| `LK -> FR -> SG -> IN` | 0.5% | 131 |
| `LK -> FR -> GB -> IN` | 0.5% | 114 |
| `LK -> CN -> HK -> IN` | 0.2% | 40 |
| `LK -> FR -> GB -> CA -> US -> IN` | 0.2% | 38 |
| `LK -> AE -> SG -> IN` | 0.1% | 22 |
| `LK -> FR -> IT -> SG -> IN` | 0.1% | 21 |
| `LK -> FR -> GB -> CA -> US -> SG -> IN` | 0.1% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 66.8% | 16,706 |
| LK → SG | 65.9% | 16,484 |
| LK → IN | 30.8% | 7,697 |
| LK → FR | 2.7% | 669 |
| FR → IN | 1.3% | 324 |
| FR → GB | 0.7% | 185 |
| FR → SG | 0.5% | 132 |
| GB → IN | 0.5% | 128 |
| GB → CA | 0.3% | 67 |
| CA → US | 0.3% | 67 |
| LK → CN | 0.2% | 48 |
| CN → HK | 0.2% | 48 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 24,993 | 10 | SG (67%) | -- |
| SG | 16,731 | 8 | LK (99%) *(first hop)* | -- |
| FR | 678 | 3 | LK (99%) *(first hop)* | -- |
| GB | 206 | 4 | FR (90%) **gated** | -- |
| US | 96 | 6 | CA (70%) | -- |
| CA | 70 | 2 | GB (96%) **gated** | -- |
| HK | 66 | 3 | CN (73%) | -- |
| CN | 48 | 1 | LK (100%) *(first hop)* | -- |
| AE | 43 | 2 | LK (98%) *(first hop)* | -- |
| JP | 24 | 3 | US (62%) | -- |
| IT | 21 | 1 | FR (100%) **gated** | FR |
| DE | 17 | 3 | LK (35%) *(first hop)* | -- |

Gated relationships found: **GB** behind **FR** (90%), **CA** behind **GB** (96%), **IT** behind **FR** (100%), **ES** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

29,694 of 29,694 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 50.0% | 14,855 |
| `LK -> IN` | 40.6% | 12,059 |
| `LK -> FR -> IN` | 4.4% | 1,294 |
| `LK -> SG -> MY -> IN` | 3.7% | 1,090 |
| `LK -> MY -> IN` | 0.4% | 121 |
| `LK -> CN -> HK -> IN` | 0.2% | 62 |
| `LK -> FR -> DE -> IN` | 0.2% | 53 |
| `LK -> AE -> SG -> IN` | 0.2% | 49 |
| `LK -> AE -> IN` | 0.1% | 36 |
| `LK -> FR -> GB -> CA -> US -> IN` | 0.1% | 32 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → SG | 53.8% | 15,969 |
| SG → IN | 50.2% | 14,913 |
| LK → IN | 40.6% | 12,059 |
| LK → FR | 4.7% | 1,385 |
| FR → IN | 4.4% | 1,297 |
| MY → IN | 4.1% | 1,211 |
| SG → MY | 3.7% | 1,090 |
| LK → MY | 0.4% | 121 |
| LK → AE | 0.3% | 86 |
| LK → CN | 0.2% | 65 |
| CN → HK | 0.2% | 65 |
| HK → IN | 0.2% | 64 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 29,694 | 11 | SG (50%) | -- |
| SG | 16,028 | 6 | LK (100%) *(first hop)* | -- |
| FR | 1,388 | 3 | LK (100%) *(first hop)* | -- |
| MY | 1,211 | 2 | SG (90%) **gated** | -- |
| AE | 86 | 1 | LK (100%) *(first hop)* | -- |
| HK | 67 | 2 | CN (97%) **gated** | -- |
| CN | 65 | 1 | LK (100%) *(first hop)* | -- |
| DE | 59 | 2 | FR (90%) **gated** | -- |
| GB | 58 | 2 | FR (64%) | -- |
| US | 44 | 3 | CA (82%) **gated** | -- |
| CA | 37 | 2 | GB (97%) **gated** | FR, GB |
| JP | 5 | 2 | US (60%) | -- |

Gated relationships found: **MY** behind **SG** (90%), **HK** behind **CN** (97%), **DE** behind **FR** (90%), **US** behind **CA** (82%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

10,953 of 10,953 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 48.1% | 5,269 |
| `LK -> IN` | 35.9% | 3,930 |
| `LK -> FR -> SG -> IN` | 8.0% | 876 |
| `LK -> FR -> IN` | 6.9% | 757 |
| `LK -> SG -> MY -> IN` | 0.3% | 32 |
| `LK -> CN -> HK -> IN` | 0.2% | 23 |
| `LK -> AE -> IN` | 0.1% | 15 |
| `LK -> MY -> IN` | 0.1% | 12 |
| `LK -> SG -> FR -> IN` | 0.1% | 11 |
| `LK -> SG -> AE -> IN` | 0.1% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 56.1% | 6,146 |
| LK → SG | 48.7% | 5,329 |
| LK → IN | 35.9% | 3,930 |
| LK → FR | 14.9% | 1,637 |
| FR → SG | 8.0% | 876 |
| FR → IN | 7.1% | 774 |
| MY → IN | 0.4% | 44 |
| SG → MY | 0.3% | 32 |
| LK → CN | 0.2% | 23 |
| CN → HK | 0.2% | 23 |
| HK → IN | 0.2% | 23 |
| AE → IN | 0.2% | 22 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 10,953 | 9 | SG (56%) | -- |
| SG | 6,206 | 3 | LK (86%) *(first hop)* | -- |
| FR | 1,658 | 3 | LK (99%) *(first hop)* | -- |
| MY | 44 | 2 | SG (73%) | -- |
| AE | 23 | 2 | LK (70%) *(first hop)* | -- |
| CN | 23 | 1 | LK (100%) *(first hop)* | -- |
| HK | 23 | 1 | CN (100%) **gated** | CN |
| DE | 15 | 4 | LK (40%) *(first hop)* | -- |
| GB | 6 | 1 | SG (100%) **gated** | SG |
| NL | 2 | 1 | FR (100%) **gated** | FR, SG |

Gated relationships found: **HK** behind **CN** (100%), **GB** behind **SG** (100%), **NL** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

11,805 of 11,805 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> IN` | 33.4% | 3,941 |
| `LK -> SG -> IN` | 32.3% | 3,810 |
| `LK -> FR -> IN` | 22.6% | 2,671 |
| `LK -> FR -> SG -> IN` | 10.3% | 1,212 |
| `LK -> HK -> SG -> IN` | 0.4% | 46 |
| `LK -> CN -> HK -> IN` | 0.3% | 32 |
| `LK -> AE -> IN` | 0.2% | 21 |
| `LK -> SG -> FR -> IN` | 0.1% | 16 |
| `LK -> AE -> SG -> IN` | 0.1% | 15 |
| `LK -> FR -> DE -> IN` | 0.1% | 9 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 43.1% | 5,083 |
| LK → IN | 33.4% | 3,941 |
| LK → FR | 33.0% | 3,892 |
| LK → SG | 32.5% | 3,838 |
| FR → IN | 22.8% | 2,687 |
| FR → SG | 10.3% | 1,212 |
| LK → HK | 0.4% | 53 |
| HK → SG | 0.4% | 46 |
| HK → IN | 0.3% | 39 |
| LK → AE | 0.3% | 36 |
| LK → CN | 0.3% | 32 |
| CN → HK | 0.3% | 32 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 11,794 | 8 | SG (43%) | -- |
| SG | 5,111 | 4 | LK (75%) *(first hop)* | -- |
| FR | 3,916 | 3 | LK (99%) *(first hop)* | -- |
| HK | 85 | 2 | LK (62%) *(first hop)* | -- |
| AE | 42 | 2 | LK (86%) *(first hop)* | -- |
| CN | 32 | 1 | LK (100%) *(first hop)* | -- |
| DE | 21 | 3 | FR (48%) | -- |
| NL | 7 | 3 | FR (57%) | -- |
| US | 4 | 1 | LK (100%) *(first hop)* | -- |
| UK | 3 | 1 | NL (100%) **gated** | NL |
| GB | 3 | 1 | UK (100%) **gated** | NL, UK |
| AT | 1 | 1 | SG (100%) **gated** | SG |

Gated relationships found: **UK** behind **NL** (100%), **GB** behind **UK** (100%), **AT** behind **SG** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

23,400 of 23,400 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 53.9% | 12,610 |
| `LK -> FR -> IN` | 24.8% | 5,800 |
| `LK -> IN` | 11.6% | 2,714 |
| `LK -> FR -> SG -> IN` | 5.9% | 1,372 |
| `LK -> HK -> SG -> IN` | 1.3% | 311 |
| `LK -> US -> SG -> IN` | 0.6% | 138 |
| `LK -> NL` | 0.5% | 120 |
| `LK -> CN -> HK -> SG -> IN` | 0.4% | 89 |
| `LK -> US -> IN` | 0.3% | 77 |
| `LK -> US -> NL` | 0.2% | 57 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 62.2% | 14,562 |
| LK → SG | 54.0% | 12,639 |
| LK → FR | 30.7% | 7,176 |
| FR → IN | 24.8% | 5,811 |
| LK → IN | 11.6% | 2,714 |
| FR → SG | 5.9% | 1,372 |
| HK → SG | 1.7% | 400 |
| LK → HK | 1.4% | 318 |
| LK → US | 1.2% | 272 |
| US → SG | 0.6% | 138 |
| LK → NL | 0.5% | 120 |
| LK → CN | 0.4% | 92 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 23,223 | 9 | SG (63%) | -- |
| SG | 14,591 | 6 | LK (87%) *(first hop)* | -- |
| FR | 7,191 | 2 | LK (100%) *(first hop)* | -- |
| HK | 411 | 3 | LK (77%) *(first hop)* | -- |
| US | 275 | 2 | LK (99%) *(first hop)* | -- |
| NL | 186 | 3 | LK (65%) *(first hop)* | -- |
| CN | 92 | 1 | LK (100%) *(first hop)* | -- |
| AE | 69 | 1 | LK (100%) *(first hop)* | -- |
| GB | 13 | 2 | UK (69%) | -- |
| AT | 9 | 1 | SG (100%) **gated** | SG |
| UK | 9 | 1 | NL (100%) **gated** | AT, NL, SG |
| DE | 4 | 1 | FR (100%) **gated** | FR, SG |

Gated relationships found: **AT** behind **SG** (100%), **UK** behind **NL** (100%), **DE** behind **FR** (100%), **KW** behind **AE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

16,480 of 16,480 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 55.7% | 9,185 |
| `LK -> FR -> IN` | 23.6% | 3,892 |
| `LK -> IN` | 12.2% | 2,014 |
| `LK -> FR -> SG -> IN` | 3.8% | 632 |
| `LK -> US -> SG -> IN` | 2.1% | 348 |
| `LK -> US -> IN` | 1.3% | 210 |
| `LK -> CN -> HK -> SG -> IN` | 0.7% | 115 |
| `LK -> AE -> IN` | 0.2% | 29 |
| `LK -> FR -> DE -> IN` | 0.1% | 17 |
| `LK -> HK -> SG -> IN` | 0.1% | 12 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 62.5% | 10,293 |
| LK → SG | 55.8% | 9,194 |
| LK → FR | 27.6% | 4,541 |
| FR → IN | 23.6% | 3,892 |
| LK → IN | 12.2% | 2,014 |
| FR → SG | 3.8% | 632 |
| LK → US | 3.4% | 561 |
| US → SG | 2.1% | 348 |
| US → IN | 1.3% | 210 |
| HK → SG | 0.8% | 127 |
| LK → CN | 0.7% | 115 |
| CN → HK | 0.7% | 115 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 16,465 | 8 | SG (63%) | -- |
| SG | 10,302 | 5 | LK (89%) *(first hop)* | -- |
| FR | 4,543 | 2 | LK (100%) *(first hop)* | -- |
| US | 561 | 1 | LK (100%) *(first hop)* | -- |
| HK | 127 | 2 | CN (91%) **gated** | -- |
| CN | 115 | 1 | LK (100%) *(first hop)* | -- |
| DE | 32 | 3 | FR (53%) | -- |
| AE | 30 | 1 | LK (100%) *(first hop)* | -- |
| AT | 9 | 1 | SG (100%) **gated** | SG |
| NL | 9 | 1 | AT (100%) **gated** | AT, SG |
| UK | 9 | 1 | NL (100%) **gated** | AT, NL, SG |
| GB | 9 | 1 | UK (100%) **gated** | AT, NL, SG, UK |

Gated relationships found: **HK** behind **CN** (91%), **AT** behind **SG** (100%), **NL** behind **AT** (100%), **UK** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

26,839 of 26,839 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 55.6% | 14,934 |
| `LK -> FR -> IN` | 19.9% | 5,334 |
| `LK -> IN` | 14.8% | 3,961 |
| `LK -> FR -> SG -> IN` | 5.7% | 1,533 |
| `LK -> US -> SG -> IN` | 1.9% | 503 |
| `LK -> US -> IN` | 1.2% | 312 |
| `LK -> CN -> HK -> SG -> IN` | 0.4% | 108 |
| `LK -> FR -> DE -> IN` | 0.2% | 53 |
| `LK -> AE -> IN` | 0.2% | 44 |
| `LK -> SG -> HK -> IN` | 0.1% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 63.7% | 17,090 |
| LK → SG | 55.8% | 14,979 |
| LK → FR | 25.8% | 6,920 |
| FR → IN | 19.9% | 5,334 |
| LK → IN | 14.8% | 3,961 |
| FR → SG | 5.7% | 1,533 |
| LK → US | 3.0% | 815 |
| US → SG | 1.9% | 503 |
| US → IN | 1.2% | 322 |
| HK → SG | 0.4% | 116 |
| LK → CN | 0.4% | 108 |
| CN → HK | 0.4% | 108 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 26,839 | 8 | SG (64%) | -- |
| SG | 17,135 | 5 | LK (87%) *(first hop)* | -- |
| FR | 6,920 | 1 | LK (100%) *(first hop)* | -- |
| US | 825 | 2 | LK (99%) *(first hop)* | -- |
| HK | 144 | 3 | CN (75%) | -- |
| CN | 108 | 1 | LK (100%) *(first hop)* | -- |
| DE | 53 | 1 | FR (100%) **gated** | FR |
| AE | 49 | 2 | LK (98%) *(first hop)* | -- |
| AT | 16 | 1 | SG (100%) **gated** | SG |
| NL | 16 | 1 | AT (100%) **gated** | AT, SG |
| UK | 16 | 1 | NL (100%) **gated** | AT, NL, SG |
| GB | 16 | 1 | UK (100%) **gated** | AT, NL, SG, UK |

Gated relationships found: **DE** behind **FR** (100%), **AT** behind **SG** (100%), **NL** behind **AT** (100%), **UK** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

20,858 of 20,858 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 49.3% | 10,283 |
| `LK -> FR -> IN` | 16.8% | 3,509 |
| `LK -> FR -> SG -> IN` | 13.7% | 2,865 |
| `LK -> FR -> GB -> IN` | 8.4% | 1,762 |
| `LK -> IN` | 7.3% | 1,514 |
| `LK -> US -> SG -> IN` | 1.9% | 394 |
| `LK -> US -> IN` | 1.2% | 249 |
| `LK -> FR -> NL -> GB -> IN` | 0.4% | 86 |
| `LK -> CN -> HK -> SG -> IN` | 0.4% | 77 |
| `LK -> SG -> HK -> IN` | 0.2% | 43 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 65.4% | 13,640 |
| LK → SG | 49.5% | 10,335 |
| LK → FR | 39.4% | 8,222 |
| FR → IN | 16.8% | 3,510 |
| FR → SG | 13.8% | 2,873 |
| GB → IN | 8.9% | 1,856 |
| FR → GB | 8.4% | 1,762 |
| LK → IN | 7.3% | 1,514 |
| LK → US | 3.1% | 656 |
| US → SG | 1.9% | 394 |
| US → IN | 1.2% | 249 |
| HK → SG | 0.4% | 87 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 20,855 | 7 | SG (65%) | -- |
| SG | 13,692 | 6 | LK (75%) *(first hop)* | -- |
| FR | 8,231 | 4 | LK (100%) *(first hop)* | -- |
| GB | 1,856 | 3 | FR (95%) **gated** | -- |
| US | 656 | 1 | LK (100%) *(first hop)* | -- |
| HK | 143 | 4 | CN (56%) | -- |
| NL | 94 | 2 | FR (91%) **gated** | -- |
| CN | 80 | 1 | LK (100%) *(first hop)* | -- |
| AE | 41 | 1 | LK (100%) *(first hop)* | -- |
| AT | 8 | 1 | SG (100%) **gated** | SG |
| UK | 8 | 1 | NL (100%) **gated** | AT, NL, SG |
| KW | 3 | 1 | AE (100%) **gated** | AE |

Gated relationships found: **GB** behind **FR** (95%), **NL** behind **FR** (91%), **AT** behind **SG** (100%), **UK** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

30,059 of 30,059 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 37.1% | 11,146 |
| `LK -> FR -> GB -> IN` | 28.4% | 8,524 |
| `LK -> FR -> SG -> IN` | 14.5% | 4,346 |
| `LK -> FR -> IN` | 8.1% | 2,432 |
| `LK -> IN` | 6.4% | 1,922 |
| `LK -> US -> SG -> IN` | 1.6% | 479 |
| `LK -> FR -> NL -> GB -> IN` | 1.3% | 385 |
| `LK -> US -> IN` | 0.9% | 271 |
| `LK -> SG -> AT -> IN` | 0.5% | 140 |
| `LK -> CN -> HK -> SG -> IN` | 0.3% | 105 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 53.8% | 16,179 |
| LK → FR | 52.2% | 15,698 |
| LK → SG | 37.8% | 11,353 |
| GB → IN | 29.7% | 8,933 |
| FR → GB | 28.4% | 8,524 |
| FR → SG | 14.5% | 4,346 |
| FR → IN | 8.1% | 2,432 |
| LK → IN | 6.4% | 1,922 |
| LK → US | 2.6% | 796 |
| US → SG | 1.6% | 483 |
| NL → GB | 1.3% | 395 |
| FR → NL | 1.3% | 385 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 30,059 | 8 | SG (54%) | -- |
| SG | 16,386 | 6 | LK (69%) *(first hop)* | -- |
| FR | 15,702 | 2 | LK (100%) *(first hop)* | -- |
| GB | 8,933 | 4 | FR (95%) **gated** | -- |
| US | 802 | 3 | LK (99%) *(first hop)* | -- |
| NL | 408 | 3 | FR (94%) **gated** | -- |
| HK | 305 | 4 | CN (40%) | -- |
| AT | 153 | 1 | SG (100%) **gated** | SG |
| CN | 121 | 1 | LK (100%) *(first hop)* | -- |
| AE | 85 | 1 | LK (100%) *(first hop)* | -- |
| UK | 13 | 1 | NL (100%) **gated** | AT, NL, SG |
| DE | 11 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **GB** behind **FR** (95%), **NL** behind **FR** (94%), **AT** behind **SG** (100%), **UK** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

10,453 of 10,453 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **IN**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 23.6% | 2,470 |
| `LK -> FR -> IN` | 23.5% | 2,453 |
| `LK -> FR -> GB -> IN` | 22.6% | 2,359 |
| `LK -> IN` | 10.9% | 1,142 |
| `LK -> FR -> SG -> IN` | 10.6% | 1,106 |
| `LK -> NL -> IN` | 6.2% | 646 |
| `LK -> US -> IN` | 1.1% | 113 |
| `LK -> AE -> IN` | 0.2% | 24 |
| `LK -> US -> SG -> IN` | 0.2% | 23 |
| `LK -> HK -> SG -> IN` | 0.2% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → FR | 56.6% | 5,918 |
| SG → IN | 34.7% | 3,623 |
| LK → SG | 24.4% | 2,549 |
| FR → IN | 23.5% | 2,457 |
| GB → IN | 22.6% | 2,366 |
| FR → GB | 22.6% | 2,359 |
| LK → IN | 10.9% | 1,142 |
| FR → SG | 10.6% | 1,106 |
| NL → IN | 6.4% | 664 |
| LK → NL | 6.2% | 646 |
| LK → US | 1.3% | 137 |
| US → IN | 1.1% | 113 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 10,453 | 11 | SG (35%) | -- |
| FR | 5,925 | 3 | LK (100%) *(first hop)* | -- |
| SG | 3,702 | 5 | LK (69%) *(first hop)* | -- |
| GB | 2,368 | 4 | FR (100%) **gated** | -- |
| NL | 690 | 4 | LK (94%) *(first hop)* | -- |
| US | 154 | 3 | LK (89%) *(first hop)* | -- |
| AE | 53 | 2 | LK (66%) *(first hop)* | -- |
| UK | 26 | 1 | NL (100%) **gated** | NL, SG |
| HK | 23 | 2 | LK (91%) *(first hop)* | -- |
| MY | 18 | 2 | SG (78%) | -- |
| AT | 10 | 1 | SG (100%) **gated** | SG |
| BG | 4 | 3 | FR (50%) | -- |

Gated relationships found: **GB** behind **FR** (100%), **UK** behind **NL** (100%), **AT** behind **SG** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

66,106 of 66,106 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> FR -> IN` | 40.7% | 26,934 |
| `LK -> IN` | 35.9% | 23,750 |
| `LK -> SG -> IN` | 12.9% | 8,539 |
| `LK -> NL -> IN` | 6.0% | 3,971 |
| `LK -> US -> IN` | 2.4% | 1,580 |
| `LK -> FR -> SG -> IN` | 0.5% | 330 |
| `LK -> SG -> AE -> IN` | 0.5% | 329 |
| `LK -> SG -> DE -> IN` | 0.2% | 134 |
| `LK -> FR -> GB -> IN` | 0.2% | 131 |
| `LK -> AE -> IN` | 0.2% | 115 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → FR | 41.5% | 27,404 |
| FR → IN | 40.7% | 26,934 |
| LK → IN | 35.9% | 23,750 |
| LK → SG | 13.9% | 9,176 |
| SG → IN | 13.5% | 8,894 |
| NL → IN | 6.1% | 4,049 |
| LK → NL | 6.0% | 3,971 |
| US → IN | 2.4% | 1,585 |
| LK → US | 2.4% | 1,584 |
| AE → IN | 0.7% | 444 |
| FR → SG | 0.5% | 338 |
| SG → AE | 0.5% | 329 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 66,087 | 12 | FR (41%) | -- |
| FR | 27,406 | 2 | LK (100%) *(first hop)* | -- |
| SG | 9,548 | 5 | LK (96%) *(first hop)* | -- |
| NL | 4,053 | 3 | LK (98%) *(first hop)* | -- |
| US | 1,607 | 5 | LK (99%) *(first hop)* | -- |
| AE | 473 | 2 | SG (70%) | -- |
| DE | 201 | 2 | SG (71%) | -- |
| GB | 145 | 4 | FR (90%) **gated** | -- |
| HK | 88 | 3 | SG (84%) **gated** | -- |
| BG | 54 | 1 | HK (100%) **gated** | HK |
| AU | 9 | 2 | SG (89%) **gated** | -- |
| MY | 9 | 2 | SG (56%) | -- |

Gated relationships found: **GB** behind **FR** (90%), **HK** behind **SG** (84%), **BG** behind **HK** (100%), **AU** behind **SG** (89%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

46,438 of 46,438 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> FR -> IN` | 38.7% | 17,958 |
| `LK -> IN` | 38.4% | 17,845 |
| `LK -> SG -> IN` | 12.5% | 5,806 |
| `LK -> NL -> IN` | 5.6% | 2,615 |
| `LK -> SG -> MY -> IN` | 2.1% | 964 |
| `LK -> DE -> IN` | 0.5% | 237 |
| `LK -> US -> IN` | 0.5% | 228 |
| `LK -> FR -> LV -> IN` | 0.3% | 157 |
| `LK -> NL -> FR -> IN` | 0.2% | 116 |
| `LK -> FR -> SG -> IN` | 0.2% | 97 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → FR | 39.3% | 18,261 |
| FR → IN | 39.0% | 18,094 |
| LK → IN | 38.4% | 17,845 |
| LK → SG | 15.0% | 6,968 |
| SG → IN | 12.8% | 5,955 |
| LK → NL | 5.9% | 2,731 |
| NL → IN | 5.7% | 2,653 |
| MY → IN | 2.1% | 969 |
| SG → MY | 2.1% | 964 |
| DE → IN | 0.7% | 319 |
| LK → US | 0.5% | 248 |
| LK → DE | 0.5% | 237 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 46,436 | 12 | FR (39%) | -- |
| FR | 18,397 | 4 | LK (99%) *(first hop)* | -- |
| SG | 7,122 | 4 | LK (98%) *(first hop)* | -- |
| NL | 2,771 | 3 | LK (99%) *(first hop)* | -- |
| MY | 969 | 2 | SG (99%) **gated** | -- |
| DE | 319 | 3 | LK (74%) *(first hop)* | -- |
| US | 249 | 2 | LK (100%) *(first hop)* | -- |
| LV | 167 | 2 | FR (94%) **gated** | -- |
| AE | 152 | 2 | LK (85%) *(first hop)* | -- |
| AU | 61 | 1 | SG (100%) **gated** | SG |
| GB | 51 | 2 | FR (96%) **gated** | -- |
| HK | 9 | 2 | SG (56%) | -- |

Gated relationships found: **MY** behind **SG** (99%), **LV** behind **FR** (94%), **AU** behind **SG** (100%), **GB** behind **FR** (96%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

91,125 of 91,125 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> IN` | 36.7% | 33,452 |
| `LK -> HK -> SG -> IN` | 24.8% | 22,617 |
| `LK -> SG -> IN` | 18.5% | 16,864 |
| `LK -> FR -> IN` | 9.3% | 8,486 |
| `LK -> HK -> SG -> ES -> IN` | 3.0% | 2,773 |
| `LK -> HK -> IN` | 2.6% | 2,372 |
| `LK -> FR -> SG -> IN` | 1.9% | 1,712 |
| `LK -> SG -> MY -> IN` | 1.3% | 1,212 |
| `LK -> US -> IN` | 0.9% | 844 |
| `LK -> NL -> IN` | 0.2% | 220 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 45.3% | 41,252 |
| LK → IN | 36.7% | 33,452 |
| LK → HK | 30.5% | 27,762 |
| HK → SG | 27.9% | 25,390 |
| LK → SG | 19.9% | 18,167 |
| LK → FR | 11.2% | 10,202 |
| FR → IN | 9.5% | 8,684 |
| SG → ES | 3.1% | 2,782 |
| ES → IN | 3.1% | 2,782 |
| HK → IN | 2.7% | 2,473 |
| FR → SG | 1.9% | 1,714 |
| SG → MY | 1.3% | 1,212 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 91,123 | 12 | SG (45%) | -- |
| SG | 45,358 | 6 | HK (56%) | -- |
| HK | 27,863 | 2 | LK (100%) *(first hop)* | -- |
| FR | 10,402 | 4 | LK (98%) *(first hop)* | -- |
| ES | 2,782 | 1 | SG (100%) **gated** | SG |
| MY | 1,212 | 1 | SG (100%) **gated** | SG |
| US | 891 | 4 | LK (98%) *(first hop)* | -- |
| NL | 400 | 1 | LK (100%) *(first hop)* | -- |
| AE | 152 | 1 | LK (100%) *(first hop)* | -- |
| CN | 101 | 1 | LK (100%) *(first hop)* | -- |
| AU | 95 | 2 | SG (86%) **gated** | SG |
| DE | 12 | 1 | LK (100%) *(first hop)* | -- |

Gated relationships found: **ES** behind **SG** (100%), **MY** behind **SG** (100%), **AU** behind **SG** (86%), **CA** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

10,880 of 10,880 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> SG -> IN` | 34.3% | 3,732 |
| `LK -> IN` | 30.2% | 3,286 |
| `LK -> FR -> IN` | 15.4% | 1,680 |
| `LK -> HK -> IN` | 12.2% | 1,322 |
| `LK -> FR -> SG -> IN` | 5.5% | 598 |
| `LK -> HK -> SG -> IN` | 1.8% | 198 |
| `LK -> CN -> HK -> IN` | 0.3% | 29 |
| `LK -> AE -> IN` | 0.2% | 19 |
| `LK -> FR -> US` | 0.0% | 3 |
| `LK -> FR -> ES -> US` | 0.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| SG → IN | 41.7% | 4,532 |
| LK → SG | 34.3% | 3,733 |
| LK → IN | 30.2% | 3,286 |
| LK → FR | 21.0% | 2,284 |
| FR → IN | 15.5% | 1,681 |
| LK → HK | 14.0% | 1,522 |
| HK → IN | 12.4% | 1,351 |
| FR → SG | 5.5% | 598 |
| HK → SG | 1.8% | 198 |
| LK → CN | 0.3% | 29 |
| CN → HK | 0.3% | 29 |
| LK → AE | 0.2% | 21 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 10,869 | 5 | SG (42%) | -- |
| SG | 4,533 | 5 | LK (82%) *(first hop)* | -- |
| FR | 2,285 | 2 | LK (100%) *(first hop)* | -- |
| HK | 1,551 | 2 | LK (98%) *(first hop)* | -- |
| CN | 29 | 1 | LK (100%) *(first hop)* | -- |
| AE | 21 | 1 | LK (100%) *(first hop)* | -- |
| US | 10 | 3 | LK (40%) *(first hop)* | -- |
| ES | 3 | 1 | FR (100%) **gated** | FR |
| PH | 2 | 1 | HK (100%) **gated** | HK |
| NL | 1 | 1 | LK (100%) *(first hop)* | -- |
| IE | 1 | 1 | NL (100%) **gated** | NL |

Gated relationships found: **ES** behind **FR** (100%), **PH** behind **HK** (100%), **IE** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

6,704 of 6,704 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `LK -> IN` | 50.0% | 3,355 |
| `LK -> SG -> IN` | 20.2% | 1,354 |
| `LK -> HK -> SG -> IN` | 13.8% | 927 |
| `LK -> FR -> SG -> IN` | 6.6% | 443 |
| `LK -> HK -> IN` | 5.0% | 337 |
| `LK -> FR -> IN` | 3.0% | 198 |
| `LK -> SG -> FR -> IN` | 0.3% | 23 |
| `LK -> FR -> US` | 0.2% | 16 |
| `LK -> SG -> US` | 0.2% | 13 |
| `LK -> AE -> DE -> FR -> IN` | 0.1% | 10 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| LK → IN | 50.1% | 3,358 |
| SG → IN | 40.6% | 2,725 |
| LK → SG | 20.7% | 1,390 |
| LK → HK | 18.9% | 1,264 |
| HK → SG | 13.8% | 927 |
| LK → FR | 10.0% | 673 |
| FR → SG | 6.6% | 443 |
| HK → IN | 5.0% | 337 |
| FR → IN | 3.5% | 232 |
| SG → FR | 0.3% | 23 |
| FR → US | 0.3% | 19 |
| LK → AE | 0.3% | 18 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 6,666 | 7 | LK (50%) *(first hop)* | -- |
| SG | 2,761 | 4 | LK (50%) *(first hop)* | -- |
| HK | 1,264 | 1 | LK (100%) *(first hop)* | -- |
| FR | 707 | 3 | LK (95%) *(first hop)* | -- |
| US | 46 | 7 | FR (41%) | -- |
| AE | 18 | 1 | LK (100%) *(first hop)* | -- |
| GB | 16 | 4 | FR (62%) | -- |
| DE | 11 | 2 | AE (91%) **gated** | AE |
| CA | 3 | 1 | GB (100%) **gated** | FR, GB |
| JP | 2 | 1 | IN (100%) **gated** | IN |
| SE | 1 | 1 | FR (100%) **gated** | FR |

Gated relationships found: **DE** behind **AE** (91%), **CA** behind **GB** (100%), **JP** behind **IN** (100%), **SE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **85.8%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.334$, top operator AS64049 carries 35.0% of tests (337 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.334$, top operator AS64049 carries 35.0% of tests (337 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.499$, top operator AS64049 carries 50.5% of tests (1,880 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 4,610 | 85.8% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 1,765 | 32.8% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 1,726 | 32.1% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 159 | 3.0% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 84 | 1.6% |
| 6 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 45 | 0.8% |
| 7 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 29 | 0.5% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 15 | 0.3% |
| 9 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 4,487 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 132 | 0.36 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 616 | 0.51 | [AS6453](https://asrank.caida.org/asns/6453) (37%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 91 | 0.53 | [AS6453](https://asrank.caida.org/asns/6453) (54%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 49 | 0.37 | [AS45489](https://asrank.caida.org/asns/45489) (51%) |


### February 2025

Chokepoint coverage: **80.8%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.317$, top operator AS64049 carries 35.7% of tests (979 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.317$, top operator AS64049 carries 35.7% of tests (979 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.461$, top operator AS64049 carries 49.6% of tests (4,871 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 11,962 | 80.8% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 4,934 | 33.3% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 4,584 | 31.0% |
| 4 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 601 | 4.1% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 450 | 3.0% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 303 | 2.0% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 53 | 0.4% |
| 8 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 43 | 0.3% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 10 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 11,455 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 33 | 1.00 | [AS2914](https://asrank.caida.org/asns/2914) (100%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 590 | 0.30 | [AS6453](https://asrank.caida.org/asns/6453) (36%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 1,571 | 0.50 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 552 | 0.42 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 597 | 0.32 | [AS64049](https://asrank.caida.org/asns/64049) (39%) |


### March 2025

Chokepoint coverage: **76.0%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.320$, top operator AS6453 carries 35.5% of tests (1,003 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.320$, top operator AS6453 carries 35.5% of tests (1,003 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.461$, top operator AS6453 carries 48.0% of tests (4,223 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 10,199 | 76.0% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 4,415 | 32.9% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 4,403 | 32.8% |
| 4 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 588 | 4.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 517 | 3.9% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 357 | 2.7% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 278 | 2.1% |
| 8 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 84 | 0.6% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 6 | 0.0% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 4 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 9,309 | 0.33 | [AS45489](https://asrank.caida.org/asns/45489) (34%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 537 | 0.32 | [AS6453](https://asrank.caida.org/asns/6453) (34%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 1,773 | 0.49 | [AS6453](https://asrank.caida.org/asns/6453) (38%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 1,140 | 0.49 | [AS64049](https://asrank.caida.org/asns/64049) (34%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 665 | 0.29 | [AS6453](https://asrank.caida.org/asns/6453) (36%) |


### April 2025

Chokepoint coverage: **83.8%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.328$, top operator AS6453 carries 34.9% of tests (1,116 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.328$, top operator AS6453 carries 35.0% of tests (1,124 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.485$, top operator AS6453 carries 49.6% of tests (6,127 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 15,143 | 83.8% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 5,922 | 32.8% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 5,839 | 32.3% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 460 | 2.5% |
| 5 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 345 | 1.9% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 198 | 1.1% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 178 | 1.0% |
| 8 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 23 | 0.1% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 12 | 0.1% |
| 10 | [AS7473](https://asrank.caida.org/asns/7473) | Singapore Telecommunications . | SG | 9 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 14,741 | 0.33 | [AS45489](https://asrank.caida.org/asns/45489) (34%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 219 | 0.30 | [AS6453](https://asrank.caida.org/asns/6453) (40%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,114 | 0.49 | [AS64049](https://asrank.caida.org/asns/64049) (31%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 563 | 0.46 | [AS64049](https://asrank.caida.org/asns/64049) (30%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 430 | 0.34 | [AS64049](https://asrank.caida.org/asns/64049) (43%) |


### May 2025

Chokepoint coverage: **86.2%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.323$, top operator AS6453 carries 35.1% of tests (844 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.323$, top operator AS6453 carries 35.1% of tests (844 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.474$, top operator AS6453 carries 49.8% of tests (7,574 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 20,420 | 86.2% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 8,025 | 33.9% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 7,665 | 32.4% |
| 4 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 645 | 2.7% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 552 | 2.3% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 280 | 1.2% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 241 | 1.0% |
| 8 | [AS7473](https://asrank.caida.org/asns/7473) | Singapore Telecommunications . | SG | 85 | 0.4% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 85 | 0.4% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 36 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 19,884 | 0.33 | [AS45489](https://asrank.caida.org/asns/45489) (34%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 602 | 0.33 | [AS6453](https://asrank.caida.org/asns/6453) (39%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,240 | 0.44 | [AS6453](https://asrank.caida.org/asns/6453) (36%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 599 | 0.49 | [AS6453](https://asrank.caida.org/asns/6453) (36%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 367 | 0.34 | [AS15412](https://asrank.caida.org/asns/15412) (37%) |


### June 2025

Chokepoint coverage: **84.0%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.322$, top operator AS64049 carries 35.6% of tests (3,674 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.322$, top operator AS64049 carries 35.6% of tests (3,674 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.470$, top operator AS64049 carries 49.7% of tests (21,688 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 56,561 | 84.0% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 22,672 | 33.7% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 21,508 | 32.0% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,618 | 2.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,444 | 2.1% |
| 6 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 1,438 | 2.1% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 794 | 1.2% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 451 | 0.7% |
| 9 | [AS7473](https://asrank.caida.org/asns/7473) | Singapore Telecommunications . | SG | 37 | 0.1% |
| 10 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 37 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 54,049 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (34%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 121 | 0.66 | [AS2914](https://asrank.caida.org/asns/2914) (67%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 1,108 | 0.30 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 5,882 | 0.42 | [AS64049](https://asrank.caida.org/asns/64049) (31%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 4,946 | 0.49 | [AS64049](https://asrank.caida.org/asns/64049) (34%) |
| [AS132124](https://asrank.caida.org/asns/132124) (Information and Communic.) | 5 | 0.68 | [AS45489](https://asrank.caida.org/asns/45489) (80%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 1,197 | 0.33 | [AS15412](https://asrank.caida.org/asns/15412) (35%) |


### July 2025

Chokepoint coverage: **83.3%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.367$, top operator AS64049 carries 42.2% of tests (2,875 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.367$, top operator AS64049 carries 42.2% of tests (2,875 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.477$, top operator AS64049 carries 49.6% of tests (15,558 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 72,695 | 83.3% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 35,580 | 40.8% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 34,404 | 39.4% |
| 4 | [AS7642](https://asrank.caida.org/asns/7642) | Dhiraagu Internet Services | MV | 9,158 | 10.5% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2,956 | 3.4% |
| 6 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 2,044 | 2.3% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,020 | 2.3% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1,437 | 1.6% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,001 | 1.1% |
| 10 | [AS9329](https://asrank.caida.org/asns/9329) | Sri Lanka Telecom Internet | LK | 105 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8560](https://asrank.caida.org/asns/8560) (1&1 Internet SE) | 7 | 0.00 | direct |
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 67,798 | 0.36 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 11 | 0.00 | direct |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 62 | 0.52 | [AS2914](https://asrank.caida.org/asns/2914) (18%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 1,741 | 0.31 | [AS64049](https://asrank.caida.org/asns/64049) (40%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 7,450 | 0.41 | [AS64049](https://asrank.caida.org/asns/64049) (42%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 7,918 | 0.48 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS132124](https://asrank.caida.org/asns/132124) (Information and Communic.) | 105 | 0.49 | [AS6453](https://asrank.caida.org/asns/6453) (60%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 2,173 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (42%) |


### August 2025

Chokepoint coverage: **84.0%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.475$, top operator AS64049 carries 50.4% of tests (195 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.475$, top operator AS64049 carries 50.5% of tests (197 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.485$, top operator AS64049 carries 51.0% of tests (502 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 24,969 | 84.0% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 14,892 | 50.1% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 13,844 | 46.6% |
| 4 | [AS7642](https://asrank.caida.org/asns/7642) | Dhiraagu Internet Services | MV | 5,494 | 18.5% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,049 | 3.5% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 754 | 2.5% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 477 | 1.6% |
| 8 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 429 | 1.4% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 242 | 0.8% |
| 10 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 89 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 23,485 | 0.49 | [AS64049](https://asrank.caida.org/asns/64049) (50%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 11 | 0.00 | direct |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 46 | 0.59 | [AS174](https://asrank.caida.org/asns/174) (11%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 295 | 0.45 | [AS64049](https://asrank.caida.org/asns/64049) (50%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,257 | 0.42 | [AS64049](https://asrank.caida.org/asns/64049) (51%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 3,051 | 0.46 | [AS64049](https://asrank.caida.org/asns/64049) (55%) |
| [AS132124](https://asrank.caida.org/asns/132124) (Information and Communic.) | 9 | 1.00 | [AS6453](https://asrank.caida.org/asns/6453) (100%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 560 | 0.48 | [AS6453](https://asrank.caida.org/asns/6453) (49%) |


### September 2025

Chokepoint coverage: **83.4%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.267$, top operator AS64049 carries 35.3% of tests (1,050 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.267$, top operator AS64049 carries 35.3% of tests (1,073 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.360$, top operator AS64049 carries 45.5% of tests (6,454 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 20,857 | 83.4% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 8,787 | 35.1% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 8,448 | 33.8% |
| 4 | [AS4755](https://asrank.caida.org/asns/4755) | Tata Communications AS4755 | IN | 1,767 | 7.1% |
| 5 | [AS45117](https://asrank.caida.org/asns/45117) | Ishan Netsol | IN | 1,462 | 5.8% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,033 | 4.1% |
| 7 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 844 | 3.4% |
| 8 | [AS18229](https://asrank.caida.org/asns/18229) | CtrlS Datacenters | IN | 805 | 3.2% |
| 9 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 466 | 1.9% |
| 10 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 255 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 19,796 | 0.28 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS13335](https://asrank.caida.org/asns/13335) (Cloudflare, Inc.) | 11 | 1.00 | [AS45117](https://asrank.caida.org/asns/45117) (91%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 9 | 0.39 | [AS6453](https://asrank.caida.org/asns/6453) (33%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 483 | 0.24 | [AS64049](https://asrank.caida.org/asns/64049) (29%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,302 | 0.30 | [AS64049](https://asrank.caida.org/asns/64049) (31%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 2,170 | 0.35 | [AS64049](https://asrank.caida.org/asns/64049) (43%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 231 | 0.28 | [AS6453](https://asrank.caida.org/asns/6453) (32%) |


### October 2025

Chokepoint coverage: **85.3%** of international tests traverse the single most-used transit AS (AS45489), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.379$, top operator AS64049 carries 45.3% of tests (375 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.381$, top operator AS64049 carries 45.5% of tests (448 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.414$, top operator AS64049 carries 47.5% of tests (1,689 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 25,315 | 85.3% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 13,880 | 46.7% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 13,295 | 44.8% |
| 4 | [AS4755](https://asrank.caida.org/asns/4755) | Tata Communications AS4755 | IN | 1,903 | 6.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,873 | 6.3% |
| 6 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 396 | 1.3% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 396 | 1.3% |
| 8 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 265 | 0.9% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 36 | 0.1% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 22 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 23,548 | 0.38 | [AS64049](https://asrank.caida.org/asns/64049) (44%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 499 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (43%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,525 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (44%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 2,785 | 0.43 | [AS64049](https://asrank.caida.org/asns/64049) (56%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 329 | 0.40 | [AS64049](https://asrank.caida.org/asns/64049) (47%) |


### November 2025

Chokepoint coverage: **74.2%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.432$, top operator AS64049 carries 47.8% of tests (155 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.436$, top operator AS64049 carries 48.1% of tests (218 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.470$, top operator AS64049 carries 50.0% of tests (634 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 8,122 | 74.2% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 5,163 | 47.1% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 4,837 | 44.2% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,008 | 9.2% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 160 | 1.5% |
| 6 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 158 | 1.4% |
| 7 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 66 | 0.6% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 41 | 0.4% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 22 | 0.2% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 6 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 7,850 | 0.44 | [AS6453](https://asrank.caida.org/asns/6453) (48%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 142 | 0.42 | [AS64049](https://asrank.caida.org/asns/64049) (53%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 1,033 | 0.40 | [AS64049](https://asrank.caida.org/asns/64049) (40%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 1,772 | 0.47 | [AS64049](https://asrank.caida.org/asns/64049) (58%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 156 | 0.48 | [AS6453](https://asrank.caida.org/asns/6453) (54%) |


### December 2025

Chokepoint coverage: **60.2%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.466$, top operator AS64049 carries 52.7% of tests (216 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.474$, top operator AS64049 carries 53.2% of tests (319 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.474$, top operator AS64049 carries 53.2% of tests (319 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 7,107 | 60.2% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 6,112 | 51.8% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 5,018 | 42.5% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,681 | 14.2% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 266 | 2.3% |
| 6 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 240 | 2.0% |
| 7 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 101 | 0.9% |
| 8 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 53 | 0.4% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 27 | 0.2% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 15 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 6,973 | 0.48 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 11 | 1.00 | [AS6453](https://asrank.caida.org/asns/6453) (9%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 256 | 0.43 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 1,511 | 0.42 | [AS6453](https://asrank.caida.org/asns/6453) (43%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 2,757 | 0.47 | [AS64049](https://asrank.caida.org/asns/64049) (57%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 297 | 0.50 | [AS64049](https://asrank.caida.org/asns/64049) (57%) |


### January 2026

Chokepoint coverage: **67.3%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.460$, top operator AS6453 carries 48.9% of tests (403 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.468$, top operator AS6453 carries 49.3% of tests (588 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.471$, top operator AS6453 carries 49.5% of tests (659 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 15,749 | 67.3% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 11,247 | 48.1% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 10,805 | 46.2% |
| 4 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 7,113 | 30.4% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,664 | 11.4% |
| 6 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 496 | 2.1% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 490 | 2.1% |
| 8 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 319 | 1.4% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 134 | 0.6% |
| 10 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 31 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 15,811 | 0.47 | [AS6453](https://asrank.caida.org/asns/6453) (50%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 455 | 0.46 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,899 | 0.45 | [AS6453](https://asrank.caida.org/asns/6453) (51%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 3,477 | 0.47 | [AS64049](https://asrank.caida.org/asns/64049) (56%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 177 | 0.73 | [AS174](https://asrank.caida.org/asns/174) (32%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 581 | 0.49 | [AS6453](https://asrank.caida.org/asns/6453) (49%) |


### February 2026

Chokepoint coverage: **64.3%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.458$, top operator AS6453 carries 49.0% of tests (229 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.462$, top operator AS6453 carries 49.2% of tests (298 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.472$, top operator AS6453 carries 49.7% of tests (485 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 10,589 | 64.3% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 7,957 | 48.3% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 7,575 | 46.0% |
| 4 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 5,151 | 31.3% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,779 | 10.8% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 497 | 3.0% |
| 7 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 289 | 1.8% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 114 | 0.7% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 29 | 0.2% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 29 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 11,184 | 0.47 | [AS6453](https://asrank.caida.org/asns/6453) (51%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 15 | 0.41 | [AS54825](https://asrank.caida.org/asns/54825) (33%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 203 | 0.43 | [AS64049](https://asrank.caida.org/asns/64049) (47%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,201 | 0.45 | [AS6453](https://asrank.caida.org/asns/6453) (51%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 2,449 | 0.47 | [AS64049](https://asrank.caida.org/asns/64049) (59%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 428 | 0.49 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |


### March 2026

Chokepoint coverage: **66.1%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.448$, top operator AS6453 carries 48.2% of tests (443 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.455$, top operator AS6453 carries 48.6% of tests (665 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.466$, top operator AS6453 carries 49.2% of tests (972 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 17,739 | 66.1% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 12,730 | 47.4% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 12,226 | 45.6% |
| 4 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 8,899 | 33.2% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,449 | 9.1% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 766 | 2.9% |
| 7 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 426 | 1.6% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 191 | 0.7% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 64 | 0.2% |
| 10 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 45 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 19,178 | 0.47 | [AS6453](https://asrank.caida.org/asns/6453) (51%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 210 | 0.48 | [AS64049](https://asrank.caida.org/asns/64049) (59%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 3,157 | 0.36 | [AS6453](https://asrank.caida.org/asns/6453) (41%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 3,589 | 0.42 | [AS64049](https://asrank.caida.org/asns/64049) (53%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 705 | 0.50 | [AS64049](https://asrank.caida.org/asns/64049) (50%) |


### April 2026

Chokepoint coverage: **65.7%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.417$, top operator AS6453 carries 46.1% of tests (446 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.425$, top operator AS6453 carries 46.6% of tests (640 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.435$, top operator AS6453 carries 47.1% of tests (880 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 13,702 | 65.7% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 9,413 | 45.1% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 9,181 | 44.0% |
| 4 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 3,976 | 19.1% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3,290 | 15.8% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 1,505 | 7.2% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,254 | 6.0% |
| 8 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 338 | 1.6% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 30 | 0.1% |
| 10 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 8 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 14,906 | 0.46 | [AS6453](https://asrank.caida.org/asns/6453) (50%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 171 | 0.45 | [AS64049](https://asrank.caida.org/asns/64049) (57%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 2,703 | 0.31 | [AS6453](https://asrank.caida.org/asns/6453) (32%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 2,496 | 0.39 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 579 | 0.50 | [AS64049](https://asrank.caida.org/asns/64049) (51%) |


### May 2026

Chokepoint coverage: **63.8%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.425$, top operator AS64049 carries 47.0% of tests (568 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.428$, top operator AS64049 carries 47.1% of tests (663 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.436$, top operator AS64049 carries 47.6% of tests (933 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 19,190 | 63.8% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 13,858 | 46.1% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 13,269 | 44.1% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 8,284 | 27.6% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 2,084 | 6.9% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2,045 | 6.8% |
| 7 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 1,828 | 6.1% |
| 8 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 635 | 2.1% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 64 | 0.2% |
| 10 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 55 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 21,567 | 0.46 | [AS6453](https://asrank.caida.org/asns/6453) (48%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 303 | 0.46 | [AS64049](https://asrank.caida.org/asns/64049) (49%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 3,875 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (34%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 3,326 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (51%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 988 | 0.50 | [AS64049](https://asrank.caida.org/asns/64049) (50%) |


### June 2026

Chokepoint coverage: **74.8%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.288$, top operator AS64049 carries 40.5% of tests (273 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.298$, top operator AS64049 carries 41.6% of tests (531 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.348$, top operator AS64049 carries 45.5% of tests (1,397 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 7,817 | 74.8% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 4,125 | 39.5% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 2,849 | 27.3% |
| 4 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,984 | 19.0% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,817 | 17.4% |
| 6 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 609 | 5.8% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 341 | 3.3% |
| 8 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 42 | 0.4% |
| 9 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 37 | 0.4% |
| 10 | [AS60380](https://asrank.caida.org/asns/60380) | Michael Rottmann trading as P. | DE | 8 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 9,223 | 0.29 | [AS64049](https://asrank.caida.org/asns/64049) (40%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 71 | 0.51 | [AS64049](https://asrank.caida.org/asns/64049) (56%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 802 | 0.30 | [AS64049](https://asrank.caida.org/asns/64049) (33%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 347 | 0.31 | [AS64049](https://asrank.caida.org/asns/64049) (30%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 10 | 0.80 | [AS64049](https://asrank.caida.org/asns/64049) (80%) |


### July 2026

Chokepoint coverage: **74.3%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.482$, top operator AS9498 carries 66.2% of tests (10,131 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.492$, top operator AS9498 carries 66.9% of tests (10,760 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.528$, top operator AS9498 carries 69.4% of tests (12,747 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 49,134 | 74.3% |
| 2 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 37,093 | 56.1% |
| 3 | [AS133243](https://asrank.caida.org/asns/133243) | Weblink Infoways Private Limi. | IN | 10,989 | 16.6% |
| 4 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 2,949 | 4.5% |
| 5 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 1,667 | 2.5% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,515 | 2.3% |
| 7 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 726 | 1.1% |
| 8 | [AS4755](https://asrank.caida.org/asns/4755) | Tata Communications AS4755 | IN | 460 | 0.7% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 429 | 0.6% |
| 10 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 326 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 49,563 | 0.46 | [AS9498](https://asrank.caida.org/asns/9498) (64%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 7 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 330 | 0.63 | [AS18101](https://asrank.caida.org/asns/18101) (78%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 11,566 | 0.51 | [AS9498](https://asrank.caida.org/asns/9498) (12%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 4,122 | 0.92 | [AS9498](https://asrank.caida.org/asns/9498) (93%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 518 | 0.41 | [AS6453](https://asrank.caida.org/asns/6453) (3%) |


### August 2026

Chokepoint coverage: **67.6%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.527$, top operator AS9498 carries 69.1% of tests (9,885 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.301$, top operator AS9498 carries 36.7% of tests (11,380 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.554$, top operator AS9498 carries 70.8% of tests (10,801 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 31,396 | 67.6% |
| 2 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 25,254 | 54.4% |
| 3 | [AS133243](https://asrank.caida.org/asns/133243) | Weblink Infoways Private Limi. | IN | 7,973 | 17.2% |
| 4 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 1,312 | 2.8% |
| 5 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 607 | 1.3% |
| 6 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 560 | 1.2% |
| 7 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 452 | 1.0% |
| 8 | [AS18101](https://asrank.caida.org/asns/18101) | Reliance Communications | IN | 400 | 0.9% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 188 | 0.4% |
| 10 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 169 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 31,976 | 0.51 | [AS9498](https://asrank.caida.org/asns/9498) (66%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 178 | 0.94 | [AS9498](https://asrank.caida.org/asns/9498) (94%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 473 | 0.62 | [AS18101](https://asrank.caida.org/asns/18101) (78%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 9,987 | 0.57 | [AS9498](https://asrank.caida.org/asns/9498) (9%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 3,233 | 0.95 | [AS9498](https://asrank.caida.org/asns/9498) (95%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 588 | 0.34 | [AS6453](https://asrank.caida.org/asns/6453) (2%) |


### September 2026

Chokepoint coverage: **71.3%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.166$, top operator AS18101 carries 31.2% of tests (15,182 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.171$, top operator AS18101 carries 32.1% of tests (17,270 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.196$, top operator AS18101 carries 35.3% of tests (23,997 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 64,972 | 71.3% |
| 2 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 27,610 | 30.3% |
| 3 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 25,645 | 28.1% |
| 4 | [AS18101](https://asrank.caida.org/asns/18101) | Reliance Communications | IN | 23,674 | 26.0% |
| 5 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 10,848 | 11.9% |
| 6 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 10,205 | 11.2% |
| 7 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 8,694 | 9.5% |
| 8 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 7,186 | 7.9% |
| 9 | [AS133243](https://asrank.caida.org/asns/133243) | Weblink Infoways Private Limi. | IN | 5,292 | 5.8% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,957 | 2.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 67,775 | 0.18 | [AS18101](https://asrank.caida.org/asns/18101) (34%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 242 | 0.56 | [AS9498](https://asrank.caida.org/asns/9498) (69%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 836 | 0.27 | [AS18101](https://asrank.caida.org/asns/18101) (42%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 15,810 | 0.45 | [AS6453](https://asrank.caida.org/asns/6453) (16%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 5,711 | 0.42 | [AS9498](https://asrank.caida.org/asns/9498) (40%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 751 | 0.46 | [AS6453](https://asrank.caida.org/asns/6453) (19%) |


### October 2026

Chokepoint coverage: **71.7%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.290$, top operator AS64049 carries 36.6% of tests (804 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.317$, top operator AS64049 carries 38.4% of tests (1,279 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.317$, top operator AS64049 carries 38.4% of tests (1,281 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 7,797 | 71.7% |
| 2 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 3,690 | 33.9% |
| 3 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 3,591 | 33.0% |
| 4 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 2,111 | 19.4% |
| 5 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 1,523 | 14.0% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 226 | 2.1% |
| 7 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 128 | 1.2% |
| 8 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 34 | 0.3% |
| 9 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 19 | 0.2% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 10 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 9,059 | 0.28 | [AS64049](https://asrank.caida.org/asns/64049) (37%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 14 | 0.34 | [AS1299](https://asrank.caida.org/asns/1299) (29%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 52 | 0.38 | [AS64049](https://asrank.caida.org/asns/64049) (48%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 1,172 | 0.51 | [AS6453](https://asrank.caida.org/asns/6453) (54%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 512 | 0.35 | [AS2914](https://asrank.caida.org/asns/2914) (29%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 71 | 0.53 | [AS64049](https://asrank.caida.org/asns/64049) (62%) |


### November 2026

Chokepoint coverage: **59.4%** of international tests traverse the single most-used transit AS (AS45489), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.515$, top operator AS6453 carries 65.9% of tests (1,438 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.579$, top operator AS6453 carries 70.1% of tests (1,754 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.579$, top operator AS6453 carries 70.2% of tests (1,755 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45489](https://asrank.caida.org/asns/45489) | Sri Lanka Telecom Global | LK | 3,981 | 59.4% |
| 2 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 3,472 | 51.8% |
| 3 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 1,459 | 21.8% |
| 4 | [AS3491](https://asrank.caida.org/asns/3491) | PCCW Global | HK | 1,303 | 19.4% |
| 5 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 193 | 2.9% |
| 6 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 121 | 1.8% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 105 | 1.6% |
| 8 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 63 | 0.9% |
| 9 | [AS15412](https://asrank.caida.org/asns/15412) | FLAG Telecom | GB | 25 | 0.4% |
| 10 | [AS8966](https://asrank.caida.org/asns/8966) | Etisalat | AE | 18 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) (Sri Lanka Telecom Intern.) | 5,614 | 0.50 | [AS6453](https://asrank.caida.org/asns/6453) (52%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 11 | 0.62 | [AS6453](https://asrank.caida.org/asns/6453) (55%) |
| [AS17470](https://asrank.caida.org/asns/17470) (Etisalat Lanka (Pvt) Ltd.) | 23 | 0.50 | [AS6453](https://asrank.caida.org/asns/6453) (52%) |
| [AS18001](https://asrank.caida.org/asns/18001) (Dialog Telekom Ltd) | 786 | 0.68 | [AS6453](https://asrank.caida.org/asns/6453) (51%) |
| [AS45356](https://asrank.caida.org/asns/45356) (IS Group, No:108, W A D .) | 236 | 0.52 | [AS6453](https://asrank.caida.org/asns/6453) (50%) |
| [AS132447](https://asrank.caida.org/asns/132447) (Hutchison Telecommunicat.) | 34 | 0.53 | [AS6453](https://asrank.caida.org/asns/6453) (56%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0695), and lowest for **3 AS hops** (mean loss 0.0264). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 204 | 0.0003 | 0.0412 | [0.0000, 0.0190] |
| 3 | 199 | 0.0000 | 0.0264 | [0.0000, 0.0049] |
| 4 | 219 | 0.0014 | 0.0695 | [0.0000, 0.0724] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0639), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 121 | 676 | 0.0459 | 0.0615 |
| 1,000–5,000 km | 1,389 | 2,603 | 0.0390 | 0.0639 |
| $>5{,}000$ km | 3,865 | 5,697 | 0.0071 | 0.0546 |

### February 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0453), and lowest for **5 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 526 | 0.0000 | 0.0245 | [0.0000, 0.0060] |
| 3 | 514 | 0.0000 | 0.0291 | [0.0000, 0.0077] |
| 4 | 516 | 0.0000 | 0.0453 | [0.0000, 0.0158] |
| 5 | 3 | 0.0001 | 0.0001 | [0.0001, 0.0001] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0598), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 33 | 35 | 0.0004 | 0.0028 |
| 200–1,000 km | 371 | 677 | 0.0111 | 0.0573 |
| 1,000–5,000 km | 3,554 | 2,607 | 0.0259 | 0.0598 |
| $>5{,}000$ km | 10,840 | 5,694 | 0.0051 | 0.0560 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0493), and lowest for **5 AS hops** (mean loss 0.0027). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 526 | 0.0001 | 0.0245 | [0.0000, 0.0118] |
| 3 | 565 | 0.0000 | 0.0301 | [0.0000, 0.0299] |
| 4 | 719 | 0.0003 | 0.0493 | [0.0000, 0.0740] |
| 5 | 9 | 0.0000 | 0.0027 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0547), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 137 | 679 | 0.0000 | 0.0398 |
| 1,000–5,000 km | 3,163 | 2,609 | 0.0203 | 0.0547 |
| $>5{,}000$ km | 10,100 | 5,687 | 0.0033 | 0.0473 |

### April 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0407), and lowest for **2 AS hops** (mean loss 0.0220). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 820 | 0.0000 | 0.0220 | [0.0000, 0.0050] |
| 3 | 649 | 0.0000 | 0.0288 | [0.0000, 0.0034] |
| 4 | 654 | 0.0000 | 0.0387 | [0.0000, 0.0146] |
| 5 | 18 | 0.0003 | 0.0407 | [0.0001, 0.0411] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0561), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 153 | 678 | 0.0001 | 0.0308 |
| 1,000–5,000 km | 5,071 | 2,607 | 0.0142 | 0.0561 |
| $>5{,}000$ km | 12,657 | 5,669 | 0.0050 | 0.0508 |

### May 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0446), and lowest for **6 AS hops** (mean loss 0.0020). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 631 | 0.0000 | 0.0248 | [0.0000, 0.0169] |
| 3 | 764 | 0.0000 | 0.0234 | [0.0000, 0.0081] |
| 4 | 970 | 0.0000 | 0.0446 | [0.0000, 0.0511] |
| 6 | 3 | 0.0020 | 0.0020 | [0.0020, 0.0020] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0554), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 23 | 686 | 0.0000 | 0.0423 |
| 1,000–5,000 km | 6,885 | 2,607 | 0.0154 | 0.0554 |
| $>5{,}000$ km | 16,544 | 5,670 | 0.0068 | 0.0520 |

### June 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0327), and lowest for **2 AS hops** (mean loss 0.0260). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,040 | 0.0000 | 0.0260 | [0.0000, 0.0072] |
| 3 | 2,162 | 0.0000 | 0.0295 | [0.0000, 0.0089] |
| 4 | 1,712 | 0.0000 | 0.0327 | [0.0000, 0.0089] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0614), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 102 | 34 | 0.0003 | 0.0004 |
| 200–1,000 km | 42 | 717 | 0.0012 | 0.0614 |
| 1,000–5,000 km | 18,089 | 2,596 | 0.0057 | 0.0508 |
| $>5{,}000$ km | 49,060 | 6,208 | 0.0038 | 0.0500 |

### July 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0778), and lowest for **6 AS hops** (mean loss 0.0020). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,296 | 0.0001 | 0.0323 | [0.0000, 0.0114] |
| 3 | 3,774 | 0.0000 | 0.0334 | [0.0000, 0.0111] |
| 4 | 2,479 | 0.0000 | 0.0381 | [0.0000, 0.0249] |
| 5 | 36 | 0.0036 | 0.0778 | [0.0022, 0.0342] |
| 6 | 4 | 0.0020 | 0.0020 | [0.0020, 0.0020] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0484), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 54 | 15 | 0.0000 | 0.0002 |
| 200–1,000 km | 180 | 700 | 0.0000 | 0.0392 |
| 1,000–5,000 km | 27,931 | 2,596 | 0.0059 | 0.0484 |
| $>5{,}000$ km | 59,093 | 6,211 | 0.0028 | 0.0462 |

### August 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0930), and lowest for **2 AS hops** (mean loss 0.0285). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 53 | 0.0006 | 0.0285 | [0.0000, 0.0136] |
| 3 | 1,301 | 0.0000 | 0.0348 | [0.0000, 0.0130] |
| 4 | 919 | 0.0000 | 0.0347 | [0.0000, 0.0170] |
| 5 | 13 | 0.0628 | 0.0930 | [0.0058, 0.2099] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0497), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 43 | 33 | 0.0002 | 0.0007 |
| 200–1,000 km | 100 | 703 | 0.0008 | 0.0416 |
| 1,000–5,000 km | 11,582 | 2,613 | 0.0064 | 0.0497 |
| $>5{,}000$ km | 17,986 | 5,698 | 0.0025 | 0.0471 |

### September 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0818), and lowest for **2 AS hops** (mean loss 0.0289). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 646 | 0.0000 | 0.0289 | [0.0000, 0.0089] |
| 3 | 833 | 0.0000 | 0.0328 | [0.0000, 0.0115] |
| 4 | 562 | 0.0004 | 0.0442 | [0.0000, 0.0246] |
| 5 | 911 | 0.0473 | 0.0818 | [0.0012, 0.1315] |
| 6 | 1,047 | 0.0024 | 0.0498 | [0.0000, 0.0661] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0514), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 8 | 21 | 0.0001 | 0.0001 |
| 50–200 km | 1 | 59 | 0.0000 | 0.0000 |
| 200–1,000 km | 238 | 727 | 0.0000 | 0.0421 |
| 1,000–5,000 km | 7,414 | 2,641 | 0.0059 | 0.0509 |
| $>5{,}000$ km | 17,191 | 5,705 | 0.0038 | 0.0514 |

### October 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.2510), and lowest for **3 AS hops** (mean loss 0.0356). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 264 | 0.0022 | 0.0374 | [0.0000, 0.0310] |
| 3 | 1,368 | 0.0000 | 0.0356 | [0.0000, 0.0128] |
| 4 | 1,017 | 0.0013 | 0.0548 | [0.0000, 0.0584] |
| 5 | 1,492 | 0.0035 | 0.0521 | [0.0000, 0.0896] |
| 6 | 3 | 0.1376 | 0.2510 | [0.0780, 0.3673] |
| 7 | 1 | 0.0769 | 0.0769 | [0.0769, 0.0769] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0535), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 156 | 727 | 0.0000 | 0.0535 |
| 1,000–5,000 km | 11,869 | 2,641 | 0.0058 | 0.0535 |
| $>5{,}000$ km | 17,584 | 5,767 | 0.0028 | 0.0485 |

### November 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0475), and lowest for **2 AS hops** (mean loss 0.0414). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 82 | 0.0037 | 0.0414 | [0.0000, 0.0311] |
| 3 | 543 | 0.0002 | 0.0475 | [0.0000, 0.0283] |
| 4 | 488 | 0.0005 | 0.0446 | [0.0000, 0.0475] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0505), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 175 | 706 | 0.0003 | 0.0337 |
| 1,000–5,000 km | 3,755 | 2,641 | 0.0054 | 0.0505 |
| $>5{,}000$ km | 7,021 | 6,223 | 0.0014 | 0.0454 |

### December 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0379), and lowest for **2 AS hops** (mean loss 0.0231). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 54 | 0.0000 | 0.0231 | [0.0000, 0.0028] |
| 3 | 738 | 0.0002 | 0.0363 | [0.0000, 0.0176] |
| 4 | 703 | 0.0000 | 0.0358 | [0.0000, 0.0179] |
| 5 | 80 | 0.0001 | 0.0379 | [0.0000, 0.0653] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0521), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6 | 12 | 0.0000 | 0.0000 |
| 200–1,000 km | 297 | 705 | 0.0006 | 0.0369 |
| 1,000–5,000 km | 3,644 | 2,635 | 0.0057 | 0.0521 |
| $>5{,}000$ km | 7,854 | 13,851 | 0.0007 | 0.0440 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0507), and lowest for **4 AS hops** (mean loss 0.0266). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 32 | 0.0038 | 0.0383 | [0.0000, 0.0123] |
| 2 | 90 | 0.0007 | 0.0507 | [0.0000, 0.0546] |
| 3 | 1,276 | 0.0000 | 0.0285 | [0.0000, 0.0113] |
| 4 | 1,685 | 0.0000 | 0.0266 | [0.0000, 0.0112] |
| 5 | 487 | 0.0027 | 0.0409 | [0.0000, 0.0662] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0556), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 32 | 0 | 0.0038 | 0.0383 |
| 50–200 km | 73 | 87 | 0.0012 | 0.0556 |
| 200–1,000 km | 260 | 689 | 0.0002 | 0.0352 |
| 1,000–5,000 km | 2,454 | 2,640 | 0.0001 | 0.0392 |
| $>5{,}000$ km | 20,401 | 5,705 | 0.0006 | 0.0393 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0611), and lowest for **2 AS hops** (mean loss 0.0130). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 81 | 0.0000 | 0.0130 | [0.0000, 0.0036] |
| 3 | 1,092 | 0.0001 | 0.0294 | [0.0000, 0.0127] |
| 4 | 1,110 | 0.0000 | 0.0201 | [0.0000, 0.0060] |
| 5 | 458 | 0.0273 | 0.0611 | [0.0000, 0.0970] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0409), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 12 | 12 | 0.0003 | 0.0005 |
| 200–1,000 km | 116 | 710 | 0.0018 | 0.0391 |
| 1,000–5,000 km | 1,898 | 2,640 | 0.0001 | 0.0409 |
| $>5{,}000$ km | 14,101 | 5,705 | 0.0006 | 0.0363 |

### March 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0627), and lowest for **2 AS hops** (mean loss 0.0082). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 124 | 0.0000 | 0.0082 | [0.0000, 0.0004] |
| 3 | 1,954 | 0.0001 | 0.0324 | [0.0000, 0.0129] |
| 4 | 1,360 | 0.0000 | 0.0230 | [0.0000, 0.0075] |
| 5 | 1,098 | 0.0304 | 0.0627 | [0.0000, 0.1024] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0440), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 379 | 718 | 0.0010 | 0.0419 |
| 1,000–5,000 km | 3,582 | 2,619 | 0.0001 | 0.0440 |
| $>5{,}000$ km | 22,362 | 5,963 | 0.0006 | 0.0381 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0632), and lowest for **1 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 2 | 106 | 0.0000 | 0.0145 | [0.0000, 0.0027] |
| 3 | 1,863 | 0.0000 | 0.0254 | [0.0000, 0.0104] |
| 4 | 920 | 0.0000 | 0.0180 | [0.0000, 0.0029] |
| 5 | 949 | 0.0358 | 0.0632 | [0.0001, 0.1014] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0495), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1 | 47 | 0.0000 | 0.0000 |
| 50–200 km | 2 | 66 | 0.0495 | 0.0495 |
| 200–1,000 km | 380 | 707 | 0.0062 | 0.0471 |
| 1,000–5,000 km | 1,134 | 2,603 | 0.0006 | 0.0424 |
| $>5{,}000$ km | 18,926 | 7,746 | 0.0011 | 0.0397 |

### May 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0538), and lowest for **2 AS hops** (mean loss 0.0106). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 166 | 0.0000 | 0.0106 | [0.0000, 0.0028] |
| 3 | 2,541 | 0.0000 | 0.0281 | [0.0000, 0.0090] |
| 4 | 1,288 | 0.0000 | 0.0157 | [0.0000, 0.0021] |
| 5 | 1,179 | 0.0100 | 0.0538 | [0.0000, 0.0872] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0568), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 302 | 685 | 0.0064 | 0.0568 |
| 1,000–5,000 km | 1,620 | 2,595 | 0.0000 | 0.0430 |
| $>5{,}000$ km | 27,604 | 17,464 | 0.0005 | 0.0421 |

### June 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0566), and lowest for **2 AS hops** (mean loss 0.0116). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 110 | 0.0000 | 0.0116 | [0.0000, 0.0032] |
| 3 | 735 | 0.0000 | 0.0262 | [0.0000, 0.0081] |
| 4 | 238 | 0.0000 | 0.0291 | [0.0000, 0.0121] |
| 5 | 487 | 0.0198 | 0.0566 | [0.0000, 0.0989] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0483), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 209 | 708 | 0.0030 | 0.0483 |
| 1,000–5,000 km | 932 | 2,597 | 0.0000 | 0.0343 |
| $>5{,}000$ km | 9,162 | 17,243 | 0.0006 | 0.0424 |

### July 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0531), and lowest for **7 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 9,376 | 0.0000 | 0.0146 | [0.0000, 0.0027] |
| 3 | 6,252 | 0.0000 | 0.0167 | [0.0000, 0.0034] |
| 4 | 38,584 | 0.0037 | 0.0531 | [0.0000, 0.0949] |
| 5 | 659 | 0.0001 | 0.0436 | [0.0000, 0.0736] |
| 6 | 328 | 0.0015 | 0.0444 | [0.0000, 0.0704] |
| 7 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0591), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,216 | 543 | 0.0002 | 0.0314 |
| 1,000–5,000 km | 18,155 | 2,616 | 0.0031 | 0.0591 |
| $>5{,}000$ km | 44,431 | 16,746 | 0.0006 | 0.0391 |

### August 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0559), and lowest for **6 AS hops** (mean loss 0.0116). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 8,643 | 0.0000 | 0.0137 | [0.0000, 0.0025] |
| 3 | 4,956 | 0.0002 | 0.0208 | [0.0000, 0.0086] |
| 4 | 26,514 | 0.0082 | 0.0559 | [0.0000, 0.1010] |
| 5 | 825 | 0.0055 | 0.0490 | [0.0000, 0.0851] |
| 6 | 9 | 0.0000 | 0.0116 | [0.0000, 0.0182] |
| 7 | 32 | 0.0020 | 0.0192 | [0.0000, 0.0062] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0484), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,785 | 568 | 0.0001 | 0.0400 |
| 1,000–5,000 km | 13,164 | 2,700 | 0.0009 | 0.0484 |
| $>5{,}000$ km | 30,989 | 15,932 | 0.0014 | 0.0418 |

### September 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0651), and lowest for **7 AS hops** (mean loss 0.0098). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 12,962 | 0.0001 | 0.0135 | [0.0000, 0.0029] |
| 3 | 14,178 | 0.0016 | 0.0498 | [0.0000, 0.0863] |
| 4 | 9,778 | 0.0116 | 0.0651 | [0.0000, 0.1197] |
| 5 | 4,249 | 0.0181 | 0.0595 | [0.0000, 0.0977] |
| 6 | 22,610 | 0.0171 | 0.0651 | [0.0002, 0.1082] |
| 7 | 14 | 0.0000 | 0.0098 | [0.0000, 0.0018] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0534), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,640 | 702 | 0.0036 | 0.0528 |
| 1,000–5,000 km | 28,983 | 2,655 | 0.0008 | 0.0443 |
| $>5{,}000$ km | 57,162 | 10,112 | 0.0045 | 0.0534 |

### October 2026

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.0725), and lowest for **2 AS hops** (mean loss 0.0106). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 67 | 0.0004 | 0.0106 | [0.0000, 0.0106] |
| 3 | 1,197 | 0.0003 | 0.0351 | [0.0000, 0.0368] |
| 4 | 874 | 0.0107 | 0.0512 | [0.0000, 0.0812] |
| 5 | 748 | 0.0129 | 0.0518 | [0.0000, 0.0868] |
| 6 | 39 | 0.0209 | 0.0497 | [0.0001, 0.0660] |
| 7 | 40 | 0.0125 | 0.0512 | [0.0000, 0.0794] |
| 8+ | 16 | 0.0283 | 0.0725 | [0.0000, 0.0729] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0546), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 851 | 674 | 0.0040 | 0.0518 |
| 1,000–5,000 km | 2,182 | 2,702 | 0.0066 | 0.0546 |
| $>5{,}000$ km | 7,845 | 7,752 | 0.0010 | 0.0444 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0559), and lowest for **6 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 32 | 0.0000 | 0.0086 | [0.0000, 0.0010] |
| 3 | 518 | 0.0015 | 0.0371 | [0.0000, 0.0547] |
| 4 | 2,455 | 0.0030 | 0.0476 | [0.0000, 0.0670] |
| 5 | 1,326 | 0.0172 | 0.0559 | [0.0000, 0.0950] |
| 6 | 3 | 0.0000 | 0.0001 | [0.0000, 0.0001] |
| 7 | 5 | 0.0000 | 0.0340 | [0.0000, 0.0057] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0531), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,620 | 626 | 0.0082 | 0.0518 |
| 1,000–5,000 km | 1,734 | 2,701 | 0.0077 | 0.0531 |
| $>5{,}000$ km | 3,348 | 9,618 | 0.0026 | 0.0480 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 5.8% of schools (18 of 310) are underserved (RTT $\geq 89.6$ ms and loss $\geq 0.0593$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **310**
- Underserved (top quartile RTT + loss): **18** (5.8%)
- Thresholds: RTT $\geq 89.6$ ms, loss $\geq 0.0593$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 258 | 78.7 | 39.6 | 0.0168 | 11 |
| [AS18001](https://asrank.caida.org/asns/18001) | 32 | 118.9 | 6.3 | 0.0002 | 4 |
| [AS17470](https://asrank.caida.org/asns/17470) | 11 | 98.6 | 3.9 | 0.0000 | 3 |
| [AS45356](https://asrank.caida.org/asns/45356) | 6 | 99.0 | 16.0 | 0.0001 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 3 | 96.1 | 12.3 | 0.0003 | 0 |

### February 2025

Only 4.8% of schools (35 of 728) are underserved (RTT $\geq 94.7$ ms and loss $\geq 0.0532$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **728**
- Underserved (top quartile RTT + loss): **35** (4.8%)
- Thresholds: RTT $\geq 94.7$ ms, loss $\geq 0.0532$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 531 | 79.6 | 40.4 | 0.0145 | 14 |
| [AS18001](https://asrank.caida.org/asns/18001) | 99 | 102.3 | 8.2 | 0.0000 | 9 |
| [AS45356](https://asrank.caida.org/asns/45356) | 39 | 93.8 | 9.8 | 0.0000 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 31 | 133.6 | 6.5 | 0.0003 | 6 |
| [AS17470](https://asrank.caida.org/asns/17470) | 27 | 142.0 | 3.3 | 0.0004 | 6 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 0.6 | 40.4 | 0.0004 | 0 |

### March 2025

Only 5.5% of schools (37 of 667) are underserved (RTT $\geq 93.6$ ms and loss $\geq 0.0523$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **667**
- Underserved (top quartile RTT + loss): **37** (5.5%)
- Thresholds: RTT $\geq 93.6$ ms, loss $\geq 0.0523$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 467 | 78.0 | 40.5 | 0.0112 | 17 |
| [AS18001](https://asrank.caida.org/asns/18001) | 110 | 123.6 | 9.3 | 0.0002 | 14 |
| [AS45356](https://asrank.caida.org/asns/45356) | 43 | 90.6 | 11.1 | 0.0001 | 1 |
| [AS132447](https://asrank.caida.org/asns/132447) | 36 | 122.6 | 6.5 | 0.0000 | 2 |
| [AS17470](https://asrank.caida.org/asns/17470) | 11 | 140.6 | 5.0 | 0.0001 | 3 |

### April 2025

Only 6.5% of schools (60 of 921) are underserved (RTT $\geq 94.0$ ms and loss $\geq 0.0513$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **921**
- Underserved (top quartile RTT + loss): **60** (6.5%)
- Thresholds: RTT $\geq 94.0$ ms, loss $\geq 0.0513$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 658 | 78.1 | 33.1 | 0.0088 | 30 |
| [AS18001](https://asrank.caida.org/asns/18001) | 167 | 100.0 | 7.3 | 0.0002 | 20 |
| [AS45356](https://asrank.caida.org/asns/45356) | 41 | 94.1 | 5.9 | 0.0000 | 1 |
| [AS132447](https://asrank.caida.org/asns/132447) | 35 | 118.9 | 5.2 | 0.0000 | 3 |
| [AS17470](https://asrank.caida.org/asns/17470) | 20 | 118.6 | 7.2 | 0.0022 | 6 |

### May 2025

Only 5.2% of schools (56 of 1,082) are underserved (RTT $\geq 96.5$ ms and loss $\geq 0.0454$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,082**
- Underserved (top quartile RTT + loss): **56** (5.2%)
- Thresholds: RTT $\geq 96.5$ ms, loss $\geq 0.0454$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 809 | 78.0 | 36.7 | 0.0120 | 26 |
| [AS18001](https://asrank.caida.org/asns/18001) | 184 | 135.1 | 6.8 | 0.0000 | 22 |
| [AS45356](https://asrank.caida.org/asns/45356) | 35 | 87.3 | 5.6 | 0.0000 | 2 |
| [AS17470](https://asrank.caida.org/asns/17470) | 33 | 145.0 | 4.5 | 0.0012 | 1 |
| [AS132447](https://asrank.caida.org/asns/132447) | 21 | 126.4 | 6.6 | 0.0005 | 5 |

### June 2025

Only 6.3% of schools (149 of 2,361) are underserved (RTT $\geq 99.9$ ms and loss $\geq 0.0313$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2,361**
- Underserved (top quartile RTT + loss): **149** (6.3%)
- Thresholds: RTT $\geq 99.9$ ms, loss $\geq 0.0313$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 1,493 | 78.3 | 28.1 | 0.0058 | 63 |
| [AS18001](https://asrank.caida.org/asns/18001) | 464 | 102.7 | 8.5 | 0.0000 | 47 |
| [AS45356](https://asrank.caida.org/asns/45356) | 288 | 89.1 | 9.8 | 0.0002 | 14 |
| [AS132447](https://asrank.caida.org/asns/132447) | 61 | 153.8 | 4.0 | 0.0062 | 15 |
| [AS17470](https://asrank.caida.org/asns/17470) | 51 | 154.2 | 3.5 | 0.0046 | 9 |
| [AS14061](https://asrank.caida.org/asns/14061) | 3 | 0.6 | 24.8 | 0.0005 | 0 |
| [AS132124](https://asrank.caida.org/asns/132124) | 1 | 109.0 | 7.0 | 0.0904 | 1 |

### July 2025

Only 5.5% of schools (162 of 2,963) are underserved (RTT $\geq 121.2$ ms and loss $\geq 0.0246$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **2,963**
- Underserved (top quartile RTT + loss): **162** (5.5%)
- Thresholds: RTT $\geq 121.2$ ms, loss $\geq 0.0246$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 1,770 | 75.8 | 29.2 | 0.0068 | 40 |
| [AS18001](https://asrank.caida.org/asns/18001) | 528 | 115.5 | 7.7 | 0.0000 | 63 |
| [AS45356](https://asrank.caida.org/asns/45356) | 450 | 113.1 | 8.0 | 0.0003 | 40 |
| [AS132447](https://asrank.caida.org/asns/132447) | 122 | 148.2 | 4.1 | 0.0000 | 9 |
| [AS17470](https://asrank.caida.org/asns/17470) | 87 | 141.2 | 3.5 | 0.0002 | 10 |
| [AS14061](https://asrank.caida.org/asns/14061) | 3 | 0.9 | 13.9 | 0.0000 | 0 |
| [AS8560](https://asrank.caida.org/asns/8560) | 1 | 37.4 | 3.0 | 0.0000 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 35.5 | 36.9 | 0.0000 | 0 |
| [AS132124](https://asrank.caida.org/asns/132124) | 1 | 63.6 | 18.8 | 0.0069 | 0 |

### August 2025

Only 4.6% of schools (56 of 1,209) are underserved (RTT $\geq 97.7$ ms and loss $\geq 0.0209$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,209**
- Underserved (top quartile RTT + loss): **56** (4.6%)
- Thresholds: RTT $\geq 97.7$ ms, loss $\geq 0.0209$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 795 | 72.5 | 43.8 | 0.0061 | 14 |
| [AS45356](https://asrank.caida.org/asns/45356) | 247 | 115.6 | 8.5 | 0.0004 | 22 |
| [AS18001](https://asrank.caida.org/asns/18001) | 83 | 180.8 | 6.5 | 0.0000 | 12 |
| [AS132447](https://asrank.caida.org/asns/132447) | 51 | 151.0 | 3.0 | 0.0000 | 2 |
| [AS17470](https://asrank.caida.org/asns/17470) | 28 | 141.5 | 3.7 | 0.0003 | 6 |
| [AS14061](https://asrank.caida.org/asns/14061) | 3 | 0.6 | 6.4 | 0.0003 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 37.7 | 119.5 | 0.0000 | 0 |
| [AS132124](https://asrank.caida.org/asns/132124) | 1 | 59.1 | 21.9 | 0.0080 | 0 |

### September 2025

Only 3.8% of schools (36 of 950) are underserved (RTT $\geq 93.8$ ms and loss $\geq 0.0244$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **950**
- Underserved (top quartile RTT + loss): **36** (3.8%)
- Thresholds: RTT $\geq 93.8$ ms, loss $\geq 0.0244$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 670 | 80.1 | 49.6 | 0.0095 | 13 |
| [AS45356](https://asrank.caida.org/asns/45356) | 177 | 94.9 | 8.7 | 0.0001 | 5 |
| [AS18001](https://asrank.caida.org/asns/18001) | 53 | 106.2 | 6.5 | 0.0005 | 11 |
| [AS17470](https://asrank.caida.org/asns/17470) | 33 | 154.0 | 3.0 | 0.0002 | 5 |
| [AS132447](https://asrank.caida.org/asns/132447) | 15 | 152.0 | 3.9 | 0.0000 | 2 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 0.8 | 49.7 | 0.0001 | 0 |
| [AS13335](https://asrank.caida.org/asns/13335) | 1 | 81.4 | 33.9 | 0.0000 | 0 |

### October 2025

Only 4.5% of schools (49 of 1,083) are underserved (RTT $\geq 96.2$ ms and loss $\geq 0.0240$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,083**
- Underserved (top quartile RTT + loss): **49** (4.5%)
- Thresholds: RTT $\geq 96.2$ ms, loss $\geq 0.0240$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 730 | 73.5 | 48.8 | 0.0090 | 10 |
| [AS45356](https://asrank.caida.org/asns/45356) | 199 | 96.7 | 8.3 | 0.0002 | 9 |
| [AS18001](https://asrank.caida.org/asns/18001) | 82 | 185.5 | 6.7 | 0.0009 | 16 |
| [AS17470](https://asrank.caida.org/asns/17470) | 41 | 143.9 | 4.1 | 0.0004 | 11 |
| [AS132447](https://asrank.caida.org/asns/132447) | 29 | 124.4 | 3.7 | 0.0003 | 3 |
| [AS24186](https://asrank.caida.org/asns/24186) | 1 | 75.0 | 51.2 | 0.0426 | 0 |
| [AS55836](https://asrank.caida.org/asns/55836) | 1 | 70.8 | 64.2 | 0.0026 | 0 |

### November 2025

Only 3.9% of schools (27 of 692) are underserved (RTT $\geq 95.6$ ms and loss $\geq 0.0364$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **692**
- Underserved (top quartile RTT + loss): **27** (3.9%)
- Thresholds: RTT $\geq 95.6$ ms, loss $\geq 0.0364$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 497 | 75.4 | 47.4 | 0.0117 | 13 |
| [AS45356](https://asrank.caida.org/asns/45356) | 142 | 104.4 | 5.3 | 0.0002 | 5 |
| [AS18001](https://asrank.caida.org/asns/18001) | 29 | 186.9 | 3.8 | 0.0067 | 4 |
| [AS132447](https://asrank.caida.org/asns/132447) | 13 | 183.5 | 3.6 | 0.0000 | 2 |
| [AS17470](https://asrank.caida.org/asns/17470) | 11 | 176.3 | 1.8 | 0.0000 | 3 |

### December 2025

Only 4.1% of schools (31 of 759) are underserved (RTT $\geq 163.0$ ms and loss $\geq 0.0347$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **759**
- Underserved (top quartile RTT + loss): **31** (4.1%)
- Thresholds: RTT $\geq 163.0$ ms, loss $\geq 0.0347$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 460 | 154.0 | 44.5 | 0.0125 | 22 |
| [AS45356](https://asrank.caida.org/asns/45356) | 201 | 111.9 | 5.3 | 0.0003 | 4 |
| [AS18001](https://asrank.caida.org/asns/18001) | 43 | 163.1 | 4.0 | 0.0004 | 4 |
| [AS17470](https://asrank.caida.org/asns/17470) | 27 | 167.6 | 3.4 | 0.0000 | 1 |
| [AS132447](https://asrank.caida.org/asns/132447) | 27 | 172.9 | 5.0 | 0.0000 | 0 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 1.2 | 133.4 | 0.0000 | 0 |

### January 2026

Only 5.7% of schools (66 of 1,162) are underserved (RTT $\geq 176.8$ ms and loss $\geq 0.0105$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,162**
- Underserved (top quartile RTT + loss): **66** (5.7%)
- Thresholds: RTT $\geq 176.8$ ms, loss $\geq 0.0105$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 720 | 152.1 | 33.6 | 0.0028 | 45 |
| [AS45356](https://asrank.caida.org/asns/45356) | 245 | 99.6 | 7.2 | 0.0003 | 5 |
| [AS18001](https://asrank.caida.org/asns/18001) | 96 | 110.6 | 6.6 | 0.0011 | 9 |
| [AS132447](https://asrank.caida.org/asns/132447) | 56 | 176.6 | 3.3 | 0.0000 | 2 |
| [AS17470](https://asrank.caida.org/asns/17470) | 44 | 173.3 | 4.7 | 0.0001 | 5 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1 | 1.7 | 56.9 | 0.0050 | 0 |

### February 2026

Only 7.5% of schools (68 of 904) are underserved (RTT $\geq 331.9$ ms and loss $\geq 0.0098$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **904**
- Underserved (top quartile RTT + loss): **68** (7.5%)
- Thresholds: RTT $\geq 331.9$ ms, loss $\geq 0.0098$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 598 | 211.1 | 30.3 | 0.0015 | 67 |
| [AS45356](https://asrank.caida.org/asns/45356) | 176 | 96.1 | 5.9 | 0.0001 | 0 |
| [AS18001](https://asrank.caida.org/asns/18001) | 65 | 108.6 | 6.6 | 0.0001 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 43 | 355.4 | 4.4 | 0.0000 | 0 |
| [AS17470](https://asrank.caida.org/asns/17470) | 20 | 190.2 | 3.7 | 0.0000 | 1 |
| [AS14061](https://asrank.caida.org/asns/14061) | 2 | 1.2 | 3.3 | 0.0003 | 0 |

### March 2026

Only 7.4% of schools (86 of 1,166) are underserved (RTT $\geq 333.9$ ms and loss $\geq 0.0093$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,166**
- Underserved (top quartile RTT + loss): **86** (7.4%)
- Thresholds: RTT $\geq 333.9$ ms, loss $\geq 0.0093$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 774 | 225.3 | 30.1 | 0.0020 | 85 |
| [AS45356](https://asrank.caida.org/asns/45356) | 241 | 100.5 | 6.7 | 0.0002 | 0 |
| [AS18001](https://asrank.caida.org/asns/18001) | 69 | 117.9 | 5.8 | 0.0010 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 64 | 258.8 | 3.1 | 0.0000 | 1 |
| [AS17470](https://asrank.caida.org/asns/17470) | 18 | 357.7 | 3.4 | 0.0000 | 0 |

### April 2026

Only 6.9% of schools (67 of 973) are underserved (RTT $\geq 331.5$ ms and loss $\geq 0.0155$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **973**
- Underserved (top quartile RTT + loss): **67** (6.9%)
- Thresholds: RTT $\geq 331.5$ ms, loss $\geq 0.0155$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 667 | 265.2 | 28.3 | 0.0035 | 64 |
| [AS45356](https://asrank.caida.org/asns/45356) | 175 | 105.2 | 5.7 | 0.0004 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 59 | 254.7 | 2.9 | 0.0000 | 0 |
| [AS18001](https://asrank.caida.org/asns/18001) | 58 | 112.2 | 5.3 | 0.0004 | 1 |
| [AS17470](https://asrank.caida.org/asns/17470) | 14 | 348.1 | 3.5 | 0.0002 | 2 |

### May 2026

Only 6.1% of schools (74 of 1,221) are underserved (RTT $\geq 330.5$ ms and loss $\geq 0.0123$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,221**
- Underserved (top quartile RTT + loss): **74** (6.1%)
- Thresholds: RTT $\geq 330.5$ ms, loss $\geq 0.0123$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 776 | 286.4 | 26.6 | 0.0016 | 74 |
| [AS45356](https://asrank.caida.org/asns/45356) | 222 | 100.1 | 5.8 | 0.0005 | 0 |
| [AS18001](https://asrank.caida.org/asns/18001) | 103 | 101.8 | 6.7 | 0.0004 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 94 | 311.6 | 3.0 | 0.0000 | 0 |
| [AS17470](https://asrank.caida.org/asns/17470) | 26 | 246.3 | 3.1 | 0.0000 | 0 |

### June 2026

Only 5.6% of schools (30 of 534) are underserved (RTT $\geq 323.7$ ms and loss $\geq 0.0215$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **534**
- Underserved (top quartile RTT + loss): **30** (5.6%)
- Thresholds: RTT $\geq 323.7$ ms, loss $\geq 0.0215$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 519 | 202.1 | 32.2 | 0.0021 | 30 |
| [AS18001](https://asrank.caida.org/asns/18001) | 11 | 109.6 | 10.2 | 0.0000 | 0 |
| [AS17470](https://asrank.caida.org/asns/17470) | 2 | 254.0 | 8.1 | 0.0012 | 0 |
| [AS45356](https://asrank.caida.org/asns/45356) | 1 | 176.0 | 1.5 | 0.0029 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 1 | 364.4 | 6.7 | 0.0000 | 0 |

### July 2026

Only 8.7% of schools (143 of 1,641) are underserved (RTT $\geq 204.4$ ms and loss $\geq 0.0393$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,641**
- Underserved (top quartile RTT + loss): **143** (8.7%)
- Thresholds: RTT $\geq 204.4$ ms, loss $\geq 0.0393$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 1,327 | 189.0 | 32.3 | 0.0036 | 133 |
| [AS18001](https://asrank.caida.org/asns/18001) | 197 | 126.2 | 6.0 | 0.0000 | 9 |
| [AS45356](https://asrank.caida.org/asns/45356) | 83 | 100.8 | 5.9 | 0.0001 | 1 |
| [AS17470](https://asrank.caida.org/asns/17470) | 17 | 162.8 | 2.8 | 0.0003 | 0 |
| [AS132447](https://asrank.caida.org/asns/132447) | 17 | 123.4 | 1.4 | 0.0000 | 0 |

### August 2026

Only 7.6% of schools (84 of 1,112) are underserved (RTT $\geq 192.8$ ms and loss $\geq 0.0503$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,112**
- Underserved (top quartile RTT + loss): **84** (7.6%)
- Thresholds: RTT $\geq 192.8$ ms, loss $\geq 0.0503$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 917 | 179.5 | 38.3 | 0.0089 | 72 |
| [AS18001](https://asrank.caida.org/asns/18001) | 112 | 199.9 | 4.3 | 0.0006 | 10 |
| [AS45356](https://asrank.caida.org/asns/45356) | 38 | 109.2 | 2.6 | 0.0005 | 1 |
| [AS132447](https://asrank.caida.org/asns/132447) | 26 | 102.7 | 3.4 | 0.0016 | 0 |
| [AS17470](https://asrank.caida.org/asns/17470) | 14 | 160.0 | 0.6 | 0.0003 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 5 | 89.3 | 85.6 | 0.0247 | 0 |

### September 2026

Only 9.9% of schools (178 of 1,794) are underserved (RTT $\geq 188.8$ ms and loss $\geq 0.0350$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,794**
- Underserved (top quartile RTT + loss): **178** (9.9%)
- Thresholds: RTT $\geq 188.8$ ms, loss $\geq 0.0350$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 1,458 | 131.0 | 28.3 | 0.0072 | 155 |
| [AS18001](https://asrank.caida.org/asns/18001) | 205 | 198.3 | 7.0 | 0.0005 | 20 |
| [AS45356](https://asrank.caida.org/asns/45356) | 90 | 99.3 | 4.8 | 0.0004 | 3 |
| [AS132447](https://asrank.caida.org/asns/132447) | 18 | 142.1 | 1.7 | 0.0000 | 0 |
| [AS17470](https://asrank.caida.org/asns/17470) | 13 | 261.0 | 2.5 | 0.0002 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 10 | 82.9 | 67.8 | 0.0725 | 0 |

### October 2026

Only 6.9% of schools (31 of 449) are underserved (RTT $\geq 340.7$ ms and loss $\geq 0.0246$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **449**
- Underserved (top quartile RTT + loss): **31** (6.9%)
- Thresholds: RTT $\geq 340.7$ ms, loss $\geq 0.0246$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 441 | 208.3 | 35.4 | 0.0022 | 31 |
| [AS18001](https://asrank.caida.org/asns/18001) | 8 | 98.7 | 16.8 | 0.0265 | 0 |

### November 2026

Only 3.5% of schools (6 of 171) are underserved (RTT $\geq 305.3$ ms and loss $\geq 0.0449$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **171**
- Underserved (top quartile RTT + loss): **6** (3.5%)
- Thresholds: RTT $\geq 305.3$ ms, loss $\geq 0.0449$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9329](https://asrank.caida.org/asns/9329) | 171 | 201.8 | 34.4 | 0.0044 | 6 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **140.4 ms** between the best hour (01:00, 72.5 ms) and the worst (05:00, 212.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (897 tests); quietest: 00:00 (2)
- Median RTT: best at 01:00 (72.5 ms), worst at 05:00 (212.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,093 | 82.3 | 14.9 | 0.0154 |
| Tuesday | 830 | 81.2 | 35.0 | 0.0176 |
| Wednesday | 601 | 81.4 | 35.1 | 0.0078 |
| Thursday | 722 | 79.3 | 40.8 | 0.0114 |
| Friday | 1,284 | 81.9 | 38.6 | 0.0096 |
| Saturday | 727 | 80.5 | 23.8 | 0.0081 |
| Sunday | 118 | 81.6 | 34.5 | 0.0000 |

- Tests/day: mean=384, min=11, max=1,046
- IPs/day: mean=57

### February 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **56.4 ms** between the best hour (03:00, 77.1 ms) and the worst (04:00, 133.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (2,584 tests); quietest: 04:00 (2)
- Median RTT: best at 03:00 (77.1 ms), worst at 04:00 (133.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,906 | 81.8 | 28.4 | 0.0050 |
| Tuesday | 2,585 | 82.3 | 25.8 | 0.0083 |
| Wednesday | 2,309 | 81.1 | 32.2 | 0.0116 |
| Thursday | 2,683 | 80.7 | 29.1 | 0.0127 |
| Friday | 2,347 | 81.7 | 24.6 | 0.0100 |
| Saturday | 503 | 93.0 | 8.8 | 0.0025 |
| Sunday | 465 | 89.6 | 10.4 | 0.0004 |

- Tests/day: mean=423, min=10, max=1,077
- IPs/day: mean=66

### March 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **67.7 ms** between the best hour (09:00, 79.1 ms) and the worst (01:00, 146.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,130 tests); quietest: 02:00 (35)
- Median RTT: best at 09:00 (79.1 ms), worst at 01:00 (146.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,352 | 80.2 | 24.5 | 0.0061 |
| Tuesday | 2,955 | 81.1 | 21.3 | 0.0038 |
| Wednesday | 2,062 | 81.9 | 18.6 | 0.0088 |
| Thursday | 1,047 | 81.7 | 22.0 | 0.0094 |
| Friday | 3,258 | 82.4 | 20.6 | 0.0052 |
| Saturday | 933 | 83.3 | 15.1 | 0.0006 |
| Sunday | 817 | 92.6 | 13.1 | 0.0000 |

- Tests/day: mean=344, min=3, max=1,385
- IPs/day: mean=47

### April 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **66.6 ms** between the best hour (03:00, 71.3 ms) and the worst (01:00, 137.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,398 tests); quietest: 03:00 (4)
- Median RTT: best at 03:00 (71.3 ms), worst at 01:00 (137.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,050 | 79.7 | 27.4 | 0.0069 |
| Tuesday | 3,311 | 78.9 | 29.4 | 0.0089 |
| Wednesday | 4,670 | 80.5 | 25.0 | 0.0084 |
| Thursday | 3,282 | 80.2 | 26.2 | 0.0062 |
| Friday | 2,829 | 79.8 | 18.5 | 0.0035 |
| Saturday | 537 | 87.1 | 9.5 | 0.0022 |
| Sunday | 388 | 86.7 | 10.3 | 0.0005 |

- Tests/day: mean=475, min=1, max=1,698
- IPs/day: mean=70

### May 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **64.9 ms** between the best hour (02:00, 77.2 ms) and the worst (01:00, 142.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,294 tests); quietest: 03:00 (19)
- Median RTT: best at 02:00 (77.2 ms), worst at 01:00 (142.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,896 | 79.1 | 32.8 | 0.0086 |
| Tuesday | 3,817 | 80.8 | 27.3 | 0.0074 |
| Wednesday | 5,637 | 79.7 | 33.1 | 0.0110 |
| Thursday | 4,199 | 80.5 | 35.7 | 0.0065 |
| Friday | 4,929 | 81.3 | 22.0 | 0.0060 |
| Saturday | 657 | 91.4 | 10.1 | 0.0073 |
| Sunday | 557 | 86.1 | 9.1 | 0.0078 |

- Tests/day: mean=623, min=9, max=1,977
- IPs/day: mean=88

### June 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **93.7 ms** between the best hour (07:00, 78.3 ms) and the worst (03:00, 172.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (12,493 tests); quietest: 04:00 (50)
- Median RTT: best at 07:00 (78.3 ms), worst at 03:00 (172.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 14,408 | 79.5 | 30.9 | 0.0047 |
| Tuesday | 10,520 | 79.5 | 32.3 | 0.0050 |
| Wednesday | 14,010 | 80.5 | 29.9 | 0.0041 |
| Thursday | 13,886 | 79.3 | 32.3 | 0.0043 |
| Friday | 12,136 | 79.6 | 26.5 | 0.0031 |
| Saturday | 1,009 | 87.1 | 12.1 | 0.0079 |
| Sunday | 1,339 | 91.4 | 7.7 | 0.0007 |

- Tests/day: mean=1,771, min=6, max=6,634
- IPs/day: mean=207

### July 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **76.0 ms** between the best hour (07:00, 75.9 ms) and the worst (21:00, 151.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (15,333 tests); quietest: 04:00 (97)
- Median RTT: best at 07:00 (75.9 ms), worst at 21:00 (151.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 22,454 | 77.0 | 27.5 | 0.0048 |
| Tuesday | 22,486 | 77.4 | 27.3 | 0.0032 |
| Wednesday | 15,118 | 78.7 | 26.7 | 0.0038 |
| Thursday | 12,079 | 78.6 | 24.2 | 0.0042 |
| Friday | 11,276 | 77.6 | 27.5 | 0.0030 |
| Saturday | 1,826 | 90.2 | 5.9 | 0.0010 |
| Sunday | 2,026 | 94.2 | 6.7 | 0.0005 |

- Tests/day: mean=2,238, min=12, max=6,599
- IPs/day: mean=330

### August 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **81.2 ms** between the best hour (07:00, 73.4 ms) and the worst (20:00, 154.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (4,984 tests); quietest: 03:00 (13)
- Median RTT: best at 07:00 (73.4 ms), worst at 20:00 (154.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,768 | 75.8 | 30.3 | 0.0052 |
| Tuesday | 5,936 | 75.7 | 27.7 | 0.0035 |
| Wednesday | 5,630 | 75.0 | 30.1 | 0.0035 |
| Thursday | 5,231 | 76.1 | 29.3 | 0.0050 |
| Friday | 5,261 | 76.2 | 28.6 | 0.0028 |
| Saturday | 924 | 91.4 | 8.8 | 0.0009 |
| Sunday | 964 | 90.7 | 9.5 | 0.0002 |

- Tests/day: mean=762, min=10, max=2,037
- IPs/day: mean=272

### September 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **71.0 ms** between the best hour (07:00, 80.9 ms) and the worst (21:00, 151.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,680 tests); quietest: 02:00 (16)
- Median RTT: best at 07:00 (80.9 ms), worst at 21:00 (151.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,669 | 83.6 | 31.6 | 0.0048 |
| Tuesday | 6,629 | 84.5 | 32.0 | 0.0042 |
| Wednesday | 4,265 | 86.8 | 33.2 | 0.0036 |
| Thursday | 4,503 | 85.4 | 34.4 | 0.0041 |
| Friday | 3,061 | 84.9 | 31.0 | 0.0049 |
| Saturday | 327 | 95.2 | 8.0 | 0.0085 |
| Sunday | 548 | 97.9 | 7.7 | 0.0008 |

- Tests/day: mean=807, min=2, max=1,629
- IPs/day: mean=362

### October 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **74.3 ms** between the best hour (07:00, 76.2 ms) and the worst (02:00, 150.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,571 tests); quietest: 03:00 (29)
- Median RTT: best at 07:00 (76.2 ms), worst at 02:00 (150.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,271 | 77.8 | 30.2 | 0.0039 |
| Tuesday | 5,594 | 77.3 | 33.0 | 0.0028 |
| Wednesday | 6,750 | 77.3 | 29.6 | 0.0059 |
| Thursday | 6,503 | 77.0 | 37.0 | 0.0038 |
| Friday | 6,349 | 77.9 | 31.6 | 0.0031 |
| Saturday | 613 | 95.2 | 7.3 | 0.0005 |
| Sunday | 614 | 96.6 | 7.9 | 0.0007 |

- Tests/day: mean=928, min=4, max=1,636
- IPs/day: mean=386

### November 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **86.6 ms** between the best hour (07:00, 79.5 ms) and the worst (02:00, 166.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,027 tests); quietest: 02:00 (17)
- Median RTT: best at 07:00 (79.5 ms), worst at 02:00 (166.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,376 | 84.1 | 26.1 | 0.0033 |
| Tuesday | 2,486 | 81.1 | 22.7 | 0.0016 |
| Wednesday | 1,138 | 106.7 | 12.0 | 0.0023 |
| Thursday | 1,964 | 80.6 | 27.5 | 0.0021 |
| Friday | 1,917 | 80.1 | 26.6 | 0.0022 |
| Saturday | 470 | 96.6 | 7.9 | 0.0032 |
| Sunday | 602 | 153.3 | 6.2 | 0.0004 |

- Tests/day: mean=353, min=5, max=1,473
- IPs/day: mean=166

### December 2025

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **75.2 ms** between the best hour (03:00, 89.1 ms) and the worst (20:00, 164.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,925 tests); quietest: 02:00 (18)
- Median RTT: best at 03:00 (89.1 ms), worst at 20:00 (164.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,925 | 152.5 | 16.3 | 0.0017 |
| Tuesday | 2,403 | 154.9 | 13.9 | 0.0017 |
| Wednesday | 2,067 | 159.6 | 12.7 | 0.0014 |
| Thursday | 1,346 | 158.2 | 17.5 | 0.0020 |
| Friday | 1,676 | 152.7 | 19.0 | 0.0033 |
| Saturday | 605 | 155.7 | 7.4 | 0.0001 |
| Sunday | 783 | 152.5 | 5.4 | 0.0006 |

- Tests/day: mean=303, min=9, max=1,024
- IPs/day: mean=162

### January 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **78.5 ms** between the best hour (04:00, 90.4 ms) and the worst (00:00, 169.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,864 tests); quietest: 03:00 (23)
- Median RTT: best at 04:00 (90.4 ms), worst at 00:00 (169.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,617 | 151.9 | 18.5 | 0.0006 |
| Tuesday | 3,676 | 149.7 | 17.9 | 0.0007 |
| Wednesday | 4,853 | 153.8 | 20.9 | 0.0005 |
| Thursday | 4,347 | 157.1 | 21.7 | 0.0006 |
| Friday | 4,650 | 156.3 | 21.1 | 0.0005 |
| Saturday | 1,001 | 158.3 | 7.4 | 0.0007 |
| Sunday | 1,256 | 148.7 | 7.2 | 0.0002 |

- Tests/day: mean=600, min=9, max=1,510
- IPs/day: mean=288

### February 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **125.1 ms** between the best hour (03:00, 87.4 ms) and the worst (06:00, 212.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,815 tests); quietest: 04:00 (21)
- Median RTT: best at 03:00 (87.4 ms), worst at 06:00 (212.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,379 | 188.7 | 19.2 | 0.0008 |
| Tuesday | 3,389 | 191.8 | 17.8 | 0.0008 |
| Wednesday | 2,263 | 188.3 | 13.5 | 0.0010 |
| Thursday | 3,056 | 194.3 | 19.5 | 0.0003 |
| Friday | 3,006 | 199.4 | 17.6 | 0.0004 |
| Saturday | 557 | 187.5 | 7.7 | 0.0002 |
| Sunday | 830 | 166.1 | 5.2 | 0.0005 |

- Tests/day: mean=458, min=2, max=1,369
- IPs/day: mean=226

### March 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **76.4 ms** between the best hour (03:00, 126.0 ms) and the worst (07:00, 202.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,479 tests); quietest: 03:00 (21)
- Median RTT: best at 03:00 (126.0 ms), worst at 07:00 (202.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,910 | 194.0 | 16.8 | 0.0004 |
| Tuesday | 6,692 | 195.8 | 18.8 | 0.0007 |
| Wednesday | 2,945 | 196.0 | 16.8 | 0.0016 |
| Thursday | 4,859 | 199.1 | 21.7 | 0.0007 |
| Friday | 4,616 | 201.6 | 23.5 | 0.0002 |
| Saturday | 608 | 179.1 | 7.8 | 0.0001 |
| Sunday | 1,209 | 174.1 | 6.8 | 0.0007 |

- Tests/day: mean=688, min=4, max=1,470
- IPs/day: mean=330

### April 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **90.7 ms** between the best hour (04:00, 110.5 ms) and the worst (06:00, 201.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,662 tests); quietest: 03:00 (22)
- Median RTT: best at 04:00 (110.5 ms), worst at 06:00 (201.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,200 | 191.1 | 16.5 | 0.0022 |
| Tuesday | 4,213 | 196.5 | 19.9 | 0.0013 |
| Wednesday | 4,448 | 195.1 | 19.4 | 0.0010 |
| Thursday | 4,436 | 191.0 | 19.0 | 0.0011 |
| Friday | 2,483 | 203.7 | 18.4 | 0.0007 |
| Saturday | 430 | 181.5 | 5.6 | 0.0006 |
| Sunday | 648 | 179.1 | 6.6 | 0.0003 |

- Tests/day: mean=673, min=9, max=1,436
- IPs/day: mean=332

### May 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **56.0 ms** between the best hour (22:00, 143.6 ms) and the worst (12:00, 199.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,459 tests); quietest: 03:00 (26)
- Median RTT: best at 22:00 (143.6 ms), worst at 12:00 (199.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6,538 | 198.9 | 17.1 | 0.0008 |
| Tuesday | 6,202 | 196.7 | 19.8 | 0.0006 |
| Wednesday | 5,614 | 195.4 | 17.7 | 0.0004 |
| Thursday | 4,588 | 196.1 | 18.4 | 0.0004 |
| Friday | 5,302 | 193.4 | 17.7 | 0.0003 |
| Saturday | 823 | 177.3 | 7.3 | 0.0003 |
| Sunday | 992 | 180.6 | 5.5 | 0.0003 |

- Tests/day: mean=771, min=2, max=1,975
- IPs/day: mean=359

### June 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **235.3 ms** between the best hour (01:00, 91.9 ms) and the worst (03:00, 327.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,319 tests); quietest: 02:00 (1)
- Median RTT: best at 01:00 (91.9 ms), worst at 03:00 (327.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,365 | 199.3 | 25.1 | 0.0006 |
| Tuesday | 2,559 | 195.8 | 24.9 | 0.0007 |
| Wednesday | 2,291 | 195.9 | 26.5 | 0.0004 |
| Thursday | 2,041 | 195.3 | 27.7 | 0.0004 |
| Friday | 1,113 | 208.9 | 26.6 | 0.0001 |
| Saturday | 49 | 194.8 | 10.6 | 0.0000 |
| Sunday | 35 | 173.6 | 22.1 | 0.0002 |

- Tests/day: mean=307, min=1, max=1,297
- IPs/day: mean=176

### July 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **114.9 ms** between the best hour (02:00, 83.7 ms) and the worst (01:00, 198.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **07:00** (11,797 tests); quietest: 01:00 (5)
- Median RTT: best at 02:00 (83.7 ms), worst at 01:00 (198.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 11,379 | 181.0 | 25.0 | 0.0008 |
| Tuesday | 13,005 | 173.3 | 26.3 | 0.0009 |
| Wednesday | 10,578 | 177.1 | 26.0 | 0.0008 |
| Thursday | 14,232 | 174.7 | 23.8 | 0.0008 |
| Friday | 16,066 | 174.7 | 23.1 | 0.0011 |
| Saturday | 496 | 179.1 | 16.2 | 0.0003 |
| Sunday | 350 | 169.8 | 11.6 | 0.0000 |

- Tests/day: mean=1,695, min=1, max=4,835
- IPs/day: mean=669

### August 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **91.9 ms** between the best hour (01:00, 80.8 ms) and the worst (07:00, 172.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (9,123 tests); quietest: 02:00 (8)
- Median RTT: best at 01:00 (80.8 ms), worst at 07:00 (172.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10,080 | 172.6 | 25.5 | 0.0010 |
| Tuesday | 8,520 | 170.4 | 23.5 | 0.0013 |
| Wednesday | 8,149 | 171.9 | 23.7 | 0.0010 |
| Thursday | 8,424 | 170.2 | 24.4 | 0.0012 |
| Friday | 8,891 | 171.5 | 24.1 | 0.0013 |
| Saturday | 1,114 | 149.1 | 10.9 | 0.0017 |
| Sunday | 1,260 | 110.4 | 11.2 | 0.0007 |

- Tests/day: mean=1,191, min=3, max=5,443
- IPs/day: mean=551

### September 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **54.1 ms** between the best hour (02:00, 72.6 ms) and the worst (15:00, 126.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (17,748 tests); quietest: 02:00 (5)
- Median RTT: best at 02:00 (72.6 ms), worst at 15:00 (126.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 19,702 | 124.4 | 25.4 | 0.0023 |
| Tuesday | 21,189 | 125.2 | 25.6 | 0.0021 |
| Wednesday | 19,249 | 128.6 | 24.8 | 0.0019 |
| Thursday | 15,093 | 125.4 | 22.9 | 0.0032 |
| Friday | 14,151 | 125.1 | 22.2 | 0.0030 |
| Saturday | 909 | 121.8 | 13.1 | 0.0019 |
| Sunday | 832 | 122.8 | 15.3 | 0.0018 |

- Tests/day: mean=2,940, min=3, max=6,012
- IPs/day: mean=1,230

### October 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **110.9 ms** between the best hour (20:00, 158.4 ms) and the worst (04:00, 269.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,157 tests); quietest: 03:00 (3)
- Median RTT: best at 20:00 (158.4 ms), worst at 04:00 (269.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,462 | 222.9 | 28.0 | 0.0033 |
| Tuesday | 1,160 | 223.7 | 26.7 | 0.0018 |
| Wednesday | 2,174 | 204.1 | 17.1 | 0.0018 |
| Thursday | 4,274 | 218.8 | 27.4 | 0.0012 |
| Friday | 1,654 | 218.5 | 29.8 | 0.0025 |
| Saturday | 99 | 233.0 | 30.6 | 0.0500 |
| Sunday | 57 | 230.4 | 22.5 | 0.0007 |

- Tests/day: mean=286, min=1, max=2,854
- IPs/day: mean=176

### November 2026

_Day-of-week and hour-of-day are in local time (Asia/Colombo)._

There is a pronounced diurnal RTT swing of **169.5 ms** between the best hour (03:00, 110.1 ms) and the worst (22:00, 279.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,371 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (110.1 ms), worst at 22:00 (279.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,508 | 216.8 | 27.1 | 0.0040 |
| Tuesday | 1,046 | 209.9 | 30.6 | 0.0047 |
| Wednesday | 1,329 | 214.2 | 27.3 | 0.0049 |
| Thursday | 1,245 | 209.3 | 28.7 | 0.0043 |
| Friday | 1,255 | 207.7 | 31.1 | 0.0041 |
| Saturday | 219 | 209.3 | 24.8 | 0.0063 |
| Sunday | 102 | 214.8 | 16.4 | 0.0250 |

- Tests/day: mean=223, min=13, max=395
- IPs/day: mean=176

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 11.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 11.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 12.5% | 1,842 |
| maa02 | 11.7% | 1,765 |
| maa03 | 10.4% | 1,768 |

The median detour ratio $\rho = 8.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.13, median=8.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 6.78 | 3.89 | 1,842 |
| maa02 | 9.06 | 8.45 | 1,765 |
| maa03 | 8.61 | 8.63 | 1,768 |

Path stability is high: 95.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 696
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 95.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 613 / 5,375 measurements have a reverse traceroute (11.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 4.0

### February 2025

Reachability is low at 10.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 10.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 10.6% | 4,877 |
| maa02 | 11.0% | 4,955 |
| maa03 | 10.0% | 4,933 |
| sin01 | 0.0% | 33 |

The median detour ratio $\rho = 8.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.27, median=8.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 6.55 | 3.91 | 4,877 |
| maa02 | 9.70 | 8.48 | 4,955 |
| maa03 | 8.57 | 8.63 | 4,933 |
| sin01 | 1.05 | 1.05 | 33 |

Path stability is high: 94.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,777
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,228 / 14,798 measurements have a reverse traceroute (8.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.9

### March 2025

Reachability is low at 13.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 13.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 15.3% | 4,469 |
| maa02 | 12.5% | 4,554 |
| maa03 | 12.9% | 4,401 |

The median detour ratio $\rho = 8.48$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.52, median=8.48
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 7.49 | 3.94 | 4,469 |
| maa02 | 9.35 | 8.48 | 4,554 |
| maa03 | 8.71 | 8.51 | 4,401 |

Path stability is high: 97.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,556
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 97.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 893 / 13,424 measurements have a reverse traceroute (6.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.8

### April 2025

Reachability is low at 11.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 11.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 10.7% | 6,026 |
| maa02 | 14.2% | 6,195 |
| maa03 | 10.6% | 5,846 |

The median detour ratio $\rho = 8.44$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.24, median=8.44
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 7.13 | 3.89 | 6,026 |
| maa02 | 9.06 | 8.47 | 6,195 |
| maa03 | 8.51 | 8.47 | 5,846 |

Path stability is high: 98.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,143
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,191 / 18,067 measurements have a reverse traceroute (6.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.8

### May 2025

Reachability is low at 10.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 10.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 10.3% | 8,040 |
| maa02 | 10.0% | 7,972 |
| maa03 | 9.6% | 7,680 |

The median detour ratio $\rho = 8.44$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.28, median=8.44
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 6.94 | 3.90 | 8,040 |
| maa02 | 9.30 | 8.47 | 7,972 |
| maa03 | 8.64 | 8.49 | 7,680 |

Path stability is high: 99.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,624
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,083 / 23,692 measurements have a reverse traceroute (4.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.5

### June 2025

Reachability is low at 8.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra03 | 0.0% | 11 |
| maa01 | 9.0% | 22,054 |
| maa02 | 9.2% | 22,440 |
| maa03 | 8.1% | 22,693 |
| sin01 | 0.0% | 70 |
| sin03 | 0.0% | 17 |
| sin54825 | 100.0% | 23 |

The median detour ratio $\rho = 8.53$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.73, median=8.53
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra03 | 1.00 | 1.00 | 11 |
| maa01 | 7.10 | 3.87 | 22,054 |
| maa02 | 9.16 | 8.44 | 22,440 |
| maa03 | 9.32 | 9.23 | 22,693 |
| sin01 | 1.05 | 1.05 | 70 |
| sin03 | 394.97 | 1.05 | 17 |
| sin54825 | 311.43 | 1.05 | 23 |

Path stability is high: 98.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 5,453
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3,951 / 67,308 measurements have a reverse traceroute (5.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.3

### July 2025

Reachability is low at 8.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 8.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra03 | 0.0% | 12 |
| fra04 | 42.9% | 7 |
| fra54825 | 100.0% | 15 |
| ixe136308 | 100.0% | 5 |
| maa01 | 8.7% | 35,660 |
| maa02 | 8.0% | 15,912 |
| maa03 | 8.9% | 35,619 |
| sin01 | 0.0% | 20 |
| sin03 | 0.0% | 5 |
| sin54825 | 100.0% | 10 |

The median detour ratio $\rho = 8.48$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.42, median=8.48
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra03 | 1.00 | 1.00 | 12 |
| fra04 | 1.47 | 1.43 | 7 |
| fra54825 | 93.08 | 1.00 | 15 |
| ixe136308 | 7.20 | 7.20 | 5 |
| maa01 | 7.23 | 3.86 | 35,660 |
| maa02 | 9.30 | 8.47 | 15,912 |
| maa03 | 9.20 | 9.24 | 35,619 |
| sin01 | 1.05 | 1.05 | 20 |
| sin03 | 1.05 | 1.05 | 5 |
| sin54825 | 1.05 | 1.05 | 10 |

Path stability is high: 86.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6,724
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 86.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6,579 / 87,265 measurements have a reverse traceroute (7.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.2

### August 2025

Reachability is low at 7.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 7.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra03 | 0.0% | 1 |
| fra04 | 0.0% | 5 |
| fra54825 | 100.0% | 2 |
| ixe136308 | 0.0% | 1 |
| maa01 | 7.5% | 14,377 |
| maa02 | 9.9% | 373 |
| maa03 | 7.8% | 14,917 |
| sin01 | 0.0% | 23 |
| sin03 | 0.0% | 1 |
| sin54825 | 100.0% | 14 |

The median detour ratio $\rho = 8.00$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.39, median=8.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra03 | 1.01 | 1.01 | 1 |
| fra04 | 2.98 | 2.98 | 5 |
| fra54825 | 1.01 | 1.01 | 2 |
| ixe136308 | 1.18 | 1.18 | 1 |
| maa01 | 6.36 | 3.84 | 14,377 |
| maa02 | 9.98 | 8.39 | 373 |
| maa03 | 8.33 | 8.37 | 14,917 |
| sin01 | 1.05 | 1.05 | 23 |
| sin03 | 1.05 | 1.05 | 1 |
| sin54825 | 1.05 | 1.05 | 14 |

Path stability is moderate: 64.1% of flows use a single AS path, with an average of 1.40 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,359
- Mean distinct AS paths per flow: 1.40
- Flows with a single stable path: 64.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,683 / 29,714 measurements have a reverse traceroute (9.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.5

### September 2025

Reachability is low at 16.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra03 | 0.0% | 1 |
| fra04 | 0.0% | 3 |
| fra08 | 0.0% | 1 |
| fra54825 | 100.0% | 1 |
| ixm149251 | 88.7% | 897 |
| maa01 | 8.4% | 7,352 |
| maa02 | 8.4% | 6,444 |
| maa03 | 8.1% | 8,452 |
| maa45117 | 81.0% | 315 |
| sxv134863 | 100.0% | 71 |
| trv132976 | 74.1% | 1,462 |
| yyz03 | 0.0% | 2 |
| yyz06 | 0.0% | 1 |

The median detour ratio $\rho = 7.99$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.87, median=7.99
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra03 | 1.01 | 1.01 | 1 |
| fra04 | 2.32 | 2.98 | 3 |
| fra08 | 1.01 | 1.01 | 1 |
| fra54825 | 1.01 | 1.01 | 1 |
| ixm149251 | 18.48 | 18.62 | 897 |
| maa01 | 6.01 | 3.69 | 7,352 |
| maa02 | 9.33 | 8.37 | 6,444 |
| maa03 | 8.20 | 7.99 | 8,452 |
| maa45117 | 8.51 | 4.39 | 315 |
| sxv134863 | 18.05 | 12.90 | 71 |
| trv132976 | 18.84 | 9.39 | 1,462 |
| yyz03 | 1.40 | 1.40 | 2 |
| yyz06 | 2.79 | 2.79 | 1 |

Path stability is high: 96.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,250
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,417 / 25,002 measurements have a reverse traceroute (5.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.7

### October 2025

Reachability is low at 14.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 14.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 8.7% | 12,636 |
| maa02 | 9.0% | 1,497 |
| maa03 | 8.3% | 13,298 |
| maa45117 | 80.7% | 1,903 |
| sxv134863 | 86.1% | 360 |

The median detour ratio $\rho = 7.99$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.38, median=7.99
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 6.34 | 3.69 | 12,636 |
| maa02 | 8.54 | 7.99 | 1,497 |
| maa03 | 8.24 | 8.22 | 13,298 |
| maa45117 | 6.97 | 4.39 | 1,903 |
| sxv134863 | 9.72 | 9.63 | 360 |

Path stability is high: 96.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,435
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,277 / 29,694 measurements have a reverse traceroute (7.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.8

### November 2025

Reachability is low at 10.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 10.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 10.6% | 5,157 |
| maa02 | 8.5% | 485 |
| maa03 | 8.7% | 5,228 |
| sxv134863 | 86.7% | 83 |

The median detour ratio $\rho = 8.69$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.38, median=8.69
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 7.56 | 3.70 | 5,157 |
| maa02 | 8.33 | 7.99 | 485 |
| maa03 | 13.35 | 9.03 | 5,228 |
| sxv134863 | 11.10 | 10.20 | 83 |

Path stability is moderate: 77.6% of flows use a single AS path, with an average of 1.23 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,302
- Mean distinct AS paths per flow: 1.23
- Flows with a single stable path: 77.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 752 / 10,953 measurements have a reverse traceroute (6.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.9

### December 2025

Reachability is low at 13.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 13.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra04 | 0.0% | 1 |
| fra08 | 0.0% | 1 |
| fra15830 | 100.0% | 4 |
| fra174 | 0.0% | 3 |
| fra396982 | 0.0% | 2 |
| maa01 | 16.8% | 5,468 |
| maa03 | 10.3% | 6,326 |

The median detour ratio $\rho = 8.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 13.98$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.98, median=8.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra04 | 1.01 | 1.01 | 1 |
| fra08 | 1.01 | 1.01 | 1 |
| fra15830 | 664.98 | 664.98 | 4 |
| fra174 | 1.01 | 1.01 | 3 |
| fra396982 | 1008.48 | 1008.48 | 2 |
| maa01 | 10.30 | 3.94 | 5,468 |
| maa03 | 16.44 | 10.76 | 6,326 |

Path stability is moderate: 66.1% of flows use a single AS path, with an average of 1.35 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,431
- Mean distinct AS paths per flow: 1.35
- Flows with a single stable path: 66.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 752 / 11,805 measurements have a reverse traceroute (6.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.8

### January 2026

Reachability is low at 15.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 15.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 56 |
| ams11 | 100.0% | 3 |
| ams15830 | 100.0% | 57 |
| ams396982 | 100.0% | 61 |
| maa01 | 19.2% | 11,903 |
| maa03 | 10.2% | 11,320 |

The median detour ratio $\rho = 8.38$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 14.60$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.60, median=8.38
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.61 | 1.68 | 56 |
| ams11 | 1.44 | 1.44 | 3 |
| ams15830 | 305.12 | 305.12 | 57 |
| ams396982 | 1.14 | 1.01 | 61 |
| maa01 | 11.53 | 8.35 | 11,903 |
| maa03 | 16.51 | 11.44 | 11,320 |

Path stability is moderate: 64.9% of flows use a single AS path, with an average of 1.36 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,328
- Mean distinct AS paths per flow: 1.36
- Flows with a single stable path: 64.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,256 / 23,400 measurements have a reverse traceroute (5.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.9, reverse: 3.7

### February 2026

Reachability is low at 16.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| fra03 | 0.0% | 2 |
| fra04 | 0.0% | 2 |
| fra08 | 0.0% | 2 |
| fra15830 | 100.0% | 5 |
| fra174 | 100.0% | 2 |
| fra396982 | 100.0% | 2 |
| maa01 | 21.6% | 8,457 |
| maa03 | 11.3% | 8,008 |

The median detour ratio $\rho = 8.40$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 14.21$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.21, median=8.40
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| fra03 | 1.01 | 1.01 | 2 |
| fra04 | 1.01 | 1.01 | 2 |
| fra08 | 1.01 | 1.01 | 2 |
| fra15830 | 532.19 | 1.01 | 5 |
| fra174 | 1.01 | 1.01 | 2 |
| fra396982 | 504.75 | 504.75 | 2 |
| maa01 | 12.51 | 8.35 | 8,457 |
| maa03 | 15.58 | 10.70 | 8,008 |

Path stability is moderate: 66.4% of flows use a single AS path, with an average of 1.34 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,779
- Mean distinct AS paths per flow: 1.34
- Flows with a single stable path: 66.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 16,480 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 16.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 22.0% | 13,845 |
| maa03 | 11.5% | 12,994 |

The median detour ratio $\rho = 8.74$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 16.23$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.23, median=8.74
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 13.63 | 8.54 | 13,845 |
| maa03 | 18.99 | 11.15 | 12,994 |

Path stability is moderate: 61.5% of flows use a single AS path, with an average of 1.40 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,378
- Mean distinct AS paths per flow: 1.40
- Flows with a single stable path: 61.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 307 / 26,839 measurements have a reverse traceroute (1.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.9, reverse: 3.9

### April 2026

Reachability is low at 18.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 18.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| lax04 | 100.0% | 1 |
| lax06 | 100.0% | 1 |
| lax396982 | 100.0% | 1 |
| maa01 | 24.6% | 11,023 |
| maa03 | 11.4% | 9,832 |

The median detour ratio $\rho = 16.50$ is substantially above 1.0, indicating that typical school traffic travels roughly 16.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=23.27, median=16.50
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| lax04 | 1.08 | 1.08 | 1 |
| lax06 | 1.08 | 1.08 | 1 |
| lax396982 | 1.08 | 1.08 | 1 |
| maa01 | 20.52 | 16.50 | 11,023 |
| maa03 | 26.36 | 20.96 | 9,832 |

Path stability is low: only 33.1% of flows consistently use the same AS path, averaging 1.74 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,979
- Mean distinct AS paths per flow: 1.74
- Flows with a single stable path: 33.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,375 / 20,858 measurements have a reverse traceroute (6.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.8, reverse: 3.7

### May 2026

Reachability is low at 17.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 17.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 22.2% | 15,366 |
| maa03 | 12.0% | 14,693 |

The median detour ratio $\rho = 25.12$ is substantially above 1.0, indicating that typical school traffic travels roughly 25.1$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=28.03, median=25.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 29.49 | 26.07 | 15,366 |
| maa03 | 26.50 | 20.96 | 14,693 |

Path stability is moderate: 50.7% of flows use a single AS path, with an average of 1.53 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,441
- Mean distinct AS paths per flow: 1.53
- Flows with a single stable path: 50.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,829 / 30,059 measurements have a reverse traceroute (6.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.9, reverse: 4.1

### June 2026

Reachability is low at 15.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 15.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| maa01 | 17.2% | 4,891 |
| maa02 | 24.4% | 1,102 |
| maa03 | 10.3% | 4,460 |

The median detour ratio $\rho = 44.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 44.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=34.89, median=44.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| maa01 | 36.77 | 46.66 | 4,891 |
| maa02 | 36.38 | 44.89 | 1,102 |
| maa03 | 32.46 | 20.96 | 4,460 |

Path stability is low: only 29.7% of flows consistently use the same AS path, averaging 1.76 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,091
- Mean distinct AS paths per flow: 1.76
- Flows with a single stable path: 29.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 710 / 10,453 measurements have a reverse traceroute (6.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.4, reverse: 4.3

### July 2026

Reachability stands at 84.6%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 84.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cok138754 | 91.3% | 58,685 |
| maa01 | 38.2% | 2,631 |
| maa02 | 35.1% | 2,766 |
| maa03 | 15.2% | 2,005 |
| mia04 | 100.0% | 9 |
| mia05 | 88.9% | 9 |
| ord03 | 100.0% | 1 |

The median detour ratio $\rho = 26.99$ is substantially above 1.0, indicating that typical school traffic travels roughly 27.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=25.81, median=26.99
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cok138754 | 25.08 | 16.38 | 58,685 |
| maa01 | 26.63 | 16.50 | 2,631 |
| maa02 | 36.83 | 44.23 | 2,766 |
| maa03 | 31.11 | 44.34 | 2,005 |
| mia04 | 1.98 | 1.96 | 9 |
| mia05 | 1.46 | 1.49 | 9 |
| ord03 | 1.08 | 1.08 | 1 |

Path stability is high: 92.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 4,825
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 369 / 66,106 measurements have a reverse traceroute (0.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.7, reverse: 3.8

### August 2026

Reachability stands at 88.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 88.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cok138754 | 90.4% | 42,748 |
| del04 | 0.0% | 1 |
| maa01 | 91.1% | 1,293 |
| maa02 | 89.9% | 988 |
| maa03 | 37.0% | 1,406 |
| sin15830 | 100.0% | 1 |
| sin396982 | 100.0% | 1 |

The median detour ratio $\rho = 15.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 15.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=18.56, median=15.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cok138754 | 18.65 | 15.49 | 42,748 |
| del04 | 1.00 | 1.00 | 1 |
| maa01 | 16.52 | 16.12 | 1,293 |
| maa02 | 29.40 | 23.85 | 988 |
| maa03 | 10.05 | 1.29 | 1,406 |
| sin15830 | 1.00 | 1.00 | 1 |
| sin396982 | 1.00 | 1.00 | 1 |

Path stability is high: 96.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,291
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 96.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 222 / 46,438 measurements have a reverse traceroute (0.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 4.4, reverse: 4.0

### September 2026

Reachability is low at 70.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 70.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bom02 | 0.0% | 1 |
| cok138754 | 91.1% | 59,956 |
| ixe136308 | 100.0% | 4 |
| lax04 | 0.0% | 1 |
| lax06 | 0.0% | 1 |
| maa01 | 39.6% | 17,712 |
| maa02 | 100.0% | 1 |
| maa03 | 19.3% | 13,449 |

The median detour ratio $\rho = 11.68$ is substantially above 1.0, indicating that typical school traffic travels roughly 11.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.97, median=11.68
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bom02 | 6.82 | 6.82 | 1 |
| cok138754 | 14.97 | 16.18 | 59,956 |
| ixe136308 | 11.96 | 11.09 | 4 |
| lax04 | 1.20 | 1.20 | 1 |
| lax06 | 1.30 | 1.30 | 1 |
| maa01 | 10.52 | 10.91 | 17,712 |
| maa02 | 21.71 | 21.71 | 1 |
| maa03 | 20.86 | 14.59 | 13,449 |

Path stability is moderate: 66.7% of flows use a single AS path, with an average of 1.46 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6,197
- Mean distinct AS paths per flow: 1.46
- Flows with a single stable path: 66.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3,825 / 91,125 measurements have a reverse traceroute (4.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.5, reverse: 3.9

### October 2026

Reachability is low at 27.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 27.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dfw03 | 100.0% | 1 |
| dub01 | 100.0% | 1 |
| ixe136308 | 0.0% | 1 |
| lga04 | 0.0% | 1 |
| maa01 | 36.7% | 6,105 |
| maa03 | 15.6% | 4,763 |
| mia02 | 0.0% | 3 |
| mia04 | 0.0% | 1 |
| mia05 | 0.0% | 2 |
| mnl01 | 0.0% | 2 |

The median detour ratio $\rho = 9.05$ is substantially above 1.0, indicating that typical school traffic travels roughly 9.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 13.82$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=13.82, median=9.05
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dfw03 | 1.07 | 1.07 | 1 |
| dub01 | 1.01 | 1.01 | 1 |
| ixe136308 | 1.25 | 1.25 | 1 |
| lga04 | 1.04 | 1.04 | 1 |
| maa01 | 10.32 | 8.56 | 6,105 |
| maa03 | 18.34 | 14.14 | 4,763 |
| mia02 | 1.09 | 1.10 | 3 |
| mia04 | 1.02 | 1.02 | 1 |
| mia05 | 1.19 | 1.19 | 2 |
| mnl01 | 1.18 | 1.18 | 2 |

Path stability is low: only 34.4% of flows consistently use the same AS path, averaging 1.85 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 881
- Mean distinct AS paths per flow: 1.85
- Flows with a single stable path: 34.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,058 / 10,880 measurements have a reverse traceroute (9.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.9

### November 2026

Reachability is low at 64.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dfw02 | 100.0% | 3 |
| dfw03 | 100.0% | 1 |
| dfw08 | 100.0% | 3 |
| dfw396982 | 100.0% | 1 |
| lga04 | 100.0% | 3 |
| lga05 | 100.0% | 7 |
| lga06 | 100.0% | 13 |
| lga08 | 100.0% | 7 |
| maa01 | 89.2% | 3,479 |
| maa03 | 37.6% | 3,184 |
| oma03 | 100.0% | 1 |
| par05 | 100.0% | 2 |

The median detour ratio $\rho = 7.84$ is substantially above 1.0, indicating that typical school traffic travels roughly 7.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=11.62, median=7.84
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dfw02 | 1.69 | 1.40 | 3 |
| dfw03 | 1.11 | 1.11 | 1 |
| dfw08 | 1.13 | 1.13 | 3 |
| dfw396982 | 1.08 | 1.08 | 1 |
| lga04 | 1.04 | 1.04 | 3 |
| lga05 | 1.04 | 1.04 | 7 |
| lga06 | 1.54 | 1.49 | 13 |
| lga08 | 1.06 | 1.06 | 7 |
| maa01 | 12.42 | 8.68 | 3,479 |
| maa03 | 10.88 | 2.72 | 3,184 |
| oma03 | 1.10 | 1.10 | 1 |
| par05 | 1.12 | 1.12 | 2 |

Path stability is moderate: 66.7% of flows use a single AS path, with an average of 1.35 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 372
- Mean distinct AS paths per flow: 1.35
- Flows with a single stable path: 66.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 760 / 6,704 measurements have a reverse traceroute (11.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 4.0, reverse: 4.0

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS45489**, adding a mean of **29.5 ms** per traceroute (34.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 29.5 | 33.9 | 34.0% | 4,610 |
| [AS4755](https://asrank.caida.org/asns/4755) | 4.2 | 0.9 | 4.4% | 1,842 |
| [AS55836](https://asrank.caida.org/asns/55836) | 42.3 | 35.4 | 50.1% | 1,768 |
| [AS9498](https://asrank.caida.org/asns/9498) | 44.8 | 33.4 | 49.9% | 1,765 |
| [AS64049](https://asrank.caida.org/asns/64049) | 3.0 | 0.2 | 3.8% | 1,765 |
| [AS6453](https://asrank.caida.org/asns/6453) | 47.5 | 41.7 | 59.6% | 1,726 |
| [AS18001](https://asrank.caida.org/asns/18001) | 8.7 | 1.2 | 8.9% | 616 |
| [AS174](https://asrank.caida.org/asns/174) | 92.7 | 103.5 | 44.6% | 159 |
| [AS2914](https://asrank.caida.org/asns/2914) | 78.6 | 45.5 | 55.0% | 84 |
| [AS8966](https://asrank.caida.org/asns/8966) | 22.3 | 24.9 | 8.5% | 45 |

By country, **IN** contributes the most to RTT with a mean of 16.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 16.0 | 7.0 | 14,241 |
| LK | 1.6 | 0.0 | 13,886 |
| SG | 20.6 | 12.1 | 7,380 |
| sg | 23.6 | 0.9 | 280 |
| HK | 49.6 | 31.7 | 264 |
| FR | 6.7 | 3.7 | 135 |
| AE | 11.4 | 5.5 | 89 |
| GB | 30.5 | 1.1 | 65 |

### February 2025

The single largest RTT contributor is **AS45489**, adding a mean of **30.4 ms** per traceroute (35.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 30.4 | 35.5 | 35.4% | 11,924 |
| [AS9498](https://asrank.caida.org/asns/9498) | 45.5 | 33.4 | 49.4% | 4,940 |
| [AS64049](https://asrank.caida.org/asns/64049) | 3.4 | 0.4 | 4.0% | 4,907 |
| [AS55836](https://asrank.caida.org/asns/55836) | 43.6 | 35.3 | 51.7% | 4,906 |
| [AS4755](https://asrank.caida.org/asns/4755) | 4.3 | 0.9 | 4.5% | 4,864 |
| [AS6453](https://asrank.caida.org/asns/6453) | 42.4 | 39.0 | 59.6% | 4,604 |
| [AS18001](https://asrank.caida.org/asns/18001) | 11.1 | 1.8 | 10.5% | 1,524 |
| [AS15412](https://asrank.caida.org/asns/15412) | 112.1 | 111.9 | 65.5% | 601 |
| [AS174](https://asrank.caida.org/asns/174) | 89.5 | 101.1 | 39.5% | 450 |
| [AS2914](https://asrank.caida.org/asns/2914) | 103.6 | 133.8 | 66.8% | 300 |

By country, **IN** contributes the most to RTT with a mean of 16.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 16.3 | 8.6 | 37,776 |
| LK | 1.8 | 0.0 | 36,364 |
| SG | 21.8 | 10.1 | 20,854 |
| AE | 20.6 | 10.0 | 922 |
| sg | 39.2 | 0.9 | 792 |
| FR | 7.4 | 0.5 | 769 |
| HK | 35.6 | 34.5 | 439 |
| GB | 5.3 | 5.7 | 266 |

### March 2025

The single largest RTT contributor is **AS45489**, adding a mean of **593.0 ms** per traceroute (651.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 593.0 | 36.7 | 651.7% | 10,177 |
| [AS9498](https://asrank.caida.org/asns/9498) | 50.7 | 34.2 | 53.7% | 4,539 |
| [AS4755](https://asrank.caida.org/asns/4755) | 4.4 | 0.9 | 3.9% | 4,452 |
| [AS6453](https://asrank.caida.org/asns/6453) | 45.6 | 41.6 | 55.7% | 4,398 |
| [AS64049](https://asrank.caida.org/asns/64049) | 7.1 | 0.2 | 7.9% | 4,378 |
| [AS55836](https://asrank.caida.org/asns/55836) | 52.9 | 35.2 | 63.8% | 4,376 |
| [AS18001](https://asrank.caida.org/asns/18001) | 12.0 | 5.7 | 11.5% | 1,725 |
| [AS15412](https://asrank.caida.org/asns/15412) | 19307.3 | 85.5 | 13507.3% | 588 |
| [AS174](https://asrank.caida.org/asns/174) | 100.7 | 102.5 | 43.5% | 505 |
| [AS2914](https://asrank.caida.org/asns/2914) | 102.5 | 71.0 | 56.6% | 356 |

By country, **IN** contributes the most to RTT with a mean of 17.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 17.8 | 7.5 | 35,861 |
| LK | 181.8 | 0.0 | 31,885 |
| SG | 599.2 | 13.1 | 19,229 |
| FR | 4.7 | 0.3 | 2,084 |
| sg | 34.2 | 1.0 | 1,047 |
| HK | 35.3 | 34.1 | 657 |
| AE | 580.1 | 3.9 | 354 |
| DE | 31.5 | 45.4 | 147 |

### April 2025

The single largest RTT contributor is **AS45489**, adding a mean of **86.6 ms** per traceroute (97.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 86.6 | 35.6 | 97.4% | 14,948 |
| [AS9498](https://asrank.caida.org/asns/9498) | 44.6 | 33.0 | 49.8% | 6,093 |
| [AS4755](https://asrank.caida.org/asns/4755) | 3.5 | 1.0 | 3.5% | 5,945 |
| [AS6453](https://asrank.caida.org/asns/6453) | 48.0 | 42.2 | 64.2% | 5,846 |
| [AS55836](https://asrank.caida.org/asns/55836) | 51.7 | 35.4 | 61.4% | 5,781 |
| [AS64049](https://asrank.caida.org/asns/64049) | 3.2 | 0.0 | 3.9% | 5,774 |
| [AS18001](https://asrank.caida.org/asns/18001) | 12.1 | 2.1 | 12.1% | 2,021 |
| [AS174](https://asrank.caida.org/asns/174) | 100.6 | 102.1 | 42.8% | 444 |
| [AS15412](https://asrank.caida.org/asns/15412) | 5085.6 | 99.2 | 3470.7% | 345 |
| [AS2914](https://asrank.caida.org/asns/2914) | 149.2 | 133.7 | 77.1% | 198 |

By country, **IN** contributes the most to RTT with a mean of 16.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 16.5 | 6.6 | 51,816 |
| LK | 21.2 | 0.0 | 44,287 |
| SG | 86.1 | 5.3 | 25,632 |
| FR | 4.3 | 0.5 | 1,086 |
| sg | 68.0 | 15.6 | 434 |
| HK | 32.7 | 34.1 | 427 |
| US | 94.2 | 97.6 | 188 |
| AE | 23.3 | 15.1 | 111 |

### May 2025

The single largest RTT contributor is **AS45489**, adding a mean of **390.0 ms** per traceroute (386.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 390.0 | 34.9 | 386.5% | 20,241 |
| [AS4755](https://asrank.caida.org/asns/4755) | 6.1 | 1.0 | 4.8% | 7,991 |
| [AS6453](https://asrank.caida.org/asns/6453) | 47.5 | 43.0 | 64.2% | 7,976 |
| [AS9498](https://asrank.caida.org/asns/9498) | 43.6 | 33.0 | 48.7% | 7,881 |
| [AS55836](https://asrank.caida.org/asns/55836) | 48.5 | 35.5 | 56.7% | 7,626 |
| [AS64049](https://asrank.caida.org/asns/64049) | 7.4 | 1.0 | 7.7% | 7,611 |
| [AS18001](https://asrank.caida.org/asns/18001) | 14.6 | 4.9 | 13.7% | 2,224 |
| [AS15412](https://asrank.caida.org/asns/15412) | 26715.9 | 202.4 | 15132.2% | 645 |
| [AS174](https://asrank.caida.org/asns/174) | 111.6 | 115.3 | 46.1% | 547 |
| [AS2914](https://asrank.caida.org/asns/2914) | 175.8 | 153.8 | 83.0% | 280 |

By country, **IN** contributes the most to RTT with a mean of 16.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 16.1 | 7.7 | 67,683 |
| LK | 130.2 | 0.0 | 56,936 |
| SG | 464.4 | 2.3 | 38,528 |
| FR | 4.7 | 0.4 | 765 |
| GB | 7.2 | 4.3 | 719 |
| sg | 88.1 | 34.3 | 520 |
| HK | 32.7 | 32.8 | 480 |
| US | 88.9 | 101.1 | 266 |

### June 2025

The single largest RTT contributor is **AS45489**, adding a mean of **27.4 ms** per traceroute (33.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 27.4 | 34.5 | 33.0% | 55,963 |
| [AS55836](https://asrank.caida.org/asns/55836) | 48.1 | 35.3 | 57.3% | 22,489 |
| [AS64049](https://asrank.caida.org/asns/64049) | 8.6 | 0.1 | 9.2% | 22,468 |
| [AS9498](https://asrank.caida.org/asns/9498) | 44.5 | 33.2 | 51.1% | 22,190 |
| [AS4755](https://asrank.caida.org/asns/4755) | 11.6 | 1.0 | 8.2% | 21,818 |
| [AS6453](https://asrank.caida.org/asns/6453) | 45.9 | 40.9 | 61.1% | 21,351 |
| [AS18001](https://asrank.caida.org/asns/18001) | 16.5 | 6.0 | 15.9% | 5,816 |
| [AS1299](https://asrank.caida.org/asns/1299) | 33.3 | 31.2 | 17.0% | 1,608 |
| [AS174](https://asrank.caida.org/asns/174) | 111.7 | 109.0 | 47.5% | 1,432 |
| [AS15412](https://asrank.caida.org/asns/15412) | 120.5 | 107.8 | 66.1% | 1,423 |

By country, **IN** contributes the most to RTT with a mean of 17.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 17.8 | 10.2 | 177,176 |
| LK | 1.3 | 0.0 | 170,317 |
| SG | 23.6 | 30.1 | 87,590 |
| FR | 8.3 | 6.8 | 5,394 |
| GB | 5.4 | 3.2 | 3,612 |
| sg | 64.8 | 30.7 | 1,499 |
| HK | 34.7 | 34.9 | 1,148 |
| AE | 30.6 | 42.2 | 437 |

### July 2025

The single largest RTT contributor is **AS45489**, adding a mean of **35.7 ms** per traceroute (43.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 35.7 | 7.6 | 43.2% | 71,746 |
| [AS55836](https://asrank.caida.org/asns/55836) | 48.7 | 35.2 | 58.5% | 35,191 |
| [AS64049](https://asrank.caida.org/asns/64049) | 11.9 | 1.8 | 11.6% | 35,152 |
| [AS4755](https://asrank.caida.org/asns/4755) | 11.6 | 1.0 | 7.9% | 35,130 |
| [AS6453](https://asrank.caida.org/asns/6453) | 45.3 | 39.0 | 58.9% | 33,904 |
| [AS9498](https://asrank.caida.org/asns/9498) | 46.0 | 33.1 | 52.5% | 15,821 |
| [AS7642](https://asrank.caida.org/asns/7642) | 32.2 | 32.5 | 39.3% | 8,950 |
| [AS18001](https://asrank.caida.org/asns/18001) | 12.6 | 4.6 | 11.8% | 7,371 |
| [AS1299](https://asrank.caida.org/asns/1299) | 31.2 | 27.6 | 15.9% | 2,918 |
| [AS15412](https://asrank.caida.org/asns/15412) | 177.5 | 106.2 | 101.6% | 2,011 |

By country, **IN** contributes the most to RTT with a mean of 17.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 17.1 | 7.9 | 250,227 |
| LK | 6.7 | 0.0 | 216,652 |
| SG | 24.8 | 19.4 | 105,224 |
| FR | 7.9 | 6.1 | 8,579 |
| GB | 6.8 | 4.0 | 6,809 |
| sg | 71.3 | 32.9 | 2,424 |
| HK | 37.1 | 37.1 | 825 |
| AE | 34.8 | 44.1 | 604 |

### August 2025

The single largest RTT contributor is **AS45489**, adding a mean of **29.6 ms** per traceroute (27.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 29.6 | 1.7 | 27.5% | 24,617 |
| [AS55836](https://asrank.caida.org/asns/55836) | 48.9 | 35.4 | 57.4% | 14,725 |
| [AS64049](https://asrank.caida.org/asns/64049) | 12.7 | 0.4 | 10.7% | 14,702 |
| [AS4755](https://asrank.caida.org/asns/4755) | 8.3 | 0.9 | 6.0% | 14,183 |
| [AS6453](https://asrank.caida.org/asns/6453) | 46.4 | 41.6 | 61.7% | 13,675 |
| [AS7642](https://asrank.caida.org/asns/7642) | 33.1 | 32.8 | 40.4% | 5,389 |
| [AS18001](https://asrank.caida.org/asns/18001) | 10.8 | 3.5 | 9.7% | 2,221 |
| [AS174](https://asrank.caida.org/asns/174) | 113.3 | 139.5 | 54.0% | 1,041 |
| [AS2914](https://asrank.caida.org/asns/2914) | 88.9 | 40.2 | 47.1% | 748 |
| [AS1299](https://asrank.caida.org/asns/1299) | 34.1 | 29.0 | 17.5% | 471 |

By country, **IN** contributes the most to RTT with a mean of 15.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 15.3 | 5.6 | 97,786 |
| LK | 6.5 | 0.0 | 72,340 |
| SG | 37.9 | 2.8 | 34,035 |
| FR | 8.5 | 5.9 | 2,837 |
| GB | 87.5 | 6.6 | 1,488 |
| sg | 70.1 | 33.7 | 807 |
| AE | 24.0 | 21.2 | 267 |
| NL | 25.0 | 29.5 | 89 |

### September 2025

The single largest RTT contributor is **AS45489**, adding a mean of **46.8 ms** per traceroute (50.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 46.8 | 33.9 | 50.7% | 20,542 |
| [AS4755](https://asrank.caida.org/asns/4755) | 7.5 | 0.9 | 5.3% | 8,979 |
| [AS6453](https://asrank.caida.org/asns/6453) | 53.9 | 40.7 | 58.4% | 8,650 |
| [AS55836](https://asrank.caida.org/asns/55836) | 48.8 | 35.2 | 56.2% | 8,341 |
| [AS64049](https://asrank.caida.org/asns/64049) | 9.0 | 0.1 | 9.3% | 8,336 |
| [AS9498](https://asrank.caida.org/asns/9498) | 43.2 | 33.3 | 45.6% | 7,190 |
| [AS18001](https://asrank.caida.org/asns/18001) | 19.3 | 3.2 | 15.2% | 2,254 |
| [AS9329](https://asrank.caida.org/asns/9329) | 6.4 | 2.6 | 7.2% | 1,692 |
| [AS45117](https://asrank.caida.org/asns/45117) | 17.7 | 17.2 | 14.9% | 1,462 |
| [AS174](https://asrank.caida.org/asns/174) | 137.2 | 163.8 | 55.8% | 1,030 |

By country, **IN** contributes the most to RTT with a mean of 17.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 17.8 | 6.4 | 72,932 |
| LK | 7.8 | 0.0 | 64,685 |
| SG | 43.9 | 25.5 | 31,185 |
| FR | 5.9 | 0.1 | 2,036 |
| US | 15.4 | 9.4 | 597 |
| sg | 71.0 | 29.6 | 512 |
| GB | 9.9 | 7.0 | 273 |
| CA | 2.7 | 0.0 | 144 |

### October 2025

The single largest RTT contributor is **AS45489**, adding a mean of **42.0 ms** per traceroute (48.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 42.0 | 27.3 | 48.3% | 24,893 |
| [AS4755](https://asrank.caida.org/asns/4755) | 7.1 | 0.9 | 5.9% | 14,290 |
| [AS6453](https://asrank.caida.org/asns/6453) | 46.1 | 39.1 | 59.5% | 13,673 |
| [AS55836](https://asrank.caida.org/asns/55836) | 48.2 | 35.3 | 57.2% | 13,091 |
| [AS64049](https://asrank.caida.org/asns/64049) | 9.2 | 0.0 | 9.6% | 13,087 |
| [AS18001](https://asrank.caida.org/asns/18001) | 13.5 | 2.9 | 11.8% | 2,483 |
| [AS174](https://asrank.caida.org/asns/174) | 69.4 | 17.3 | 33.5% | 1,852 |
| [AS9498](https://asrank.caida.org/asns/9498) | 45.4 | 45.6 | 50.8% | 1,740 |
| [AS9329](https://asrank.caida.org/asns/9329) | 7.0 | 7.2 | 10.3% | 1,657 |
| [AS15412](https://asrank.caida.org/asns/15412) | 1344.8 | 104.1 | 806.1% | 393 |

By country, **IN** contributes the most to RTT with a mean of 14.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 14.3 | 3.4 | 98,532 |
| LK | 8.8 | 0.0 | 77,056 |
| SG | 39.3 | 16.4 | 30,699 |
| FR | 11.5 | 2.5 | 4,067 |
| MY | 9.4 | 0.0 | 1,183 |
| sg | 69.2 | 31.7 | 791 |
| US | 11.6 | 9.0 | 241 |
| HK | 31.5 | 0.9 | 134 |

### November 2025

The single largest RTT contributor is **AS45489**, adding a mean of **38.2 ms** per traceroute (32.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 38.2 | 8.5 | 32.0% | 8,060 |
| [AS55836](https://asrank.caida.org/asns/55836) | 44.2 | 33.7 | 45.4% | 5,188 |
| [AS64049](https://asrank.caida.org/asns/64049) | 44.8 | 29.7 | 31.5% | 5,123 |
| [AS4755](https://asrank.caida.org/asns/4755) | 9.1 | 0.9 | 6.5% | 5,101 |
| [AS6453](https://asrank.caida.org/asns/6453) | 45.3 | 36.4 | 54.4% | 4,793 |
| [AS18001](https://asrank.caida.org/asns/18001) | 30.4 | 2.7 | 18.5% | 998 |
| [AS174](https://asrank.caida.org/asns/174) | 61.0 | 30.1 | 30.9% | 998 |
| [AS9498](https://asrank.caida.org/asns/9498) | 42.3 | 33.2 | 46.7% | 551 |
| [AS2914](https://asrank.caida.org/asns/2914) | 143.4 | 138.5 | 75.6% | 160 |
| [AS15412](https://asrank.caida.org/asns/15412) | 2892.1 | 104.5 | 1724.0% | 155 |

By country, **IN** contributes the most to RTT with a mean of 19.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 19.7 | 9.6 | 34,245 |
| LK | 8.5 | 0.0 | 24,345 |
| SG | 61.4 | 1.0 | 10,927 |
| FR | 11.5 | 4.0 | 4,291 |
| sg | 76.1 | 40.8 | 299 |
| HK | 54.1 | 1.3 | 46 |
| MY | 6.3 | 0.0 | 44 |
| AE | 12.5 | 4.4 | 42 |

### December 2025

The single largest RTT contributor is **AS45489**, adding a mean of **15.5 ms** per traceroute (10.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 15.5 | 7.3 | 10.4% | 7,043 |
| [AS55836](https://asrank.caida.org/asns/55836) | 38.4 | 27.1 | 30.4% | 6,274 |
| [AS64049](https://asrank.caida.org/asns/64049) | 86.3 | 98.3 | 57.5% | 6,060 |
| [AS4755](https://asrank.caida.org/asns/4755) | 11.6 | 1.3 | 7.8% | 5,397 |
| [AS6453](https://asrank.caida.org/asns/6453) | 56.5 | 35.5 | 52.9% | 4,974 |
| [AS174](https://asrank.caida.org/asns/174) | 53.7 | 30.0 | 28.9% | 1,666 |
| [AS18001](https://asrank.caida.org/asns/18001) | 54.3 | 9.5 | 36.2% | 1,392 |
| [AS2914](https://asrank.caida.org/asns/2914) | 147.6 | 150.2 | 70.2% | 265 |
| [AS15412](https://asrank.caida.org/asns/15412) | 105.7 | 102.8 | 60.2% | 234 |
| [AS9329](https://asrank.caida.org/asns/9329) | 501.3 | 6.6 | 236.7% | 171 |

By country, **IN** contributes the most to RTT with a mean of 27.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 27.5 | 17.9 | 35,586 |
| LK | 8.8 | 0.0 | 21,602 |
| FR | 13.3 | 6.6 | 9,004 |
| SG | 22.9 | 0.4 | 8,974 |
| sg | 81.0 | 40.8 | 477 |
| HK | 40.8 | 32.6 | 127 |
| AE | 19.1 | 19.2 | 63 |
| DE | 6.8 | 0.3 | 33 |

### January 2026

The single largest RTT contributor is **AS45489**, adding a mean of **64.3 ms** per traceroute (21.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 64.3 | 7.1 | 21.7% | 15,501 |
| [AS4755](https://asrank.caida.org/asns/4755) | 26.6 | 31.7 | 27.5% | 11,576 |
| [AS55836](https://asrank.caida.org/asns/55836) | 40.4 | 26.6 | 25.2% | 11,238 |
| [AS6453](https://asrank.caida.org/asns/6453) | 31.9 | 1.6 | 23.0% | 11,025 |
| [AS64049](https://asrank.caida.org/asns/64049) | 99.5 | 99.9 | 47.5% | 10,724 |
| [AS4637](https://asrank.caida.org/asns/4637) | 44.8 | 33.6 | 46.5% | 6,931 |
| [AS18001](https://asrank.caida.org/asns/18001) | 68.9 | 5.1 | 65.1% | 2,631 |
| [AS174](https://asrank.caida.org/asns/174) | 56.6 | 33.7 | 33.0% | 2,615 |
| [AS9329](https://asrank.caida.org/asns/9329) | 152.0 | 6.1 | 70.5% | 770 |
| [AS15412](https://asrank.caida.org/asns/15412) | 106.9 | 102.6 | 66.1% | 492 |

By country, **IN** contributes the most to RTT with a mean of 33.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 33.0 | 22.8 | 59,710 |
| LK | 9.4 | 0.0 | 47,802 |
| SG | 23.1 | 0.8 | 29,714 |
| FR | 62.9 | 15.1 | 14,185 |
| sg | 83.5 | 40.8 | 787 |
| HK | 35.7 | 32.3 | 688 |
| NL | 1.2 | 0.3 | 514 |
| US | 6.5 | 0.2 | 407 |

### February 2026

The single largest RTT contributor is **AS45489**, adding a mean of **79.0 ms** per traceroute (24.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 79.0 | 6.8 | 24.8% | 10,463 |
| [AS4755](https://asrank.caida.org/asns/4755) | 26.8 | 32.3 | 26.8% | 8,331 |
| [AS55836](https://asrank.caida.org/asns/55836) | 41.0 | 26.0 | 22.9% | 7,959 |
| [AS6453](https://asrank.caida.org/asns/6453) | 29.2 | 1.0 | 19.3% | 7,857 |
| [AS64049](https://asrank.caida.org/asns/64049) | 104.0 | 100.3 | 39.6% | 7,527 |
| [AS4637](https://asrank.caida.org/asns/4637) | 48.0 | 40.0 | 47.3% | 5,075 |
| [AS18001](https://asrank.caida.org/asns/18001) | 70.9 | 5.3 | 34.2% | 2,036 |
| [AS174](https://asrank.caida.org/asns/174) | 93.7 | 64.2 | 44.0% | 1,762 |
| [AS9329](https://asrank.caida.org/asns/9329) | 119.6 | 6.0 | 58.3% | 680 |
| [AS2914](https://asrank.caida.org/asns/2914) | 182.7 | 168.0 | 140.0% | 492 |

By country, **IN** contributes the most to RTT with a mean of 32.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 32.7 | 22.2 | 42,607 |
| LK | 9.5 | 0.0 | 34,255 |
| SG | 28.8 | 1.2 | 20,453 |
| FR | 81.4 | 6.7 | 9,146 |
| sg | 104.6 | 40.6 | 836 |
| US | 5.1 | 0.0 | 836 |
| HK | 60.3 | 1.6 | 244 |
| CN | 70.8 | 34.7 | 114 |

### March 2026

The single largest RTT contributor is **AS45489**, adding a mean of **67.1 ms** per traceroute (21.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 67.1 | 6.3 | 21.5% | 17,521 |
| [AS4755](https://asrank.caida.org/asns/4755) | 28.6 | 32.5 | 28.4% | 13,667 |
| [AS55836](https://asrank.caida.org/asns/55836) | 40.7 | 25.4 | 22.0% | 12,860 |
| [AS6453](https://asrank.caida.org/asns/6453) | 30.0 | 0.4 | 19.1% | 12,571 |
| [AS64049](https://asrank.caida.org/asns/64049) | 112.1 | 104.1 | 40.9% | 12,102 |
| [AS4637](https://asrank.caida.org/asns/4637) | 49.6 | 40.0 | 47.5% | 8,773 |
| [AS18001](https://asrank.caida.org/asns/18001) | 81.3 | 7.4 | 34.3% | 2,927 |
| [AS174](https://asrank.caida.org/asns/174) | 90.5 | 47.6 | 42.0% | 2,427 |
| [AS9329](https://asrank.caida.org/asns/9329) | 133.0 | 7.3 | 63.5% | 1,571 |
| [AS2914](https://asrank.caida.org/asns/2914) | 133.5 | 146.8 | 73.8% | 763 |

By country, **IN** contributes the most to RTT with a mean of 33.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 33.5 | 22.3 | 70,228 |
| LK | 9.7 | 0.0 | 56,338 |
| SG | 29.8 | 2.9 | 31,988 |
| FR | 82.0 | 12.0 | 13,413 |
| US | 7.4 | 3.0 | 1,244 |
| sg | 85.8 | 40.5 | 1,142 |
| HK | 40.5 | 1.2 | 283 |
| AE | 13.3 | 1.1 | 142 |

### April 2026

The single largest RTT contributor is **AS45489**, adding a mean of **69.8 ms** per traceroute (22.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 69.8 | 9.4 | 22.3% | 13,563 |
| [AS4755](https://asrank.caida.org/asns/4755) | 27.9 | 27.3 | 22.5% | 10,896 |
| [AS55836](https://asrank.caida.org/asns/55836) | 40.8 | 25.6 | 21.3% | 9,742 |
| [AS6453](https://asrank.caida.org/asns/6453) | 50.7 | 31.0 | 30.4% | 9,301 |
| [AS64049](https://asrank.caida.org/asns/64049) | 114.0 | 104.5 | 41.3% | 9,094 |
| [AS4637](https://asrank.caida.org/asns/4637) | 71.4 | 40.5 | 56.0% | 3,937 |
| [AS1299](https://asrank.caida.org/asns/1299) | 29.8 | 31.7 | 16.0% | 3,242 |
| [AS18001](https://asrank.caida.org/asns/18001) | 97.1 | 5.7 | 92.1% | 2,462 |
| [AS2914](https://asrank.caida.org/asns/2914) | 104.1 | 39.5 | 82.8% | 1,493 |
| [AS9329](https://asrank.caida.org/asns/9329) | 167.8 | 11.6 | 83.6% | 1,338 |

By country, **IN** contributes the most to RTT with a mean of 36.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 36.0 | 22.6 | 53,808 |
| LK | 13.2 | 0.0 | 44,204 |
| SG | 29.2 | 0.3 | 20,153 |
| FR | 47.7 | 6.2 | 19,567 |
| GB | 4.2 | 4.2 | 3,437 |
| sg | 64.7 | 37.6 | 2,374 |
| US | 6.6 | 0.0 | 987 |
| HK | 58.3 | 3.3 | 285 |

### May 2026

The single largest RTT contributor is **AS45489**, adding a mean of **83.0 ms** per traceroute (28.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 83.0 | 41.9 | 28.3% | 18,902 |
| [AS4755](https://asrank.caida.org/asns/4755) | 29.2 | 23.9 | 19.0% | 15,144 |
| [AS55836](https://asrank.caida.org/asns/55836) | 38.5 | 25.3 | 20.0% | 14,496 |
| [AS64049](https://asrank.caida.org/asns/64049) | 116.4 | 105.8 | 43.6% | 13,666 |
| [AS6453](https://asrank.caida.org/asns/6453) | 59.4 | 32.1 | 33.1% | 13,089 |
| [AS1299](https://asrank.caida.org/asns/1299) | 20.5 | 11.0 | 11.0% | 8,160 |
| [AS18001](https://asrank.caida.org/asns/18001) | 106.3 | 5.4 | 96.5% | 3,564 |
| [AS2914](https://asrank.caida.org/asns/2914) | 86.3 | 40.4 | 78.7% | 2,068 |
| [AS174](https://asrank.caida.org/asns/174) | 53.2 | 52.7 | 31.1% | 2,011 |
| [AS4637](https://asrank.caida.org/asns/4637) | 125.0 | 143.2 | 67.7% | 1,808 |

By country, **IN** contributes the most to RTT with a mean of 36.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 36.3 | 22.2 | 81,547 |
| LK | 13.7 | 0.1 | 61,836 |
| FR | 33.9 | 4.1 | 45,939 |
| SG | 29.6 | 0.3 | 22,917 |
| GB | 3.9 | 2.9 | 16,965 |
| sg | 58.9 | 37.7 | 2,819 |
| US | 4.6 | 0.0 | 1,267 |
| HK | 57.6 | 12.1 | 611 |

### June 2026

The single largest RTT contributor is **AS45489**, adding a mean of **83.7 ms** per traceroute (29.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 83.7 | 49.3 | 29.9% | 7,690 |
| [AS4755](https://asrank.caida.org/asns/4755) | 118.4 | 136.7 | 65.2% | 4,818 |
| [AS55836](https://asrank.caida.org/asns/55836) | 37.1 | 23.1 | 15.3% | 4,412 |
| [AS64049](https://asrank.caida.org/asns/64049) | 118.5 | 107.9 | 39.3% | 4,078 |
| [AS6453](https://asrank.caida.org/asns/6453) | 33.2 | 5.4 | 18.9% | 2,803 |
| [AS174](https://asrank.caida.org/asns/174) | 38.2 | 38.2 | 21.4% | 1,958 |
| [AS1299](https://asrank.caida.org/asns/1299) | 5.6 | 0.4 | 3.1% | 1,775 |
| [AS9498](https://asrank.caida.org/asns/9498) | 182.9 | 161.0 | 81.6% | 1,071 |
| [AS9329](https://asrank.caida.org/asns/9329) | 168.8 | 9.2 | 78.9% | 858 |
| [AS18001](https://asrank.caida.org/asns/18001) | 145.3 | 6.9 | 124.7% | 695 |

By country, **IN** contributes the most to RTT with a mean of 49.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 49.8 | 22.8 | 28,587 |
| LK | 13.8 | 0.0 | 24,553 |
| FR | 30.4 | 3.5 | 19,562 |
| SG | 31.7 | 0.7 | 5,515 |
| GB | 3.8 | 1.5 | 4,038 |
| NL | 14.2 | 6.8 | 673 |
| sg | 32.0 | 33.5 | 396 |
| US | 94.8 | 19.8 | 242 |

### July 2026

The single largest RTT contributor is **AS45489**, adding a mean of **59.3 ms** per traceroute (23.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 59.3 | 31.7 | 23.2% | 49,038 |
| [AS9329](https://asrank.caida.org/asns/9329) | 47.1 | 0.0 | 56.2% | 40,518 |
| [AS9498](https://asrank.caida.org/asns/9498) | 90.2 | 49.2 | 43.0% | 39,822 |
| [AS18001](https://asrank.caida.org/asns/18001) | 322.6 | 148.6 | 343.5% | 11,465 |
| [AS133243](https://asrank.caida.org/asns/133243) | 26.2 | 27.1 | 45.5% | 10,989 |
| [AS45356](https://asrank.caida.org/asns/45356) | 39.4 | 18.1 | 26.2% | 3,887 |
| [AS4755](https://asrank.caida.org/asns/4755) | 49.7 | 27.5 | 29.1% | 3,045 |
| [AS6453](https://asrank.caida.org/asns/6453) | 64.9 | 35.4 | 39.5% | 2,916 |
| [AS55836](https://asrank.caida.org/asns/55836) | 49.2 | 25.1 | 22.0% | 1,962 |
| [AS64049](https://asrank.caida.org/asns/64049) | 117.9 | 106.5 | 36.3% | 1,627 |

By country, **LK** contributes the most to RTT with a mean of 27.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| LK | 27.0 | 0.1 | 247,778 |
| IN | 59.9 | 18.6 | 119,995 |
| FR | 23.6 | 4.9 | 52,795 |
| SG | 47.1 | 16.7 | 12,075 |
| NL | 13.6 | 14.8 | 4,047 |
| US | 66.2 | 15.8 | 2,039 |
| AE | 31.2 | 21.0 | 1,370 |
| GB | 12.7 | 3.4 | 354 |

### August 2026

The single largest RTT contributor is **AS138754**, adding a mean of **1.1 ms** per traceroute (1.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS138754](https://asrank.caida.org/asns/138754) | 1.1 | 0.2 | 1.0% | 42,712 |
| [AS45489](https://asrank.caida.org/asns/45489) | 25.3 | 17.3 | 12.5% | 31,396 |
| [AS9329](https://asrank.caida.org/asns/9329) | 40.7 | 1.0 | 46.9% | 28,030 |
| [AS9498](https://asrank.caida.org/asns/9498) | 73.5 | 44.8 | 40.7% | 25,971 |
| [AS18001](https://asrank.caida.org/asns/18001) | 336.5 | 158.8 | 344.3% | 9,799 |
| [AS133243](https://asrank.caida.org/asns/133243) | 27.1 | 27.7 | 48.2% | 7,973 |
| [AS45356](https://asrank.caida.org/asns/45356) | 24.7 | 18.9 | 23.9% | 3,161 |
| [AS6453](https://asrank.caida.org/asns/6453) | 64.7 | 37.9 | 40.2% | 1,312 |
| [AS64049](https://asrank.caida.org/asns/64049) | 131.1 | 133.0 | 38.9% | 607 |
| [AS4637](https://asrank.caida.org/asns/4637) | 57.8 | 35.3 | 32.0% | 560 |

By country, **LK** contributes the most to RTT with a mean of 25.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| LK | 25.4 | 0.8 | 177,648 |
| IN | 30.9 | 0.2 | 78,914 |
| FR | 8.3 | 0.2 | 38,420 |
| SG | 74.2 | 15.9 | 9,455 |
| NL | 17.1 | 16.6 | 2,771 |
| MY | 33.5 | 28.9 | 969 |
| AE | 36.1 | 0.5 | 391 |
| DE | 56.6 | 24.6 | 319 |

### September 2026

The single largest RTT contributor is **AS45489**, adding a mean of **44.1 ms** per traceroute (26.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 44.1 | 32.0 | 26.3% | 64,427 |
| [AS9329](https://asrank.caida.org/asns/9329) | 59.2 | 0.3 | 62.7% | 44,656 |
| [AS138754](https://asrank.caida.org/asns/138754) | 1.2 | 0.2 | 1.2% | 35,266 |
| [AS3491](https://asrank.caida.org/asns/3491) | 46.2 | 36.9 | 31.4% | 27,551 |
| [AS15412](https://asrank.caida.org/asns/15412) | 27.0 | 30.9 | 20.2% | 25,644 |
| [AS18101](https://asrank.caida.org/asns/18101) | 78.6 | 14.4 | 59.3% | 23,674 |
| [AS4755](https://asrank.caida.org/asns/4755) | 28.5 | 32.1 | 22.3% | 16,901 |
| [AS18001](https://asrank.caida.org/asns/18001) | 283.5 | 117.8 | 271.2% | 15,087 |
| [AS55836](https://asrank.caida.org/asns/55836) | 44.0 | 28.4 | 19.4% | 11,465 |
| [AS64049](https://asrank.caida.org/asns/64049) | 126.0 | 107.5 | 40.5% | 10,594 |

By country, **LK** contributes the most to RTT with a mean of 23.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| LK | 23.7 | 0.1 | 320,601 |
| IN | 110.2 | 2.3 | 200,397 |
| SG | 17.3 | 0.3 | 91,582 |
| HK | 26.6 | 35.2 | 47,900 |
| FR | 59.9 | 88.1 | 24,911 |
| sg | 15.4 | 0.4 | 18,026 |
| ES | 24.0 | 30.8 | 2,782 |
| MY | 31.5 | 29.0 | 1,212 |

### October 2026

The single largest RTT contributor is **AS45489**, adding a mean of **67.4 ms** per traceroute (21.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 67.4 | 4.2 | 21.5% | 7,717 |
| [AS4755](https://asrank.caida.org/asns/4755) | 26.1 | 17.7 | 20.2% | 5,897 |
| [AS55836](https://asrank.caida.org/asns/55836) | 40.4 | 28.3 | 15.9% | 4,283 |
| [AS64049](https://asrank.caida.org/asns/64049) | 123.1 | 107.3 | 40.1% | 3,647 |
| [AS6453](https://asrank.caida.org/asns/6453) | 79.8 | 43.4 | 57.1% | 3,577 |
| [AS2914](https://asrank.caida.org/asns/2914) | 37.3 | 34.3 | 46.1% | 2,078 |
| [AS9329](https://asrank.caida.org/asns/9329) | 218.8 | 14.8 | 98.5% | 1,940 |
| [AS3491](https://asrank.caida.org/asns/3491) | 118.4 | 120.3 | 53.6% | 1,518 |
| [AS18001](https://asrank.caida.org/asns/18001) | 160.0 | 13.2 | 73.4% | 1,013 |
| [AS174](https://asrank.caida.org/asns/174) | 61.0 | 50.0 | 40.2% | 220 |

By country, **IN** contributes the most to RTT with a mean of 21.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| IN | 21.9 | 1.3 | 41,878 |
| LK | 23.8 | 0.0 | 27,772 |
| SG | 29.6 | 0.7 | 7,337 |
| FR | 98.0 | 100.3 | 4,559 |
| sg | 17.5 | 0.5 | 4,219 |
| HK | 66.7 | 72.3 | 2,655 |
| AE | 12.9 | 0.0 | 59 |
| US | 33.5 | 9.8 | 35 |

### November 2026

The single largest RTT contributor is **AS45489**, adding a mean of **110.7 ms** per traceroute (48.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS45489](https://asrank.caida.org/asns/45489) | 110.7 | 121.3 | 48.4% | 3,981 |
| [AS9329](https://asrank.caida.org/asns/9329) | 95.0 | 9.0 | 41.6% | 3,694 |
| [AS6453](https://asrank.caida.org/asns/6453) | 35.7 | 32.9 | 33.3% | 3,475 |
| [AS4755](https://asrank.caida.org/asns/4755) | 1.6 | 1.1 | 0.7% | 1,544 |
| [AS64049](https://asrank.caida.org/asns/64049) | 111.2 | 128.5 | 35.0% | 1,459 |
| [AS3491](https://asrank.caida.org/asns/3491) | 74.9 | 72.2 | 32.4% | 1,303 |
| [AS18001](https://asrank.caida.org/asns/18001) | 302.8 | 169.4 | 136.9% | 527 |
| [AS55836](https://asrank.caida.org/asns/55836) | 15.6 | 2.4 | 8.2% | 341 |
| [AS4637](https://asrank.caida.org/asns/4637) | 113.4 | 52.7 | 51.8% | 193 |
| [AS2914](https://asrank.caida.org/asns/2914) | 48.2 | 41.0 | 40.6% | 121 |

By country, **LK** contributes the most to RTT with a mean of 44.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| LK | 44.7 | 2.6 | 19,796 |
| IN | 10.0 | 0.8 | 16,849 |
| SG | 55.6 | 7.3 | 4,904 |
| HK | 60.2 | 70.4 | 1,565 |
| FR | 44.8 | 9.2 | 1,464 |
| US | 17.1 | 0.1 | 187 |
| sg | 1.3 | 0.0 | 101 |
| DE | 3.1 | 0.4 | 65 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| maa01 | 34.3% | 33.0% | -1.3pp |
| maa02 | 32.8% | 33.5% | +0.6pp |
| maa03 | 32.9% | 33.3% | +0.4pp |
| sin01 | 0.0% | 0.2% | +0.2pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 8.9 | 8.8 | -0.1 |
| **AS Path Length** (mean) | 2.7 | 2.7 | -0.0 |
| **Geo Distance** (mean) | 5388.6 km | 5487.5 km | +99.0 km |
| **Countries Traversed** (mean) | 2.8 | 2.8 | -0.0 |

### IXP Crossing

- **January 2025:** 61.7% (3,314 / 5,375)
- **February 2025:** 58.7% (8,689 / 14,798)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| DE-CIX_Frankfurt:_DE-CIX_Frankfurt_Peering_LAN | -- | 44 | DE |
| Equinix_Singapore | 3,314 | 8,645 | SG |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 5,375 | 14,798 |
| Unique transit ASNs | 9 | 9 |
| HHI | 0.385 | 0.359 |
| Top-1 share | 85.8% | 80.8% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| 200–1,000 km | 0.0459 | 0.0111 | 121 | 371 |
| 1,000–5,000 km | 0.0390 | 0.0259 | 1,389 | 3,554 |
| $>5{,}000$ km | 0.0071 | 0.0051 | 3,865 | 10,840 |
| $<50$ km | -- | 0.0004 | -- | 33 |
