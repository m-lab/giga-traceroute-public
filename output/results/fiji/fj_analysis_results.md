# Fiji School Traceroute Analysis Results

**Country:** Fiji (FJ)  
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
| School measurements | 6,343 | 25,527 | 38,123 | 33,450 | 41,444 | 52,112 | 47,872 | 16,201 | 8,544 | 11,092 | 10,142 | 6,613 | 9,848 | 12,984 | 13,577 | 11,191 | 8,358 | 11,743 | 13,833 | 9,534 | 12,335 | 14,795 | 17,718 |
| …with a usable traceroute | 6,343 (100.0%) | 25,527 (100.0%) | 38,123 (100.0%) | 33,450 (100.0%) | 41,444 (100.0%) | 52,112 (100.0%) | 47,872 (100.0%) | 16,201 (100.0%) | 8,544 (100.0%) | 11,092 (100.0%) | 10,142 (100.0%) | 6,613 (100.0%) | 9,848 (100.0%) | 12,984 (100.0%) | 13,577 (100.0%) | 11,191 (100.0%) | 8,358 (100.0%) | 11,743 (100.0%) | 13,833 (100.0%) | 9,534 (100.0%) | 12,335 (100.0%) | 14,795 (100.0%) | 17,718 (100.0%) |
| Total rows | 6,343 | 25,527 | 38,123 | 33,450 | 41,444 | 52,112 | 47,872 | 16,201 | 8,544 | 11,092 | 10,142 | 6,613 | 9,848 | 12,984 | 13,577 | 11,191 | 8,358 | 11,743 | 13,833 | 9,534 | 12,335 | 14,795 | 17,718 |
| Unique school IPs | 556 | 1,267 | 1,372 | 1,499 | 1,504 | 1,892 | 1,927 | 1,583 | 1,021 | 1,348 | 1,256 | 1,254 | 1,626 | 2,245 | 2,321 | 2,141 | 1,702 | 2,736 | 2,879 | 2,240 | 2,884 | 2,737 | 3,420 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 380 | 575 | 712 | 1,085 | 1,171 | 1,043 | 818 | 1,926 | 2,367 | 1,486 | 2,243 | 2,326 | 3,334 |
| …from schools geolocated abroad | 89 | 582 | 725 | 792 | 94 | 33 | 59 | 3 | 1 | 28 | 11 | 236 | 1,778 | 2 | 22 | 2 | 0 | 0 | 25 | 33 | 4 | 127 | 262 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 7 | 23 | 47 | 97 | 103 | 24 | 83 | 78 | 65 | 72 | 60 | 82 |
| …not run by the Giga Meter app | 6,343 | 25,527 | 38,123 | 33,450 | 41,444 | 52,112 | 47,872 | 16,201 | 8,544 | 11,092 | 7,687 | 3,235 | 5,395 | 4,916 | 4,170 | 2,810 | 2,397 | 3,807 | 4,021 | 2,840 | 3,170 | 2,482 | 2,350 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

262 school tests (1.5%) in November 2026 are from schools GIGA lists in Fiji that geolocation places elsewhere (AU 260, NZ 2). They are counted here.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| akl01 (Auckland) | 6,003 | 23,776 | 35,811 | 31,552 | 39,627 | 49,806 | 45,658 | 15,469 | 8,177 | 10,500 | 9,625 | 6,096 | 8,029 | 12,377 | 13,119 | 10,841 | 7,958 | 11,120 | 13,184 | 9,014 | 11,599 | 13,993 | 16,779 | 94.6% | 93.1% | 93.9% | 94.3% | 95.6% | 95.6% | 95.4% | 95.5% | 95.7% | 94.7% | 94.9% | 92.2% | 81.5% | 95.3% | 96.6% | 96.9% | 95.2% | 94.7% | 95.3% | 94.5% | 94.0% | 94.6% | 94.7% |
| del02 | -- | -- | 112 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| del04 | -- | -- | 24 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 6 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 5 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | 5 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra174 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% |
| fra396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd02 | 18 | 107 | 153 | 240 | 52 | 27 | 47 | 3 | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.3% | 0.4% | 0.4% | 0.7% | 0.1% | 0.1% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd07 | -- | -- | -- | 7 | 9 | -- | 8 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 25 | 8 | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd63770 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| iad03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| iad04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| icn02 | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| kix02 | 65 | 102 | 114 | 118 | 16 | 6 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1.0% | 0.4% | 0.3% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| lga08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhe152605 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | 1 | 2 | -- | 1 | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mel02 | -- | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mel03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 7 | 30 | -- | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.2% | 0.0% | 0.0% |
| oma03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 11 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ord02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ord03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| per01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| per02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin01 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 29 | -- | -- | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| sin04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 27 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% |
| sin396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 15 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% |
| slc02 | -- | 50 | 185 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.2% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| syd03 | -- | 262 | 107 | -- | 11 | -- | -- | -- | -- | -- | -- | 90 | 465 | -- | -- | -- | -- | -- | 12 | 8 | 1 | -- | 4 | 0.0% | 1.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 4.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% | 0.0% | 0.0% | 0.0% |
| syd08 | -- | 40 | 15 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 16 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| syd15830 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 69 | 472 | -- | -- | -- | -- | -- | 6 | 5 | -- | -- | 7 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 4.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% |
| syd396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 76 | 430 | -- | -- | -- | -- | -- | 7 | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 4.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| syd54825 | -- | -- | -- | 13 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| wlg02 (Wellington) | 251 | 1,178 | 1,602 | 1,514 | 1,723 | 2,273 | 2,155 | 729 | 366 | 564 | 506 | 281 | 433 | 605 | 456 | 348 | 389 | 623 | 624 | 485 | 613 | 770 | 901 | 4.0% | 4.6% | 4.2% | 4.5% | 4.2% | 4.4% | 4.5% | 4.5% | 4.3% | 5.1% | 5.0% | 4.2% | 4.4% | 4.7% | 3.4% | 3.1% | 4.7% | 5.3% | 4.5% | 5.1% | 5.0% | 5.2% | 5.1% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 2,526 | 113 | 10,007 | 122 | 15,923 | 122 | 13,915 | 121 | 16,622 | 123 | 19,549 | 122 | 17,600 | 121 | 6,585 | 121 | 4,129 | 120 | 4,809 | 120 | 4,718 | 120 | 2,680 | 121 | 2,796 | 121 | 4,681 | 120 | 4,643 | 120 | 3,812 | 120 | 2,685 | 120 | 3,734 | 120 | 4,222 | 119 | 2,681 | 120 | 3,667 | 120 | 4,768 | 122 | 5,036 | 120 |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | 2,943 | 289 | 10,752 | 663 | 14,851 | 687 | 12,050 | 747 | 14,448 | 655 | 17,640 | 903 | 16,236 | 883 | 4,836 | 642 | 2,936 | 471 | 4,094 | 655 | 3,363 | 501 | 1,881 | 328 | 2,614 | 511 | 3,975 | 734 | 4,386 | 748 | 3,593 | 677 | 2,759 | 517 | 3,357 | 631 | 4,077 | 664 | 2,896 | 503 | 3,545 | 620 | 4,172 | 691 | 5,009 | 847 |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | 733 | 133 | 3,787 | 409 | 5,955 | 495 | 6,351 | 562 | 8,922 | 624 | 11,668 | 721 | 10,940 | 761 | 3,774 | 679 | 951 | 301 | 1,365 | 424 | 1,176 | 390 | 1,438 | 640 | 2,197 | 812 | 3,242 | 1,054 | 3,326 | 1,070 | 2,695 | 964 | 2,031 | 720 | 3,275 | 1,395 | 3,757 | 1,369 | 2,758 | 1,096 | 3,322 | 1,442 | 3,562 | 1,239 | 4,352 | 1,528 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | 25 | 5 | 641 | 55 | 550 | 49 | 135 | 30 | 1,068 | 82 | 2,249 | 130 | 2,250 | 147 | 950 | 132 | 527 | 128 | 749 | 134 | 874 | 239 | 378 | 135 | 463 | 164 | 1,084 | 335 | 1,178 | 362 | 1,089 | 378 | 877 | 344 | 1,377 | 590 | 1,752 | 726 | 1,069 | 489 | 1,604 | 664 | 2,055 | 676 | 2,967 | 910 |
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1,762 | 7 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte Ltd | 27 | 1 | 81 | 1 | 256 | 2 | 467 | 6 | 126 | 4 | 778 | 4 | 577 | 4 | 34 | 2 | -- | -- | 47 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | 18 | 1 | -- | -- | -- | -- | -- | -- | 25 | 1 | 38 | 2 | 106 | 4 | 160 | 3 | 277 | 3 |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | 43 | 11 | 152 | 13 | 228 | 11 | 252 | 19 | 53 | 3 | 5 | 2 | 42 | 4 | 3 | 1 | -- | -- | 28 | 11 | 8 | 4 | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunications Ltd | -- | -- | -- | -- | -- | -- | 106 | 7 | 164 | 9 | 195 | 8 | 210 | 4 | 19 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 21 | 17 | -- | -- | -- | -- | -- | -- | -- | -- | 81 | 26 | 73 | 31 | 72 | 4 | 73 | 8 |
| [AS19648](https://asrank.caida.org/asns/19648) | THE CHURCH OF JESUS CHRIST OF LATTER DA. | -- | -- | 50 | 1 | 185 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS24560](https://asrank.caida.org/asns/24560) | Bharti Airtel Ltd., Telemedia Services | -- | -- | -- | -- | 136 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Information an. | 40 | 3 | 57 | 3 | 9 | 1 | 119 | 3 | 24 | 2 | 28 | 2 | 17 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS38195](https://asrank.caida.org/asns/38195) | Superloop | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 115 | 12 | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 85 | 1 | -- | -- | -- | -- | 2 | 1 | 1 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS133480](https://asrank.caida.org/asns/133480) | Intergrid Group Pty Ltd | -- | -- | -- | -- | -- | -- | 55 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS9443](https://asrank.caida.org/asns/9443) | Primus Telecommunications | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 22 | 16 | 12 | 8 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 21 autonomous systems connected by 21 observed edges, built from 6,343 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 66 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 21 | 6,343 |
| AS-city | 66 | 73 | 6,343 |
- IXP nodes in AS-city graph: **5**

### February 2025

The AS-level graph for this period contains 23 autonomous systems connected by 31 observed edges, built from 25,515 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 88 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 31 | 25,515 |
| AS-city | 88 | 106 | 25,515 |
- IXP nodes in AS-city graph: **6**

### March 2025

The AS-level graph for this period contains 25 autonomous systems connected by 33 observed edges, built from 37,982 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 100 location-specific nodes, of which **9** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 33 | 37,982 |
| AS-city | 100 | 119 | 38,118 |
- IXP nodes in AS-city graph: **9**

### April 2025

The AS-level graph for this period contains 25 autonomous systems connected by 31 observed edges, built from 33,450 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 89 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 31 | 33,450 |
| AS-city | 89 | 117 | 33,450 |
- IXP nodes in AS-city graph: **6**

### May 2025

The AS-level graph for this period contains 28 autonomous systems connected by 34 observed edges, built from 30,441 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 86 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 28 | 34 | 30,441 |
| AS-city | 86 | 112 | 41,444 |
- IXP nodes in AS-city graph: **7**

### June 2025

The AS-level graph for this period contains 22 autonomous systems connected by 29 observed edges, built from 32,736 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 65 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 29 | 32,736 |
| AS-city | 65 | 82 | 52,112 |
- IXP nodes in AS-city graph: **7**

### July 2025

The AS-level graph for this period contains 21 autonomous systems connected by 24 observed edges, built from 30,330 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 66 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 24 | 30,330 |
| AS-city | 66 | 84 | 47,872 |
- IXP nodes in AS-city graph: **8**

### August 2025

The AS-level graph for this period contains 18 autonomous systems connected by 18 observed edges, built from 9,625 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 18 | 9,625 |
| AS-city | 68 | 80 | 16,201 |
- IXP nodes in AS-city graph: **5**

### September 2025

The AS-level graph for this period contains 16 autonomous systems connected by 17 observed edges, built from 4,417 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 41 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 17 | 4,417 |
| AS-city | 41 | 53 | 8,544 |
- IXP nodes in AS-city graph: **3**

### October 2025

The AS-level graph for this period contains 17 autonomous systems connected by 17 observed edges, built from 6,283 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 64 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 17 | 6,283 |
| AS-city | 64 | 78 | 11,092 |
- IXP nodes in AS-city graph: **5**

### November 2025

The AS-level graph for this period contains 22 autonomous systems connected by 25 observed edges, built from 5,554 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 67 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 25 | 5,554 |
| AS-city | 67 | 101 | 10,142 |
- IXP nodes in AS-city graph: **4**

### December 2025

The AS-level graph for this period contains 22 autonomous systems connected by 30 observed edges, built from 3,937 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 60 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 30 | 3,937 |
| AS-city | 60 | 93 | 6,613 |
- IXP nodes in AS-city graph: **5**

### January 2026

The AS-level graph for this period contains 25 autonomous systems connected by 25 observed edges, built from 6,148 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 103 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 25 | 6,148 |
| AS-city | 103 | 139 | 9,020 |
- IXP nodes in AS-city graph: **6**

### February 2026

The AS-level graph for this period contains 15 autonomous systems connected by 17 observed edges, built from 8,303 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 65 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 17 | 8,303 |
| AS-city | 65 | 102 | 12,984 |
- IXP nodes in AS-city graph: **3**

### March 2026

The AS-level graph for this period contains 15 autonomous systems connected by 17 observed edges, built from 8,932 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 88 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 17 | 8,932 |
| AS-city | 88 | 123 | 13,575 |
- IXP nodes in AS-city graph: **4**

### April 2026

The AS-level graph for this period contains 12 autonomous systems connected by 12 observed edges, built from 7,378 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 39 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 12 | 12 | 7,378 |
| AS-city | 39 | 54 | 11,190 |
- IXP nodes in AS-city graph: **3**

### May 2026

The AS-level graph for this period contains 11 autonomous systems connected by 12 observed edges, built from 5,672 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 40 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 12 | 5,672 |
| AS-city | 40 | 60 | 8,357 |
- IXP nodes in AS-city graph: **3**

### June 2026

The AS-level graph for this period contains 7 autonomous systems connected by 8 observed edges, built from 8,009 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 36 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 7 | 8 | 8,009 |
| AS-city | 36 | 55 | 11,743 |
- IXP nodes in AS-city graph: **3**

### July 2026

The AS-level graph for this period contains 17 autonomous systems connected by 20 observed edges, built from 9,611 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 80 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 20 | 9,611 |
| AS-city | 80 | 142 | 13,833 |
- IXP nodes in AS-city graph: **4**

### August 2026

The AS-level graph for this period contains 24 autonomous systems connected by 29 observed edges, built from 9,532 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 85 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 29 | 9,532 |
| AS-city | 85 | 118 | 9,534 |
- IXP nodes in AS-city graph: **5**

### September 2026

The AS-level graph for this period contains 31 autonomous systems connected by 43 observed edges, built from 10,179 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 110 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 43 | 10,179 |
| AS-city | 110 | 154 | 12,325 |
- IXP nodes in AS-city graph: **5**

### October 2026

The AS-level graph for this period contains 22 autonomous systems connected by 24 observed edges, built from 10,150 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 91 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 22 | 24 | 10,150 |
| AS-city | 91 | 136 | 14,787 |
- IXP nodes in AS-city graph: **4**

### November 2026

The AS-level graph for this period contains 26 autonomous systems connected by 39 observed edges, built from 17,710 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 96 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 39 | 17,710 |
| AS-city | 96 | 134 | 17,712 |
- IXP nodes in AS-city graph: **5**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **9.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 12,121 km (median 6,363 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.0 / 9.0 | 9.0 / 9.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 12121.0 / 6362.8 | 12121.0 / 6362.8 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **9.0 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 11,627 km (median 6,363 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.0 / 9.0 | 9.0 / 9.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 11626.9 / 6362.6 | 11626.9 / 6362.6 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 12,327 km (median 6,363 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 9.0 | 9.1 / 9.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 12327.4 / 6363.3 | 12327.4 / 6363.3 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **9.1 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 13,062 km (median 6,386 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.1 / 9.0 | 9.1 / 9.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 13061.7 / 6385.9 | 13061.7 / 6385.9 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 9,199 km (median 6,385 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 8.0 | 8.2 / 8.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 9198.7 / 6384.6 | 9198.7 / 6384.6 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,670 km (median 5,590 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5669.6 / 5590.2 | 5669.6 / 5590.2 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,599 km (median 5,590 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 8.0 | 7.7 / 8.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5598.9 / 5589.8 | 5598.9 / 5589.8 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,623 km (median 5,583 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 8.0 | 7.7 / 8.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5623.3 / 5583.2 | 5623.3 / 5583.2 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **5.0 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 5,578 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.0 / 5.0 | 5.0 / 5.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 5578.4 / 5522.2 | 5578.4 / 5522.2 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **4.7 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,530 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.7 / 5.0 | 4.7 / 5.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5529.9 / 5522.2 | 5529.9 / 5522.2 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **4.9 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 5,837 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.9 / 5.0 | 4.9 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 5836.8 / 5522.2 | 5836.8 / 5522.2 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,592 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.1 / 5.0 | 5.1 / 5.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5591.6 / 5522.2 | 5591.6 / 5522.2 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.2 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,837 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.2 / 5.0 | 5.2 / 5.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5837.0 / 5522.2 | 5837.0 / 5522.2 |
| **Countries Traversed** | 2.4 / 3.0 | 2.4 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **5.2 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 6,194 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.2 / 5.0 | 5.2 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 6193.9 / 5522.2 | 6193.9 / 5522.2 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 6,239 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 5.0 | 5.3 / 5.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 6239.4 / 5522.2 | 6239.4 / 5522.2 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 6,387 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 5.0 | 5.3 / 5.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 6387.1 / 5522.2 | 6387.1 / 5522.2 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 6,576 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 5.0 | 5.5 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 6576.2 / 5522.2 | 6576.2 / 5522.2 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 6,061 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.7 / 5.0 | 5.7 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 6061.3 / 5522.2 | 6061.3 / 5522.2 |
| **Countries Traversed** | 2.6 / 3.0 | 2.6 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 6,270 km (median 5,522 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.7 / 5.0 | 5.7 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 6270.1 / 5522.2 | 6270.1 / 5522.2 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 5,902 km (median 5,530 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 6.0 | 6.8 / 6.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 5902.0 / 5529.9 | 5902.0 / 5529.9 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **6.1 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 6,481 km (median 5,527 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.1 / 6.0 | 6.1 / 6.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 6481.1 / 5526.8 | 6481.1 / 5526.8 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 7,060 km (median 5,528 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.7 / 5.0 | 5.7 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 7060.1 / 5528.4 | 7060.1 / 5528.4 |
| **Countries Traversed** | 2.7 / 3.0 | 2.7 / 3.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 5,627 km (median 5,529 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 6.0 | 6.7 / 6.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 5627.1 / 5528.6 | 5627.1 / 5528.6 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

With a crossing rate of $f_{\text{IXP}} = 4,368 / 6,343 = 68.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 68.9% of tests cross at least one IXP (4,368 / 6,343)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 69.1% | 0.69 | 6,003 |
| hnd02 | 100.0% | 1.00 | 18 |
| kix02 | 61.5% | 0.62 | 65 |
| sin01 | 0.0% | 0.00 | 6 |
| wlg02 (Wellington) | 63.7% | 0.64 | 251 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 40 | [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 2,943 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 25 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (100.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 733 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 27 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | 41.9% | 43 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (41.9%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 23.0% | 2,526 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (23.0%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 4,258 | AU | akl01, wlg02 |
| [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) | 40 | JP | kix02 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 27 | AU | akl01 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 25 | NZ | akl01 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 18 | JP | hnd02 |

### February 2025

A crossing rate this high ($f_{\text{IXP}} = 18,097 / 25,527 = 70.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 70.9% of tests cross at least one IXP (18,097 / 25,527)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 70.8% | 0.71 | 23,776 |
| hnd02 | 100.0% | 1.00 | 107 |
| kix02 | 55.9% | 0.56 | 102 |
| mel02 | 0.0% | 0.00 | 12 |
| slc02 | 0.0% | 0.00 | 50 |
| syd03 | 99.2% | 0.99 | 262 |
| syd08 | 0.0% | 0.00 | 40 |
| wlg02 (Wellington) | 71.0% | 0.71 | 1,178 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 57 | [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) (100.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,787 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 81 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 10,752 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **91.6%** | 641 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (51.0%), [EdgeIX - Sydney: Main](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney%3A%20Main) (40.6%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **70.4%** | 152 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (70.4%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 27.3% | 10,007 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (27.3%) |
| [AS19648](https://asrank.caida.org/asns/19648) | THE CHURCH OF JESUS CHRIST OF LATT. | 0.0% | 50 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 17,265 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 327 | NZ | akl01 |
| [EdgeIX - Sydney: Main](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney%3A%20Main) | 260 | AU | syd03 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 107 | JP | hnd02 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 81 | AU | akl01 |
| [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) | 57 | JP | kix02 |

### March 2025

With a crossing rate of $f_{\text{IXP}} = 25,319 / 38,123 = 66.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 66.4% of tests cross at least one IXP (25,319 / 38,123)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 67.0% | 0.67 | 35,811 |
| del02 | 0.0% | 0.00 | 112 |
| del04 | 0.0% | 0.00 | 24 |
| hnd02 | 100.0% | 1.00 | 153 |
| kix02 | 7.9% | 0.08 | 114 |
| slc02 | 0.0% | 0.00 | 185 |
| syd03 | 95.3% | 0.95 | 107 |
| syd08 | 0.0% | 0.00 | 15 |
| wlg02 (Wellington) | 65.7% | 0.66 | 1,602 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2527](https://asrank.caida.org/asns/2527) | So-net Entertainment Corporation | **100.0%** | 9 | [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (100.0%) |
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 9 | [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 14,851 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS17506](https://asrank.caida.org/asns/17506) | UCOM Corp. | **100.0%** | 21 | [Equinix Tokyo](https://www.peeringdb.com/search?q=Equinix%20Tokyo) (100.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 5,955 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 256 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **96.4%** | 550 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (77.8%), [EdgeIX - Sydney: Main](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney%3A%20Main) (12.5%), [MegaIX Melbourne: MegaIX](https://www.peeringdb.com/search?q=MegaIX%20Melbourne%3A%20MegaIX) (6.0%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **53.9%** | 228 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (53.9%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 22.4% | 15,923 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (22.4%) |
| [AS19648](https://asrank.caida.org/asns/19648) | THE CHURCH OF JESUS CHRIST OF LATT. | 0.0% | 185 | -- |
| [AS24560](https://asrank.caida.org/asns/24560) | Bharti Airtel Ltd., Telemedia Serv. | 0.0% | 136 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 24,371 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 428 | NZ | akl01 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 256 | AU | akl01 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 123 | JP | hnd02 |
| [EdgeIX - Sydney: Main](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney%3A%20Main) | 69 | AU | syd03 |
| [MegaIX Melbourne: MegaIX](https://www.peeringdb.com/search?q=MegaIX%20Melbourne%3A%20MegaIX) | 33 | AU | syd03 |
| [Equinix Tokyo](https://www.peeringdb.com/search?q=Equinix%20Tokyo) | 21 | JP | hnd02 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 9 | JP | hnd02 |
| [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) | 9 | JP | kix02 |

### April 2025

With a crossing rate of $f_{\text{IXP}} = 22,434 / 33,450 = 67.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 67.1% of tests cross at least one IXP (22,434 / 33,450)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 67.1% | 0.67 | 31,552 |
| hnd02 | 100.0% | 1.00 | 240 |
| hnd07 | 100.0% | 1.00 | 7 |
| icn02 | 100.0% | 1.00 | 6 |
| kix02 | 35.6% | 0.36 | 118 |
| syd54825 | 100.0% | 1.00 | 13 |
| wlg02 (Wellington) | 63.9% | 0.64 | 1,514 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 119 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (58.8%), [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) (40.3%), [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (0.8%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 12,050 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 106 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 135 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (91.1%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (8.9%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 6,351 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS133480](https://asrank.caida.org/asns/133480) | Intergrid Group Pty Ltd | **100.0%** | 55 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (98.2%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (1.8%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 467 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **69.8%** | 252 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (69.8%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 21.4% | 13,915 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (21.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 21,389 | AU | akl01, syd54825, wlg02 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 573 | AU | akl01 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 177 | JP | hnd02, hnd07 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 177 | NZ | akl01, wlg02 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 70 | JP | hnd02, hnd07 |
| [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) | 48 | JP | icn02, kix02 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 25,900 / 41,444 = 62.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 62.5% of tests cross at least one IXP (25,900 / 41,444)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 62.6% | 0.63 | 39,627 |
| hnd02 | 100.0% | 1.00 | 52 |
| hnd07 | 22.2% | 0.22 | 9 |
| kix02 | 75.0% | 0.75 | 16 |
| syd03 | 0.0% | 0.00 | 11 |
| syd54825 | 0.0% | 0.00 | 6 |
| wlg02 (Wellington) | 59.5% | 0.59 | 1,723 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 24 | [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) (50.0%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (45.8%), [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (4.2%) |
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 164 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1,068 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (96.0%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 8,922 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 126 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.9%** | 14,448 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.9%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **79.2%** | 53 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (79.2%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 6.7% | 16,622 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (6.7%) |
| [AS133612](https://asrank.caida.org/asns/133612) | Vodafone Australia Pty. | 0.0% | 17 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 24,476 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 1,025 | NZ | akl01 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 290 | AU | akl01 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 43 | JP | hnd02, hnd07 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 43 | NZ | wlg02 |
| [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) | 12 | JP | kix02 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 11 | JP | hnd02, hnd07 |

### June 2025

With a crossing rate of $f_{\text{IXP}} = 32,713 / 52,112 = 62.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 62.8% of tests cross at least one IXP (32,713 / 52,112)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 62.8% | 0.63 | 49,806 |
| hnd02 | 100.0% | 1.00 | 27 |
| kix02 | 100.0% | 1.00 | 6 |
| wlg02 (Wellington) | 62.4% | 0.62 | 2,273 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 28 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (78.6%), [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) (21.4%) |
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 195 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 2,249 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (96.7%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (3.3%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 11,668 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 778 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (62.5%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (37.5%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **100.0%** | 5 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 17,640 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 0.8% | 19,549 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 29,750 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 2,175 | NZ | akl01 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 681 | AU | akl01, wlg02 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 74 | NZ | wlg02 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 22 | JP | hnd02 |
| [JPNAP Osaka](https://www.peeringdb.com/search?q=JPNAP%20Osaka) | 6 | JP | kix02 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 5 | JP | hnd02 |

### July 2025

With a crossing rate of $f_{\text{IXP}} = 30,316 / 47,872 = 63.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 63.3% of tests cross at least one IXP (30,316 / 47,872)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 63.5% | 0.64 | 45,658 |
| hnd02 | 100.0% | 1.00 | 47 |
| hnd07 | 12.5% | 0.12 | 8 |
| kix02 | 0.0% | 0.00 | 4 |
| wlg02 (Wellington) | 58.4% | 0.58 | 2,155 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) | Research Organization of Informati. | **100.0%** | 17 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (100.0%) |
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 210 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (61.4%), [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (38.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 2,250 | [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) (68.8%), [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (26.3%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.9%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 10,940 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 577 | [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) (73.3%), [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (26.7%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 16,236 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **73.8%** | 42 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (73.8%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 0.3% | 17,600 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 27,231 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ): AKL-IX](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29%3A%20AKL-IX) | 1,547 | NZ | akl01 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 592 | NZ | akl01 |
| [NSW-IX: NSW-IX](https://www.peeringdb.com/search?q=NSW-IX%3A%20NSW-IX) | 552 | AU | akl01, wlg02 |
| [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) | 235 | AU | akl01, wlg02 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 111 | NZ | wlg02 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 31 | JP | hnd02 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 17 | JP | hnd02, hnd07 |

### August 2025

With a crossing rate of $f_{\text{IXP}} = 9,623 / 16,201 = 59.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 59.4% of tests cross at least one IXP (9,623 / 16,201)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 59.5% | 0.59 | 15,469 |
| hnd02 | 100.0% | 1.00 | 3 |
| wlg02 (Wellington) | 58.0% | 0.58 | 729 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 19 | [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 950 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (96.1%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (3.9%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,774 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 34 | [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (100.0%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | **100.0%** | 3 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 4,836 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | 0.1% | 6,585 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 8,617 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 913 | NZ | akl01 |
| [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) | 53 | AU | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 37 | NZ | wlg02 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 3 | JP | hnd02 |

### September 2025

A crossing rate this high ($f_{\text{IXP}} = 7,884 / 8,544 = 92.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 92.3% of tests cross at least one IXP (7,884 / 8,544)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 92.1% | 0.92 | 8,177 |
| syd15830 | 0.0% | 0.00 | 1 |
| wlg02 (Wellington) | 95.9% | 0.96 | 366 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 527 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (97.2%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (2.8%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 951 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **98.4%** | 2,936 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (98.4%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **85.2%** | 4,129 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (85.2%) |
| [AS4804](https://asrank.caida.org/asns/4804) | Microplex PTY LTD | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 7,357 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 512 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 15 | NZ | wlg02 |

### October 2025

A crossing rate this high ($f_{\text{IXP}} = 11,013 / 11,092 = 99.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.3% of tests cross at least one IXP (11,013 / 11,092)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.5% | 0.99 | 10,500 |
| hnd02 | 100.0% | 1.00 | 2 |
| hnd396982 | 0.0% | 0.00 | 25 |
| hnd63770 | 100.0% | 1.00 | 1 |
| wlg02 (Wellington) | 99.8% | 1.00 | 564 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 749 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (94.5%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (5.5%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 1,365 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 4,809 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 47 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **98.7%** | 4,094 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (98.7%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | 10.7% | 28 | [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) (7.1%), [Equinix Tokyo](https://www.peeringdb.com/search?q=Equinix%20Tokyo) (3.6%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 10,261 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 708 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 41 | NZ | akl01, wlg02 |
| [JPIX TOKYO](https://www.peeringdb.com/search?q=JPIX%20TOKYO) | 2 | JP | hnd02 |
| [Equinix Tokyo](https://www.peeringdb.com/search?q=Equinix%20Tokyo) | 1 | JP | hnd63770 |

### November 2025

A crossing rate this high ($f_{\text{IXP}} = 9,828 / 10,142 = 96.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 96.9% of tests cross at least one IXP (9,828 / 10,142)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 96.9% | 0.97 | 9,625 |
| hnd396982 | 0.0% | 0.00 | 8 |
| lhe152605 | 0.0% | 0.00 | 3 |
| wlg02 (Wellington) | 98.2% | 0.98 | 506 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 874 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (95.4%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.6%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **98.8%** | 1,176 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (98.2%), [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (0.6%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **97.3%** | 4,718 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (97.3%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **95.2%** | 3,363 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (95.1%), [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (0.1%) |
| [AS8193](https://asrank.caida.org/asns/8193) | Uzbektelekom Joint Stock Company | 0.0% | 3 | -- |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | 0.0% | 8 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 8,943 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 834 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 40 | NZ | wlg02 |
| [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) | 11 | AU | akl01 |

### December 2025

A crossing rate this high ($f_{\text{IXP}} = 6,437 / 6,613 = 97.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 97.3% of tests cross at least one IXP (6,437 / 6,613)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.8% | 1.00 | 6,096 |
| syd03 | 42.2% | 0.42 | 90 |
| syd08 | 0.0% | 0.00 | 1 |
| syd15830 | 56.5% | 0.57 | 69 |
| syd396982 | 0.0% | 0.00 | 76 |
| wlg02 (Wellington) | 98.9% | 0.99 | 281 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 378 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (97.4%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (2.6%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **99.9%** | 1,438 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.8%), [MegaIX Sydney](https://www.peeringdb.com/search?q=MegaIX%20Sydney) (0.1%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **99.8%** | 2,680 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.8%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.5%** | 1,881 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.5%) |
| [AS4764](https://asrank.caida.org/asns/4764) | Aussie Broadband | **71.4%** | 14 | [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (50.0%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (21.4%) |
| [AS38195](https://asrank.caida.org/asns/38195) | Superloop | **53.0%** | 115 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (53.0%) |
| [AS9443](https://asrank.caida.org/asns/9443) | Primus Telecommunications | 27.3% | 22 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (27.3%) |
| [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | 0.0% | 85 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 6,051 | AU | akl01, syd03, syd15830, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 368 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 10 | NZ | wlg02 |
| [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) | 7 | AU | syd03 |
| [MegaIX Sydney](https://www.peeringdb.com/search?q=MegaIX%20Sydney) | 1 | AU | akl01 |

### January 2026

A crossing rate this high ($f_{\text{IXP}} = 8,934 / 9,848 = 90.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 90.7% of tests cross at least one IXP (8,934 / 9,848)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 100.0% | 1.00 | 8,029 |
| hnd396982 | 0.0% | 0.00 | 1 |
| hnd63770 | 100.0% | 1.00 | 1 |
| lhe152605 | 100.0% | 1.00 | 1 |
| syd03 | 0.0% | 0.00 | 465 |
| syd08 | 0.0% | 0.00 | 16 |
| syd15830 | 100.0% | 1.00 | 472 |
| syd396982 | 0.0% | 0.00 | 430 |
| wlg02 (Wellington) | 100.0% | 1.00 | 433 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 463 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (96.1%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (3.0%), [CHC-IX (Christchurch NZ)](https://www.peeringdb.com/search?q=CHC-IX%20%28Christchurch%20NZ%29) (0.9%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 2,197 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 2,796 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS49273](https://asrank.caida.org/asns/49273) | Foreign Enterprise COSCOM Liabilit. | **100.0%** | 1 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.9%** | 2,614 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.9%) |
| [AS9443](https://asrank.caida.org/asns/9443) | Primus Telecommunications | 50.0% | 12 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (50.0%) |
| [AS138384](https://asrank.caida.org/asns/138384) | Rakuten Mobile, Inc. | 50.0% | 2 | [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (50.0%) |
| [AS16509](https://asrank.caida.org/asns/16509) | Amazon.com, Inc. | 48.7% | 1,762 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (26.4%), [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (22.2%) |
| [AS38195](https://asrank.caida.org/asns/38195) | Superloop | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 8,077 | AU | akl01, syd15830, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 837 | NZ | akl01, wlg02 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 14 | NZ | wlg02 |
| [CHC-IX (Christchurch NZ)](https://www.peeringdb.com/search?q=CHC-IX%20%28Christchurch%20NZ%29) | 4 | NZ | wlg02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | lhe152605 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 1 | JP | hnd63770 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 12,978 / 12,984 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (12,978 / 12,984)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 100.0% | 1.00 | 12,377 |
| lhe152605 | 0.0% | 0.00 | 2 |
| wlg02 (Wellington) | 100.0% | 1.00 | 605 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1,084 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (94.9%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (5.1%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,242 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 4,681 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.9%** | 3,975 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.9%) |
| [AS49273](https://asrank.caida.org/asns/49273) | Foreign Enterprise COSCOM Liabilit. | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 11,894 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,029 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 55 | NZ | wlg02 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 13,573 / 13,577 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (13,573 / 13,577)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 100.0% | 1.00 | 13,119 |
| mel02 | 0.0% | 0.00 | 2 |
| wlg02 (Wellington) | 100.0% | 1.00 | 456 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 21 | [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1,178 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (99.6%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (0.4%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,326 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45179](https://asrank.caida.org/asns/45179) | SiteTech Solutions Limited | **100.0%** | 3 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 4,643 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 18 | [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 4,386 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 12,353 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,176 | NZ | akl01 |
| [NSW-IX](https://www.peeringdb.com/search?q=NSW-IX) | 39 | AU | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 5 | NZ | wlg02 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 11,189 / 11,191 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (11,189 / 11,191)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 100.0% | 1.00 | 10,841 |
| lhe152605 | 0.0% | 0.00 | 1 |
| mel02 | 0.0% | 0.00 | 1 |
| wlg02 (Wellington) | 100.0% | 1.00 | 348 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 3,593 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1,089 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (99.3%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (0.7%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 2,695 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 3,812 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | 0.0% | 1 | -- |
| [AS49273](https://asrank.caida.org/asns/49273) | Foreign Enterprise COSCOM Liabilit. | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 10,100 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,081 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 8 | NZ | akl01, wlg02 |

### May 2026

A crossing rate this high ($f_{\text{IXP}} = 8,341 / 8,358 = 99.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.8% of tests cross at least one IXP (8,341 / 8,358)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.9% | 1.00 | 7,958 |
| oma396982 | 0.0% | 0.00 | 11 |
| wlg02 (Wellington) | 100.0% | 1.00 | 389 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 2,031 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 2,685 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 2,759 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **98.9%** | 877 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (94.5%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.3%) |
| [AS136921](https://asrank.caida.org/asns/136921) | Fiji National University | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 7,474 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 829 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 38 | NZ | wlg02 |

### June 2026

A crossing rate this high ($f_{\text{IXP}} = 11,743 / 11,743 = 100.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 100.0% of tests cross at least one IXP (11,743 / 11,743)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 100.0% | 1.00 | 11,120 |
| wlg02 (Wellington) | 100.0% | 1.00 | 623 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **100.0%** | 3,357 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1,377 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (94.7%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (5.3%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,275 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 3,734 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 10,366 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,304 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 73 | NZ | wlg02 |

### July 2026

A crossing rate this high ($f_{\text{IXP}} = 13,808 / 13,833 = 99.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.8% of tests cross at least one IXP (13,808 / 13,833)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.9% | 1.00 | 13,184 |
| syd03 | 100.0% | 1.00 | 12 |
| syd15830 | 100.0% | 1.00 | 6 |
| syd396982 | 0.0% | 0.00 | 7 |
| wlg02 (Wellington) | 99.8% | 1.00 | 624 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 1,752 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (94.4%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.9%), [MegaIX Auckland](https://www.peeringdb.com/search?q=MegaIX%20Auckland) (0.7%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,757 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 4,222 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.6%** | 4,077 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.6%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **72.0%** | 25 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (72.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 12,056 | AU | akl01, syd03, syd15830, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,654 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 85 | NZ | wlg02 |
| [MegaIX Auckland](https://www.peeringdb.com/search?q=MegaIX%20Auckland) | 13 | NZ | akl01, wlg02 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 9,505 / 9,534 = 99.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.7% of tests cross at least one IXP (9,505 / 9,534)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.9% | 1.00 | 9,014 |
| lga04 | 0.0% | 0.00 | 3 |
| lga05 | 0.0% | 0.00 | 3 |
| lga06 | 0.0% | 0.00 | 6 |
| lga08 | 0.0% | 0.00 | 2 |
| mel03 | 0.0% | 0.00 | 7 |
| per01 | 0.0% | 0.00 | 1 |
| syd03 | 100.0% | 1.00 | 8 |
| syd15830 | 100.0% | 1.00 | 5 |
| wlg02 (Wellington) | 100.0% | 1.00 | 485 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 81 | [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) (100.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 2,758 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45179](https://asrank.caida.org/asns/45179) | SiteTech Solutions Limited | **100.0%** | 4 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 2,681 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 38 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (84.2%), [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) (15.8%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.5%** | 2,896 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.3%** | 1,069 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (93.6%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (5.4%), [EdgeIX - Sydney](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney) (0.2%) |
| [AS136921](https://asrank.caida.org/asns/136921) | Fiji National University | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 8,353 | AU | akl01, syd15830, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,005 | NZ | akl01 |
| [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) | 87 | AU | akl01, syd03 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 58 | NZ | wlg02 |
| [EdgeIX - Sydney](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney) | 2 | AU | syd03 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 12,207 / 12,335 = 99.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.0% of tests cross at least one IXP (12,207 / 12,335)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.9% | 1.00 | 11,599 |
| dfw02 | 0.0% | 0.00 | 4 |
| dfw03 | 0.0% | 0.00 | 1 |
| dfw08 | 0.0% | 0.00 | 3 |
| dfw15830 | 0.0% | 0.00 | 2 |
| dfw396982 | 0.0% | 0.00 | 5 |
| iad03 | 0.0% | 0.00 | 1 |
| iad04 | 0.0% | 0.00 | 1 |
| mel03 | 0.0% | 0.00 | 30 |
| oma03 | 0.0% | 0.00 | 1 |
| per01 | 0.0% | 0.00 | 1 |
| per02 | 100.0% | 1.00 | 1 |
| sin01 | 0.0% | 0.00 | 29 |
| sin04 | 0.0% | 0.00 | 1 |
| sin15830 | 0.0% | 0.00 | 27 |
| sin396982 | 0.0% | 0.00 | 15 |
| syd03 | 100.0% | 1.00 | 1 |
| wlg02 (Wellington) | 100.0% | 1.00 | 613 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 73 | [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) (100.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,322 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45179](https://asrank.caida.org/asns/45179) | SiteTech Solutions Limited | **100.0%** | 4 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 3,667 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS141470](https://asrank.caida.org/asns/141470) | ITC Services | **100.0%** | 7 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.5%** | 3,545 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **98.1%** | 1,604 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (91.9%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (6.1%), [EdgeIX - Perth](https://www.peeringdb.com/search?q=EdgeIX%20-%20Perth) (0.1%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | 32.1% | 106 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (32.1%) |
| [AS136921](https://asrank.caida.org/asns/136921) | Fiji National University | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 10,557 | AU | akl01, syd03, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,478 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 98 | NZ | akl01, wlg02 |
| [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) | 73 | AU | akl01, wlg02 |
| [EdgeIX - Perth](https://www.peeringdb.com/search?q=EdgeIX%20-%20Perth) | 1 | AU | per02 |

### October 2026

A crossing rate this high ($f_{\text{IXP}} = 14,757 / 14,795 = 99.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.7% of tests cross at least one IXP (14,757 / 14,795)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 100.0% | 1.00 | 13,993 |
| dfw396982 | 0.0% | 0.00 | 1 |
| fra03 | 0.0% | 0.00 | 6 |
| fra04 | 0.0% | 0.00 | 4 |
| fra15830 | 0.0% | 0.00 | 4 |
| fra174 | 0.0% | 0.00 | 10 |
| fra396982 | 0.0% | 0.00 | 7 |
| wlg02 (Wellington) | 100.0% | 1.00 | 770 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 72 | [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 2,055 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (96.0%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 3,562 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 4,768 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 160 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.2%** | 4,172 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.2%) |
| [AS24390](https://asrank.caida.org/asns/24390) | University of the South Pacific | 0.0% | 2 | -- |
| [AS136921](https://asrank.caida.org/asns/136921) | Fiji National University | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 12,630 | AU | akl01, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 1,973 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 82 | NZ | wlg02 |
| [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) | 72 | AU | akl01, wlg02 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 17,670 / 17,718 = 99.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 99.7% of tests cross at least one IXP (17,670 / 17,718)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| akl01 (Auckland) | 99.9% | 1.00 | 16,779 |
| dfw02 | 0.0% | 0.00 | 6 |
| dfw03 | 0.0% | 0.00 | 5 |
| dfw08 | 0.0% | 0.00 | 2 |
| dfw13 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 3 |
| dfw396982 | 0.0% | 0.00 | 5 |
| mel03 | 0.0% | 0.00 | 3 |
| ord02 | 0.0% | 0.00 | 1 |
| ord03 | 0.0% | 0.00 | 1 |
| syd03 | 100.0% | 1.00 | 4 |
| syd15830 | 85.7% | 0.86 | 7 |
| wlg02 (Wellington) | 99.9% | 1.00 | 901 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9241](https://asrank.caida.org/asns/9241) | Fiji International Telecomunicatio. | **100.0%** | 73 | [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) (100.0%) |
| [AS38442](https://asrank.caida.org/asns/38442) | Vodafone Fiji Limited | **100.0%** | 4,352 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS45179](https://asrank.caida.org/asns/45179) | SiteTech Solutions Limited | **100.0%** | 2 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (100.0%) |
| [AS45355](https://asrank.caida.org/asns/45355) | Digicel Pacific Ltd | **100.0%** | 5,036 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS135409](https://asrank.caida.org/asns/135409) | Kacific Broadband Satellites Pte L. | **100.0%** | 277 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.8%** | 2,967 | [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) (95.0%), [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) (4.8%), [EdgeIX - Sydney](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney) (0.0%) |
| [AS4638](https://asrank.caida.org/asns/4638) | Telecom Fiji Limited | **99.2%** | 5,009 | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (99.2%) |
| [AS24390](https://asrank.caida.org/asns/24390) | University of the South Pacific | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 14,635 | AU | akl01, syd03, syd15830, wlg02 |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 2,820 | NZ | akl01 |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 141 | NZ | wlg02 |
| [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) | 73 | AU | akl01, wlg02 |
| [EdgeIX - Sydney](https://www.peeringdb.com/search?q=EdgeIX%20-%20Sydney) | 1 | AU | syd03 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 84.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 84.5% **DOMINANT** | 5,360 |
| US | 30.6% | 1,944 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 32.5% | 2,061 |
| HK | 30.6% | 1,944 |
| AU | 10.0% | 634 |

### February 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 84.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 84.0% **DOMINANT** | 21,446 |
| US | 28.3% | 7,227 |
| SG | 0.2% | 52 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 31.5% | 8,042 |
| HK | 28.5% | 7,279 |
| AU | 12.5% | 3,188 |

### March 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 82.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 82.4% **DOMINANT** | 31,421 |
| US | 31.3% | 11,914 |
| SG | 1.2% | 444 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 34.7% | 13,227 |
| HK | 32.4% | 12,358 |
| AU | 12.3% | 4,693 |

### April 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 82.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 82.8% **DOMINANT** | 27,708 |
| US | 32.8% | 10,955 |
| ZA | 2.5% | 845 |
| JP | 0.0% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 34.9% | 11,689 |
| HK | 32.7% | 10,935 |
| AU | 10.8% | 3,619 |
| NL | 0.0% | 6 |
| JP | 0.0% | 6 |

### May 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 94.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 94.7% **DOMINANT** | 39,257 |
| US | 10.9% | 4,502 |
| ZA | 3.8% | 1,560 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 13.8% | 5,732 |
| HK | 10.9% | 4,508 |
| AU | 5.6% | 2,322 |
| NL | 0.0% | 6 |

### June 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 99.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.9% **DOMINANT** | 52,071 |
| US | 0.1% | 44 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 6.1% | 3,183 |
| US | 5.3% | 2,779 |
| HK | 0.1% | 44 |

### July 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 99.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.9% **DOMINANT** | 47,813 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 6.0% | 2,885 |
| US | 5.9% | 2,841 |

### August 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 16,198 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 6.1% | 993 |
| US | 6.1% | 984 |

### September 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 8,543 |
| NL | 0.0% | 1 |
| GB | 0.0% | 1 |
| US | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 6.7% | 572 |
| AU | 6.2% | 529 |
| NL | 0.0% | 1 |
| HK | 0.0% | 1 |

### October 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 99.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.7% **DOMINANT** | 11,064 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 7.4% | 824 |
| AU | 7.2% | 796 |

### November 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 99.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.4% **DOMINANT** | 10,080 |
| US | 1.4% | 144 |
| UZ | 0.0% | 3 |
| RU | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 11.7% | 1,185 |
| AU | 8.6% | 875 |
| HK | 1.4% | 144 |
| UZ | 0.0% | 3 |
| RU | 0.0% | 3 |

### December 2025

By IP geolocation, **AU** is the dominant transit country, appearing in 96.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 96.4% **DOMINANT** | 6,372 |
| NL | 0.4% | 26 |
| GB | 0.4% | 26 |
| US | 0.1% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 7.1% | 469 |
| AU | 5.7% | 378 |
| NL | 1.0% | 69 |
| HK | 0.1% | 6 |

### January 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 85.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 85.9% **DOMINANT** | 8,462 |
| US | 4.8% | 474 |
| UZ | 0.0% | 1 |
| RU | 0.0% | 1 |
| DE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 18.0% | 1,768 |
| NL | 4.8% | 472 |
| AU | 4.7% | 463 |
| UZ | 0.0% | 1 |
| RU | 0.0% | 1 |

### February 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 12,982 |
| US | 2.8% | 362 |
| UZ | 0.0% | 2 |
| KZ | 0.0% | 1 |
| RU | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 8.3% | 1,084 |
| US | 8.2% | 1,064 |
| UZ | 0.0% | 2 |
| RU | 0.0% | 2 |
| KZ | 0.0% | 1 |

### March 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 13,572 |
| US | 3.1% | 419 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 8.8% | 1,196 |
| US | 8.8% | 1,195 |

### April 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 11,189 |
| US | 3.8% | 425 |
| UZ | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 9.7% | 1,089 |
| US | 9.7% | 1,087 |
| UZ | 0.0% | 1 |
| RU | 0.0% | 1 |

### May 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 8,358 |
| US | 4.7% | 396 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 10.4% | 873 |
| US | 10.3% | 858 |

### June 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 11,743 |
| US | 1.5% | 179 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 11.7% | 1,377 |
| US | 11.0% | 1,289 |

### July 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 99.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.8% **DOMINANT** | 13,808 |
| US | 2.0% | 281 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 12.7% | 1,752 |
| US | 11.3% | 1,565 |
| NL | 0.0% | 6 |

### August 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 99.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.7% **DOMINANT** | 9,509 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 39.6% | 3,774 |
| US | 10.9% | 1,043 |
| NL | 0.1% | 5 |

### September 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 99.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.7% **DOMINANT** | 12,298 |
| US | 2.2% | 274 |
| NL | 0.1% | 18 |
| GB | 0.1% | 18 |
| SG | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 26.0% | 3,211 |
| US | 12.8% | 1,584 |
| NL | 0.2% | 28 |
| SE | 0.1% | 7 |
| SG | 0.0% | 1 |

### October 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 100.0% **DOMINANT** | 14,795 |
| US | 5.9% | 869 |
| DE | 0.4% | 66 |
| NL | 0.2% | 24 |
| CA | 0.2% | 24 |
| NZ | 0.1% | 18 |
| GB | 0.1% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 16.0% | 2,362 |
| US | 12.2% | 1,807 |
| HK | 1.8% | 272 |
| EU | 0.0% | 6 |
| SG | 0.0% | 6 |
| NL | 0.0% | 4 |

### November 2026

By IP geolocation, **AU** is the dominant transit country, appearing in 99.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 99.9% **DOMINANT** | 17,702 |
| NZ | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AU | 46.7% | 8,272 |
| US | 16.2% | 2,869 |
| SG | 1.5% | 263 |
| NL | 0.1% | 10 |
| SE | 0.0% | 2 |
| HK | 0.0% | 1 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from FJ is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

6,343 of 6,343 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 67.9% | 4,310 |
| `FJ -> AU -> US -> NZ` | 16.6% | 1,050 |
| `FJ -> US -> NZ` | 14.1% | 894 |
| `FJ -> JP` | 1.3% | 83 |
| `FJ -> SG` | 0.1% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 84.5% | 5,360 |
| AU → NZ | 67.9% | 4,310 |
| US → NZ | 30.6% | 1,944 |
| AU → US | 16.6% | 1,050 |
| FJ → US | 14.1% | 894 |
| FJ → JP | 1.3% | 83 |
| FJ → SG | 0.1% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 6,254 | 2 | AU (69%) | -- |
| AU | 5,360 | 1 | FJ (100%) *(first hop)* | -- |
| US | 1,944 | 2 | AU (54%) | -- |
| JP | 83 | 1 | FJ (100%) *(first hop)* | -- |
| SG | 6 | 1 | FJ (100%) *(first hop)* | -- |


### February 2025

25,527 of 25,527 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 69.2% | 17,675 |
| `FJ -> AU -> US -> NZ` | 14.6% | 3,719 |
| `FJ -> US -> NZ` | 13.7% | 3,508 |
| `FJ -> AU` | 1.2% | 314 |
| `FJ -> JP` | 0.8% | 209 |
| `FJ -> AU -> SG -> NZ` | 0.2% | 52 |
| `FJ -> US` | 0.2% | 50 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 85.2% | 21,760 |
| AU → NZ | 69.2% | 17,675 |
| US → NZ | 28.3% | 7,227 |
| AU → US | 14.6% | 3,719 |
| FJ → US | 13.9% | 3,558 |
| FJ → JP | 0.8% | 209 |
| AU → SG | 0.2% | 52 |
| SG → NZ | 0.2% | 52 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 24,954 | 3 | AU (71%) | -- |
| AU | 21,760 | 1 | FJ (100%) *(first hop)* | -- |
| US | 7,277 | 2 | AU (51%) | -- |
| JP | 209 | 1 | FJ (100%) *(first hop)* | -- |
| SG | 52 | 1 | AU (100%) **gated** | AU |

Gated relationships found: **SG** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

38,123 of 38,123 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 65.7% | 25,055 |
| `FJ -> US -> NZ` | 15.7% | 5,992 |
| `FJ -> AU -> US -> NZ` | 15.5% | 5,922 |
| `FJ -> AU -> SG -> NZ` | 1.2% | 444 |
| `FJ -> JP` | 0.7% | 267 |
| `FJ -> US` | 0.5% | 185 |
| `FJ -> IN` | 0.4% | 136 |
| `FJ -> AU` | 0.3% | 122 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 82.7% | 31,543 |
| AU → NZ | 65.7% | 25,055 |
| US → NZ | 31.3% | 11,914 |
| FJ → US | 16.2% | 6,177 |
| AU → US | 15.5% | 5,922 |
| AU → SG | 1.2% | 444 |
| SG → NZ | 1.2% | 444 |
| FJ → JP | 0.7% | 267 |
| FJ → IN | 0.4% | 136 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 37,413 | 3 | AU (67%) | -- |
| AU | 31,543 | 1 | FJ (100%) *(first hop)* | -- |
| US | 12,099 | 2 | FJ (51%) *(first hop)* | -- |
| SG | 444 | 1 | AU (100%) **gated** | AU |
| JP | 267 | 1 | FJ (100%) *(first hop)* | -- |
| IN | 136 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **SG** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

33,450 of 33,450 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 64.4% | 21,550 |
| `FJ -> AU -> US -> NZ` | 16.3% | 5,465 |
| `FJ -> US -> NZ` | 15.4% | 5,137 |
| `FJ -> AU -> ZA -> NZ` | 1.5% | 507 |
| `FJ -> JP` | 1.1% | 365 |
| `FJ -> AU -> US -> ZA -> NZ` | 0.5% | 171 |
| `FJ -> US -> ZA -> NZ` | 0.5% | 167 |
| `FJ -> NZ` | 0.2% | 54 |
| `FJ -> US -> AU -> NZ` | 0.0% | 15 |
| `FJ -> AU` | 0.0% | 13 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 82.8% | 27,706 |
| AU → NZ | 64.5% | 21,565 |
| US → NZ | 31.7% | 10,602 |
| AU → US | 16.8% | 5,636 |
| FJ → US | 15.9% | 5,319 |
| ZA → NZ | 2.5% | 845 |
| AU → ZA | 1.5% | 507 |
| FJ → JP | 1.1% | 371 |
| US → ZA | 1.0% | 338 |
| FJ → NZ | 0.2% | 54 |
| US → AU | 0.0% | 15 |
| JP → KR | 0.0% | 6 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 33,066 | 4 | AU (65%) | -- |
| AU | 27,721 | 2 | FJ (100%) *(first hop)* | -- |
| US | 10,955 | 2 | AU (51%) | -- |
| ZA | 845 | 2 | AU (60%) | -- |
| JP | 371 | 1 | FJ (100%) *(first hop)* | -- |
| KR | 6 | 1 | JP (100%) **gated** | JP |

Gated relationships found: **KR** behind **JP** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

41,444 of 41,444 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 85.8% | 35,547 |
| `FJ -> AU -> US -> NZ` | 5.6% | 2,303 |
| `FJ -> US -> NZ` | 4.7% | 1,940 |
| `FJ -> AU -> ZA -> NZ` | 3.1% | 1,301 |
| `FJ -> US -> ZA -> NZ` | 0.4% | 153 |
| `FJ -> AU -> US -> ZA -> NZ` | 0.3% | 106 |
| `FJ -> JP` | 0.2% | 77 |
| `FJ -> AU` | 0.0% | 17 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 94.8% | 39,274 |
| AU → NZ | 85.8% | 35,547 |
| US → NZ | 10.2% | 4,243 |
| AU → US | 5.8% | 2,409 |
| FJ → US | 5.1% | 2,093 |
| ZA → NZ | 3.8% | 1,560 |
| AU → ZA | 3.1% | 1,301 |
| US → ZA | 0.6% | 259 |
| FJ → JP | 0.2% | 77 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 41,350 | 3 | AU (86%) **gated** | -- |
| AU | 39,274 | 1 | FJ (100%) *(first hop)* | -- |
| US | 4,502 | 2 | AU (54%) | -- |
| ZA | 1,560 | 2 | AU (83%) **gated** | -- |
| JP | 77 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (86%), **ZA** behind **AU** (83%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

52,112 of 52,112 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 99.9% | 52,035 |
| `FJ -> JP` | 0.1% | 33 |
| `FJ -> AU -> US -> NZ` | 0.0% | 20 |
| `FJ -> US -> AU -> NZ` | 0.0% | 16 |
| `FJ -> US -> NZ` | 0.0% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 99.9% | 52,055 |
| AU → NZ | 99.9% | 52,051 |
| FJ → JP | 0.1% | 33 |
| US → NZ | 0.1% | 28 |
| FJ → US | 0.0% | 24 |
| AU → US | 0.0% | 20 |
| US → AU | 0.0% | 16 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 52,079 | 2 | AU (100%) **gated** | -- |
| AU | 52,071 | 2 | FJ (100%) *(first hop)* | -- |
| US | 44 | 2 | FJ (55%) *(first hop)* | -- |
| JP | 33 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

47,872 of 47,872 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 99.9% | 47,813 |
| `FJ -> JP` | 0.1% | 59 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 99.9% | 47,813 |
| AU → NZ | 99.9% | 47,813 |
| FJ → JP | 0.1% | 59 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 47,813 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 47,813 | 1 | AU (100%) **gated** | AU |
| JP | 59 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

16,201 of 16,201 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 100.0% | 16,198 |
| `FJ -> JP` | 0.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 100.0% | 16,198 |
| AU → NZ | 100.0% | 16,198 |
| FJ → JP | 0.0% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 16,198 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 16,198 | 1 | AU (100%) **gated** | AU |
| JP | 3 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

8,544 of 8,544 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 100.0% | 8,542 |
| `FJ -> NL -> GB -> AU` | 0.0% | 1 |
| `FJ -> AU -> US -> NZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 100.0% | 8,543 |
| AU → NZ | 100.0% | 8,542 |
| FJ → NL | 0.0% | 1 |
| NL → GB | 0.0% | 1 |
| GB → AU | 0.0% | 1 |
| AU → US | 0.0% | 1 |
| US → NZ | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 8,544 | 2 | FJ (100%) *(first hop)* | -- |
| NZ | 8,543 | 2 | AU (100%) **gated** | AU |
| NL | 1 | 1 | FJ (100%) *(first hop)* | -- |
| GB | 1 | 1 | NL (100%) **gated** | NL |
| US | 1 | 1 | AU (100%) **gated** | AU |

Gated relationships found: **NZ** behind **AU** (100%), **GB** behind **NL** (100%), **US** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

11,092 of 11,092 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 99.7% | 11,064 |
| `FJ -> JP` | 0.3% | 28 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 99.7% | 11,064 |
| AU → NZ | 99.7% | 11,064 |
| FJ → JP | 0.3% | 28 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 11,064 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 11,064 | 1 | AU (100%) **gated** | AU |
| JP | 28 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

10,142 of 10,142 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 98.5% | 9,987 |
| `FJ -> AU -> US -> NZ` | 0.9% | 92 |
| `FJ -> US -> NZ` | 0.5% | 51 |
| `FJ -> JP` | 0.1% | 8 |
| `FJ -> UZ -> RU -> PK` | 0.0% | 2 |
| `FJ -> UZ -> PK` | 0.0% | 1 |
| `FJ -> US -> AU -> NZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 99.4% | 10,079 |
| AU → NZ | 98.5% | 9,988 |
| US → NZ | 1.4% | 143 |
| AU → US | 0.9% | 92 |
| FJ → US | 0.5% | 52 |
| FJ → JP | 0.1% | 8 |
| FJ → UZ | 0.0% | 3 |
| UZ → RU | 0.0% | 2 |
| RU → PK | 0.0% | 2 |
| UZ → PK | 0.0% | 1 |
| US → AU | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 10,131 | 2 | AU (99%) **gated** | -- |
| AU | 10,080 | 2 | FJ (100%) *(first hop)* | -- |
| US | 144 | 2 | AU (64%) | -- |
| JP | 8 | 1 | FJ (100%) *(first hop)* | -- |
| UZ | 3 | 1 | FJ (100%) *(first hop)* | -- |
| PK | 3 | 2 | RU (67%) | UZ |
| RU | 2 | 1 | UZ (100%) **gated** | UZ |

Gated relationships found: **NZ** behind **AU** (99%), **RU** behind **UZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

6,613 of 6,613 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 96.3% | 6,369 |
| `FJ -> AU` | 3.2% | 210 |
| `FJ -> NL -> GB -> AU` | 0.4% | 26 |
| `FJ -> US -> NZ` | 0.0% | 3 |
| `FJ -> AU -> US -> NZ` | 0.0% | 3 |
| `FJ -> NZ` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 99.5% | 6,582 |
| AU → NZ | 96.3% | 6,369 |
| FJ → NL | 0.4% | 26 |
| NL → GB | 0.4% | 26 |
| GB → AU | 0.4% | 26 |
| US → NZ | 0.1% | 6 |
| FJ → US | 0.0% | 3 |
| AU → US | 0.0% | 3 |
| FJ → NZ | 0.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 6,608 | 2 | FJ (100%) *(first hop)* | -- |
| NZ | 6,377 | 3 | AU (100%) **gated** | -- |
| NL | 26 | 1 | FJ (100%) *(first hop)* | -- |
| GB | 26 | 1 | NL (100%) **gated** | NL |
| US | 6 | 2 | FJ (50%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%), **GB** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

9,848 of 9,848 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 81.1% | 7,988 |
| `FJ -> AU` | 14.0% | 1,383 |
| `FJ -> US -> AU -> NZ` | 4.8% | 474 |
| `FJ -> JP` | 0.0% | 2 |
| `FJ -> UZ -> RU -> DE -> PK` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 95.2% | 9,371 |
| AU → NZ | 85.9% | 8,462 |
| FJ → US | 4.8% | 474 |
| US → AU | 4.8% | 474 |
| FJ → JP | 0.0% | 2 |
| FJ → UZ | 0.0% | 1 |
| UZ → RU | 0.0% | 1 |
| RU → DE | 0.0% | 1 |
| DE → PK | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 9,845 | 2 | FJ (95%) *(first hop)* | -- |
| NZ | 8,462 | 1 | AU (100%) **gated** | AU |
| US | 474 | 1 | FJ (100%) *(first hop)* | -- |
| JP | 2 | 1 | FJ (100%) *(first hop)* | -- |
| UZ | 1 | 1 | FJ (100%) *(first hop)* | -- |
| RU | 1 | 1 | UZ (100%) **gated** | UZ |
| DE | 1 | 1 | RU (100%) **gated** | RU, UZ |
| PK | 1 | 1 | DE (100%) **gated** | DE, RU, UZ |

Gated relationships found: **NZ** behind **AU** (100%), **RU** behind **UZ** (100%), **DE** behind **RU** (100%), **PK** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

12,984 of 12,984 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 97.2% | 12,620 |
| `FJ -> US -> AU -> NZ` | 2.8% | 362 |
| `FJ -> UZ -> KZ -> RU -> PK` | 0.0% | 1 |
| `FJ -> UZ -> PK` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| AU → NZ | 100.0% | 12,982 |
| FJ → AU | 97.2% | 12,620 |
| FJ → US | 2.8% | 362 |
| US → AU | 2.8% | 362 |
| FJ → UZ | 0.0% | 2 |
| UZ → KZ | 0.0% | 1 |
| KZ → RU | 0.0% | 1 |
| RU → PK | 0.0% | 1 |
| UZ → PK | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 12,982 | 2 | FJ (97%) *(first hop)* | -- |
| NZ | 12,982 | 1 | AU (100%) **gated** | AU |
| US | 362 | 1 | FJ (100%) *(first hop)* | -- |
| UZ | 2 | 1 | FJ (100%) *(first hop)* | -- |
| PK | 2 | 2 | RU (50%) | UZ |
| KZ | 1 | 1 | UZ (100%) **gated** | UZ |
| RU | 1 | 1 | KZ (100%) **gated** | KZ, UZ |

Gated relationships found: **NZ** behind **AU** (100%), **KZ** behind **UZ** (100%), **RU** behind **KZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

13,577 of 13,577 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 96.9% | 13,153 |
| `FJ -> US -> AU -> NZ` | 3.1% | 419 |
| `FJ -> NZ` | 0.0% | 3 |
| `FJ -> AU` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| AU → NZ | 100.0% | 13,572 |
| FJ → AU | 96.9% | 13,155 |
| FJ → US | 3.1% | 419 |
| US → AU | 3.1% | 419 |
| FJ → NZ | 0.0% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NZ | 13,575 | 2 | AU (100%) **gated** | -- |
| AU | 13,574 | 2 | FJ (97%) *(first hop)* | -- |
| US | 419 | 1 | FJ (100%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

11,191 of 11,191 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 96.2% | 10,764 |
| `FJ -> US -> AU -> NZ` | 3.8% | 425 |
| `FJ -> UZ -> PK` | 0.0% | 1 |
| `FJ -> AU` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| AU → NZ | 100.0% | 11,189 |
| FJ → AU | 96.2% | 10,765 |
| FJ → US | 3.8% | 425 |
| US → AU | 3.8% | 425 |
| FJ → UZ | 0.0% | 1 |
| UZ → PK | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 11,190 | 2 | FJ (96%) *(first hop)* | -- |
| NZ | 11,189 | 1 | AU (100%) **gated** | AU |
| US | 425 | 1 | FJ (100%) *(first hop)* | -- |
| UZ | 1 | 1 | FJ (100%) *(first hop)* | -- |
| PK | 1 | 1 | UZ (100%) **gated** | UZ |

Gated relationships found: **NZ** behind **AU** (100%), **PK** behind **UZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

8,358 of 8,358 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 95.1% | 7,951 |
| `FJ -> US -> AU -> NZ` | 4.7% | 396 |
| `FJ -> AU -> US` | 0.1% | 11 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| AU → NZ | 99.9% | 8,347 |
| FJ → AU | 95.3% | 7,962 |
| FJ → US | 4.7% | 396 |
| US → AU | 4.7% | 396 |
| AU → US | 0.1% | 11 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 8,358 | 2 | FJ (95%) *(first hop)* | -- |
| NZ | 8,347 | 1 | AU (100%) **gated** | AU |
| US | 407 | 2 | FJ (97%) *(first hop)* | -- |

Gated relationships found: **NZ** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

11,743 of 11,743 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AU**, **NZ**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 98.5% | 11,564 |
| `FJ -> AU -> US -> NZ` | 1.1% | 133 |
| `FJ -> US -> AU -> NZ` | 0.4% | 46 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 99.6% | 11,697 |
| AU → NZ | 98.9% | 11,610 |
| AU → US | 1.1% | 133 |
| US → NZ | 1.1% | 133 |
| FJ → US | 0.4% | 46 |
| US → AU | 0.4% | 46 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 11,743 | 2 | FJ (100%) *(first hop)* | -- |
| NZ | 11,743 | 2 | AU (99%) **gated** | AU |
| US | 179 | 2 | AU (74%) | -- |

Gated relationships found: **NZ** behind **AU** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

13,833 of 13,833 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 97.8% | 13,527 |
| `FJ -> AU -> US -> NZ` | 2.0% | 281 |
| `FJ -> AU` | 0.2% | 25 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 100.0% | 13,833 |
| AU → NZ | 97.8% | 13,527 |
| AU → US | 2.0% | 281 |
| US → NZ | 2.0% | 281 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 13,833 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 13,808 | 2 | AU (98%) **gated** | AU |
| US | 281 | 1 | AU (100%) **gated** | AU |

Gated relationships found: **NZ** behind **AU** (98%), **US** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

9,534 of 9,534 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 99.6% | 9,495 |
| `FJ -> AU` | 0.2% | 21 |
| `FJ -> AU -> US` | 0.1% | 14 |
| `FJ -> NZ` | 0.0% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 100.0% | 9,530 |
| AU → NZ | 99.6% | 9,495 |
| AU → US | 0.1% | 14 |
| FJ → NZ | 0.0% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 9,530 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 9,499 | 2 | AU (100%) **gated** | -- |
| US | 14 | 1 | AU (100%) **gated** | AU |

Gated relationships found: **NZ** behind **AU** (100%), **US** behind **AU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

12,335 of 12,335 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 96.8% | 11,943 |
| `FJ -> AU -> US -> NZ` | 2.1% | 265 |
| `FJ -> AU -> SG` | 0.4% | 54 |
| `FJ -> AU` | 0.3% | 33 |
| `FJ -> AU -> US` | 0.1% | 17 |
| `FJ -> AU -> NL -> GB -> SG` | 0.1% | 9 |
| `FJ -> AU -> NL -> GB -> US -> SG` | 0.1% | 9 |
| `FJ -> NZ` | 0.0% | 4 |
| `FJ -> AU -> SG -> US` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 100.0% | 12,331 |
| AU → NZ | 96.8% | 11,943 |
| AU → US | 2.3% | 282 |
| US → NZ | 2.1% | 265 |
| AU → SG | 0.4% | 55 |
| AU → NL | 0.1% | 18 |
| NL → GB | 0.1% | 18 |
| GB → SG | 0.1% | 9 |
| GB → US | 0.1% | 9 |
| US → SG | 0.1% | 9 |
| FJ → NZ | 0.0% | 4 |
| SG → US | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 12,331 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 12,212 | 3 | AU (98%) **gated** | -- |
| US | 292 | 3 | AU (97%) **gated** | AU |
| SG | 73 | 3 | AU (75%) | AU |
| NL | 18 | 1 | AU (100%) **gated** | AU |
| GB | 18 | 1 | NL (100%) **gated** | AU, NL |

Gated relationships found: **NZ** behind **AU** (98%), **US** behind **AU** (97%), **NL** behind **AU** (100%), **GB** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

14,795 of 14,795 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **AU**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 93.8% | 13,877 |
| `FJ -> AU -> US -> NZ` | 3.2% | 469 |
| `FJ -> US -> AU -> NZ` | 2.4% | 361 |
| `FJ -> AU -> DE -> NZ` | 0.3% | 41 |
| `FJ -> AU -> US -> DE -> NZ` | 0.1% | 11 |
| `FJ -> AU -> NZ -> US -> CA -> GB -> NL -> DE` | 0.1% | 11 |
| `FJ -> AU -> NZ -> US -> CA -> NL -> DE -> GB` | 0.0% | 7 |
| `FJ -> AU -> DE` | 0.0% | 7 |
| `FJ -> US -> AU -> DE -> NZ` | 0.0% | 4 |
| `FJ -> AU -> US -> CA -> NL -> DE -> GB` | 0.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 97.5% | 14,430 |
| AU → NZ | 96.4% | 14,256 |
| AU → US | 3.3% | 487 |
| US → NZ | 3.2% | 469 |
| FJ → US | 2.5% | 365 |
| US → AU | 2.5% | 365 |
| DE → NZ | 0.4% | 56 |
| AU → DE | 0.4% | 52 |
| US → CA | 0.2% | 24 |
| NL → DE | 0.2% | 24 |
| NZ → US | 0.1% | 18 |
| CA → GB | 0.1% | 14 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 14,795 | 2 | FJ (98%) *(first hop)* | -- |
| NZ | 14,781 | 3 | AU (96%) **gated** | AU |
| US | 870 | 3 | AU (56%) | -- |
| DE | 87 | 3 | AU (60%) | AU |
| CA | 24 | 1 | US (100%) **gated** | AU, US |
| NL | 24 | 2 | GB (58%) | AU, CA, US |
| GB | 24 | 2 | CA (58%) | AU, CA, US |

Gated relationships found: **NZ** behind **AU** (96%), **CA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

17,718 of 17,718 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `FJ -> AU -> NZ` | 99.8% | 17,678 |
| `FJ -> AU -> US` | 0.1% | 22 |
| `FJ -> AU` | 0.1% | 14 |
| `FJ -> NZ` | 0.0% | 2 |
| `FJ -> AU -> NZ -> US` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FJ → AU | 100.0% | 17,716 |
| AU → NZ | 99.8% | 17,680 |
| AU → US | 0.1% | 22 |
| FJ → NZ | 0.0% | 2 |
| NZ → US | 0.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| AU | 17,716 | 1 | FJ (100%) *(first hop)* | -- |
| NZ | 17,682 | 2 | AU (100%) **gated** | -- |
| US | 24 | 2 | AU (92%) **gated** | AU |

Gated relationships found: **NZ** behind **AU** (100%), **US** behind **AU** (92%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **46.4%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.418$, top operator AS45349 carries 53.2% of tests (816 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.418$, top operator AS45349 carries 53.2% of tests (816 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.617$, top operator AS3356 carries 75.2% of tests (3,759 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 2,943 | 46.4% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,971 | 31.1% |
| 3 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 1,944 | 30.6% |
| 4 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 582 | 9.2% |
| 5 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 27 | 0.4% |
| 6 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 25 | 0.4% |
| 7 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 25 | 0.4% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 6 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 40 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 2,943 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 6 | 1.00 | [AS2914](https://asrank.caida.org/asns/2914) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 25 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 733 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 2,526 | 0.65 | [AS3356](https://asrank.caida.org/asns/3356) (77%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 27 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 43 | 0.00 | direct |


### February 2025

Chokepoint coverage: **42.1%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.391$, top operator AS45349 carries 50.7% of tests (4,310 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.391$, top operator AS45349 carries 50.7% of tests (4,310 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.552$, top operator AS3356 carries 69.5% of tests (15,060 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 10,750 | 42.1% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 7,408 | 29.0% |
| 3 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 7,279 | 28.5% |
| 4 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 2,728 | 10.7% |
| 5 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 327 | 1.3% |
| 6 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 327 | 1.3% |
| 7 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 81 | 0.3% |
| 8 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 54 | 0.2% |
| 9 | [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | AU | 52 | 0.2% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 57 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 10,752 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 641 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (51%) |
| [AS19648](https://asrank.caida.org/asns/19648) (THE CHURCH OF JESUS CHRI.) | 50 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,787 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 10,007 | 0.60 | [AS3356](https://asrank.caida.org/asns/3356) (72%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 81 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 152 | 0.00 | direct |


### March 2025

Chokepoint coverage: **39.0%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.379$, top operator AS45349 carries 46.9% of tests (6,448 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.379$, top operator AS45349 carries 46.9% of tests (6,448 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.564$, top operator AS3356 carries 71.9% of tests (21,299 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 14,851 | 39.0% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 12,797 | 33.6% |
| 3 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 12,358 | 32.4% |
| 4 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 3,565 | 9.4% |
| 5 | [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | AU | 444 | 1.2% |
| 6 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 444 | 1.2% |
| 7 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 439 | 1.2% |
| 8 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 439 | 1.2% |
| 9 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 256 | 0.7% |
| 10 | [AS2519](https://asrank.caida.org/asns/2519) | ARTERIA Networks Corporation | JP | 21 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2527](https://asrank.caida.org/asns/2527) (So-net Entertainment Cor.) | 9 | 0.00 | direct |
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 9 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 14,851 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 550 | 0.95 | [AS137409](https://asrank.caida.org/asns/137409) (78%) |
| [AS17506](https://asrank.caida.org/asns/17506) (UCOM Corp.) | 21 | 1.00 | [AS2519](https://asrank.caida.org/asns/2519) (100%) |
| [AS19648](https://asrank.caida.org/asns/19648) (THE CHURCH OF JESUS CHRI.) | 185 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (100%) |
| [AS24560](https://asrank.caida.org/asns/24560) (Bharti Airtel Ltd., Tele.) | 136 | 0.00 | direct |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 5,955 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 15,923 | 0.61 | [AS3356](https://asrank.caida.org/asns/3356) (75%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 256 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 228 | 0.00 | direct |


### April 2025

Chokepoint coverage: **36.0%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.384$, top operator AS45349 carries 45.1% of tests (6,722 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.384$, top operator AS45349 carries 45.1% of tests (6,722 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.597$, top operator AS3356 carries 74.5% of tests (18,757 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 12,050 | 36.0% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 11,407 | 34.1% |
| 3 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 10,935 | 32.7% |
| 4 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 2,975 | 8.9% |
| 5 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 467 | 1.4% |
| 6 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 135 | 0.4% |
| 7 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 135 | 0.4% |
| 8 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 106 | 0.3% |
| 9 | [AS63956](https://asrank.caida.org/asns/63956) | 5G Networks | AU | 55 | 0.2% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 15 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 119 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 12,050 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 106 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 135 | 0.92 | [AS137409](https://asrank.caida.org/asns/137409) (96%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 6,351 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 13,915 | 0.66 | [AS3356](https://asrank.caida.org/asns/3356) (79%) |
| [AS133480](https://asrank.caida.org/asns/133480) (Intergrid Group Pty Ltd) | 55 | 1.00 | [AS63956](https://asrank.caida.org/asns/63956) (100%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 467 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 252 | 0.00 | direct |


### May 2025

Chokepoint coverage: **34.8%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.503$, top operator AS45349 carries 67.3% of tests (20,002 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.503$, top operator AS45349 carries 67.3% of tests (20,002 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.463$, top operator AS3356 carries 64.3% of tests (34,439 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 14,437 | 34.8% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 4,639 | 11.2% |
| 3 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 4,508 | 10.9% |
| 4 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 1,117 | 2.7% |
| 5 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,068 | 2.6% |
| 6 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,068 | 2.6% |
| 7 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 164 | 0.4% |
| 8 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 126 | 0.3% |
| 9 | [AS7545](https://asrank.caida.org/asns/7545) | TPG Telecom | AU | 17 | 0.0% |
| 10 | [AS7474](https://asrank.caida.org/asns/7474) | SingTel Optus | AU | 11 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 24 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 14,448 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 164 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,068 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 8,922 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 16,622 | 0.68 | [AS3356](https://asrank.caida.org/asns/3356) (27%) |
| [AS133612](https://asrank.caida.org/asns/133612) (Vodafone Australia Pty.) | 17 | 0.54 | [AS7545](https://asrank.caida.org/asns/7545) (65%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 126 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 53 | 0.00 | direct |


### June 2025

Chokepoint coverage: **33.8%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.716$, top operator AS45349 carries 83.8% of tests (31,077 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.716$, top operator AS45349 carries 83.8% of tests (31,077 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.496$, top operator AS137409 carries 66.2% of tests (48,714 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 17,637 | 33.8% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 2,249 | 4.3% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 2,249 | 4.3% |
| 4 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 778 | 1.5% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 529 | 1.0% |
| 6 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 195 | 0.4% |
| 7 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 153 | 0.3% |
| 8 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 44 | 0.1% |
| 9 | [AS7474](https://asrank.caida.org/asns/7474) | SingTel Optus | AU | 3 | 0.0% |
| 10 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 28 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 17,640 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 195 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,249 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 11,668 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 19,549 | 0.80 | [AS132528](https://asrank.caida.org/asns/132528) (1%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 778 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 5 | 0.00 | direct |


### July 2025

Chokepoint coverage: **33.9%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.720$, top operator AS45349 carries 84.0% of tests (28,541 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.720$, top operator AS45349 carries 84.0% of tests (28,541 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.567$, top operator AS137409 carries 72.6% of tests (44,774 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 16,233 | 33.9% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 2,250 | 4.7% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 2,250 | 4.7% |
| 4 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 577 | 1.2% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 577 | 1.2% |
| 6 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 210 | 0.4% |
| 7 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 58 | 0.1% |
| 8 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 3 | 0.0% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS2907](https://asrank.caida.org/asns/2907) (National Institute of In.) | 17 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 16,236 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 210 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,250 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 10,940 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 17,600 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (0%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 577 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 42 | 0.00 | direct |


### August 2025

Chokepoint coverage: **29.8%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.710$, top operator AS45349 carries 82.7% of tests (10,353 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.710$, top operator AS45349 carries 82.7% of tests (10,353 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.879$, top operator AS137409 carries 93.7% of tests (15,187 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 4,834 | 29.8% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 950 | 5.9% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 950 | 5.9% |
| 4 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 34 | 0.2% |
| 5 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 34 | 0.2% |
| 6 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 19 | 0.1% |
| 7 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 9 | 0.1% |
| 8 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 2 | 0.0% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 4,836 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 19 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 950 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,774 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 6,585 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (0%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 34 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |


### September 2025

Chokepoint coverage: **33.8%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.718$, top operator AS45349 carries 83.4% of tests (5,078 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.718$, top operator AS45349 carries 83.4% of tests (5,078 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.841$, top operator AS137409 carries 91.3% of tests (7,967 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 2,889 | 33.8% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 527 | 6.2% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 527 | 6.2% |
| 4 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 47 | 0.6% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 47 | 0.6% |
| 6 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 2 | 0.0% |
| 7 | [AS7474](https://asrank.caida.org/asns/7474) | SingTel Optus | AU | 1 | 0.0% |
| 8 | [AS1221](https://asrank.caida.org/asns/1221) | Telstra Pty Ltd | AU | 1 | 0.0% |
| 9 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 2,936 | 0.97 | [AS45349](https://asrank.caida.org/asns/45349) (98%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 527 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 951 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,129 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (0%) |


### October 2025

Chokepoint coverage: **36.4%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.706$, top operator AS45349 carries 82.6% of tests (6,201 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.706$, top operator AS45349 carries 82.6% of tests (6,201 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.782$, top operator AS137409 carries 88.0% of tests (10,241 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 4,040 | 36.4% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 749 | 6.8% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 749 | 6.8% |
| 4 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 54 | 0.5% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 54 | 0.5% |
| 6 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 47 | 0.4% |
| 7 | [AS2907](https://asrank.caida.org/asns/2907) | National Institute of Informa. | JP | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 4,094 | 0.97 | [AS45349](https://asrank.caida.org/asns/45349) (99%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 749 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 1,365 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,809 | 0.00 | direct |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 47 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 28 | 1.00 | [AS2907](https://asrank.caida.org/asns/2907) (4%) |


### November 2025

Chokepoint coverage: **31.5%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.575$, top operator AS45349 carries 73.0% of tests (5,758 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.575$, top operator AS45349 carries 73.0% of tests (5,758 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.577$, top operator AS137409 carries 73.8% of tests (8,957 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 3,199 | 31.5% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 874 | 8.6% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 874 | 8.6% |
| 4 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 160 | 1.6% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 160 | 1.6% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 144 | 1.4% |
| 7 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 144 | 1.4% |
| 8 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 4 | 0.0% |
| 9 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 3 | 0.0% |
| 10 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 3,363 | 0.91 | [AS45349](https://asrank.caida.org/asns/45349) (95%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 874 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 1,176 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (1%) |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,718 | 0.98 | [AS3356](https://asrank.caida.org/asns/3356) (3%) |
| [AS138384](https://asrank.caida.org/asns/138384) (Rakuten Mobile) | 8 | 0.00 | direct |


### December 2025

Chokepoint coverage: **28.3%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.697$, top operator AS45349 carries 81.8% of tests (4,325 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.697$, top operator AS45349 carries 81.8% of tests (4,325 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.829$, top operator AS137409 carries 90.9% of tests (6,197 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 1,872 | 28.3% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 378 | 5.7% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 378 | 5.7% |
| 4 | [AS4826](https://asrank.caida.org/asns/4826) | Vocus Communications | AU | 22 | 0.3% |
| 5 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 9 | 0.1% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 7 | 0.1% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 6 | 0.1% |
| 8 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 6 | 0.1% |
| 9 | [AS135069](https://asrank.caida.org/asns/135069) | Feenix Communications | NZ | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS1221](https://asrank.caida.org/asns/1221) (Telstra Pty Ltd) | 85 | 0.00 | direct |
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 1,881 | 0.99 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS4764](https://asrank.caida.org/asns/4764) (Aussie Broadband) | 14 | 0.00 | direct |
| [AS9443](https://asrank.caida.org/asns/9443) (Primus Telecommunications) | 22 | 1.00 | [AS4826](https://asrank.caida.org/asns/4826) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 378 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38195](https://asrank.caida.org/asns/38195) (Superloop) | 115 | 0.00 | direct |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 1,438 | 1.00 | [AS135069](https://asrank.caida.org/asns/135069) (0%) |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 2,680 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (0%) |


### January 2026

Chokepoint coverage: **26.5%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.737$, top operator AS45349 carries 84.5% of tests (6,757 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.737$, top operator AS45349 carries 84.5% of tests (6,757 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.935$, top operator AS137409 carries 96.7% of tests (9,369 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 2,612 | 26.5% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 463 | 4.7% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 463 | 4.7% |
| 4 | [AS4826](https://asrank.caida.org/asns/4826) | Vocus Communications | AU | 12 | 0.1% |
| 5 | [AS135069](https://asrank.caida.org/asns/135069) | Feenix Communications | NZ | 2 | 0.0% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 0.0% |
| 7 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 1 | 0.0% |
| 8 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 1 | 0.0% |
| 9 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 1 | 0.0% |
| 10 | [AS2907](https://asrank.caida.org/asns/2907) | National Institute of Informa. | JP | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 2,614 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9443](https://asrank.caida.org/asns/9443) (Primus Telecommunications) | 12 | 1.00 | [AS4826](https://asrank.caida.org/asns/4826) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 463 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS16509](https://asrank.caida.org/asns/16509) (Amazon.com, Inc.) | 1,762 | 0.00 | direct |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 2,197 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 2,796 | 0.00 | direct |


### February 2026

Chokepoint coverage: **30.6%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.662$, top operator AS45349 carries 78.5% of tests (7,923 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.662$, top operator AS45349 carries 78.5% of tests (7,923 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.989$, top operator AS137409 carries 99.4% of tests (11,894 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 3,971 | 30.6% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,084 | 8.3% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,084 | 8.3% |
| 4 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 4 | 0.0% |
| 5 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 0.0% |
| 6 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 2 | 0.0% |
| 7 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 2 | 0.0% |
| 8 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 2 | 0.0% |
| 9 | [AS21299](https://asrank.caida.org/asns/21299) | Beeline Kazakhstan | KZ | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 3,975 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,084 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,242 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,681 | 0.00 | direct |


### March 2026

Chokepoint coverage: **32.3%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.656$, top operator AS45349 carries 78.2% of tests (7,974 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.656$, top operator AS45349 carries 78.2% of tests (7,974 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.934$, top operator AS137409 carries 96.6% of tests (12,358 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 4,384 | 32.3% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,178 | 8.7% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,178 | 8.7% |
| 4 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 21 | 0.2% |
| 5 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 18 | 0.1% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 18 | 0.1% |
| 7 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 2 | 0.0% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 4,386 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 21 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,178 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,326 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,643 | 0.00 | direct |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 18 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |


### April 2026

Chokepoint coverage: **32.1%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.643$, top operator AS45349 carries 76.7% of tests (6,508 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.643$, top operator AS45349 carries 76.7% of tests (6,508 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.998$, top operator AS137409 carries 99.9% of tests (10,101 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 3,593 | 32.1% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,089 | 9.7% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,089 | 9.7% |
| 4 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1 | 0.0% |
| 5 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 1 | 0.0% |
| 6 | [AS28910](https://asrank.caida.org/asns/28910) | Uzbektelekom | UZ | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 3,593 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,089 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 2,695 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 3,812 | 0.00 | direct |


### May 2026

Chokepoint coverage: **33.0%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.634$, top operator AS45349 carries 76.0% of tests (4,727 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.636$, top operator AS45349 carries 76.1% of tests (4,733 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.986$, top operator AS137409 carries 99.3% of tests (7,485 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 2,758 | 33.0% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 867 | 10.4% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 867 | 10.4% |
| 4 | [AS7575](https://asrank.caida.org/asns/7575) | AARNet | AU | 6 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 2,759 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 877 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (99%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 2,031 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 2,685 | 0.00 | direct |
| [AS136921](https://asrank.caida.org/asns/136921) (Fiji National University) | 6 | 1.00 | [AS7575](https://asrank.caida.org/asns/7575) (100%) |


### June 2026

Chokepoint coverage: **28.6%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.587$, top operator AS45349 carries 70.9% of tests (7,009 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.587$, top operator AS45349 carries 70.9% of tests (7,009 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS137409 carries 100.0% of tests (10,366 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 3,357 | 28.6% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,377 | 11.7% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,377 | 11.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 3,357 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,377 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,275 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 3,734 | 0.00 | direct |


### July 2026

Chokepoint coverage: **29.3%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.569$, top operator AS45349 carries 69.3% of tests (7,979 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.569$, top operator AS45349 carries 69.3% of tests (7,979 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.939$, top operator AS137409 carries 96.9% of tests (12,038 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 4,059 | 29.3% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,739 | 12.6% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,739 | 12.6% |
| 4 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 25 | 0.2% |
| 5 | [AS3549](https://asrank.caida.org/asns/3549) | Lumen AS 3549 | US | 18 | 0.1% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 18 | 0.1% |
| 7 | [AS4826](https://asrank.caida.org/asns/4826) | Vocus Communications | AU | 13 | 0.1% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 4,077 | 0.99 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,752 | 0.99 | [AS137409](https://asrank.caida.org/asns/137409) (99%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,757 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,222 | 0.00 | direct |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 25 | 0.79 | [AS7594](https://asrank.caida.org/asns/7594) (88%) |


### August 2026

Chokepoint coverage: **30.2%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.364$, top operator AS45349 carries 42.6% of tests (2,774 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.364$, top operator AS45349 carries 42.7% of tests (2,777 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.553$, top operator AS132528 carries 69.1% of tests (5,656 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 2,882 | 30.2% |
| 2 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 2,681 | 28.1% |
| 3 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,059 | 11.1% |
| 4 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,059 | 11.1% |
| 5 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 81 | 0.8% |
| 6 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 38 | 0.4% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 12 | 0.1% |
| 8 | [AS7575](https://asrank.caida.org/asns/7575) | AARNet | AU | 7 | 0.1% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 6 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 2,896 | 0.99 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 81 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,069 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (99%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 2,758 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 2,681 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (100%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 38 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |
| [AS136921](https://asrank.caida.org/asns/136921) (Fiji National University) | 7 | 1.00 | [AS7575](https://asrank.caida.org/asns/7575) (100%) |


### September 2026

Chokepoint coverage: **28.7%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.371$, top operator AS45349 carries 51.8% of tests (5,509 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.371$, top operator AS45349 carries 51.8% of tests (5,509 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.443$, top operator AS137409 carries 47.8% of tests (9,043 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 3,534 | 28.7% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 1,573 | 12.8% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 1,573 | 12.8% |
| 4 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 1,524 | 12.4% |
| 5 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 106 | 0.9% |
| 6 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 73 | 0.6% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 61 | 0.5% |
| 8 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 21 | 0.2% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 7 | 0.1% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 7 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 3,545 | 0.99 | [AS45349](https://asrank.caida.org/asns/45349) (99%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 73 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,604 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (98%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,322 | 0.00 | direct |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 3,667 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (42%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 106 | 0.32 | [AS7594](https://asrank.caida.org/asns/7594) (42%) |
| [AS136921](https://asrank.caida.org/asns/136921) (Fiji National University) | 7 | 1.00 | [AS7575](https://asrank.caida.org/asns/7575) (100%) |
| [AS141470](https://asrank.caida.org/asns/141470) (ITC Services) | 7 | 1.00 | [AS45349](https://asrank.caida.org/asns/45349) (100%) |


### October 2026

Chokepoint coverage: **28.0%** of international tests traverse the single most-used transit AS (AS45349), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.457$, top operator AS45349 carries 60.3% of tests (7,935 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.457$, top operator AS45349 carries 60.3% of tests (7,935 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.588$, top operator AS137409 carries 75.6% of tests (12,075 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 4,140 | 28.0% |
| 2 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 2,055 | 13.9% |
| 3 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 2,055 | 13.9% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 272 | 1.8% |
| 5 | [AS4637](https://asrank.caida.org/asns/4637) | Telstra | HK | 272 | 1.8% |
| 6 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 160 | 1.1% |
| 7 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 141 | 1.0% |
| 8 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 72 | 0.5% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 14 | 0.1% |
| 10 | [AS7575](https://asrank.caida.org/asns/7575) | AARNet | AU | 6 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 4,172 | 0.99 | [AS45349](https://asrank.caida.org/asns/45349) (99%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 72 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,055 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 3,562 | 1.00 | [AS6939](https://asrank.caida.org/asns/6939) (8%) |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 4,768 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (3%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 160 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |


### November 2026

Chokepoint coverage: **28.4%** of international tests traverse the single most-used transit AS (AS132528), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.330$, top operator AS132528 carries 37.7% of tests (4,365 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.330$, top operator AS132528 carries 37.7% of tests (4,365 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.487$, top operator AS132528 carries 60.1% of tests (9,334 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS132528](https://asrank.caida.org/asns/132528) | Digicel Australia | AU | 5,036 | 28.4% |
| 2 | [AS45349](https://asrank.caida.org/asns/45349) | Telecom Fiji AS45349 | FJ | 4,970 | 28.1% |
| 3 | [AS137409](https://asrank.caida.org/asns/137409) | Global Secure Layer | AU | 2,963 | 16.7% |
| 4 | [AS7578](https://asrank.caida.org/asns/7578) | Global Secure Layer Access | AU | 2,963 | 16.7% |
| 5 | [AS7594](https://asrank.caida.org/asns/7594) | On Q Communications | AU | 277 | 1.6% |
| 6 | [AS4648](https://asrank.caida.org/asns/4648) | Spark New Zealand | NZ | 73 | 0.4% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 33 | 0.2% |
| 8 | [AS135069](https://asrank.caida.org/asns/135069) | Feenix Communications | NZ | 18 | 0.1% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2 | 0.0% |
| 10 | [AS7575](https://asrank.caida.org/asns/7575) | AARNet | AU | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) (Telecom Fiji Limited) | 5,009 | 0.99 | [AS45349](https://asrank.caida.org/asns/45349) (99%) |
| [AS9241](https://asrank.caida.org/asns/9241) (Fiji International Telec.) | 73 | 1.00 | [AS4648](https://asrank.caida.org/asns/4648) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,967 | 1.00 | [AS137409](https://asrank.caida.org/asns/137409) (100%) |
| [AS38442](https://asrank.caida.org/asns/38442) (Vodafone Fiji Limited) | 4,352 | 1.00 | [AS4637](https://asrank.caida.org/asns/4637) (0%) |
| [AS45355](https://asrank.caida.org/asns/45355) (Digicel Pacific Ltd) | 5,036 | 1.00 | [AS132528](https://asrank.caida.org/asns/132528) (100%) |
| [AS135409](https://asrank.caida.org/asns/135409) (Kacific Broadband Satell.) | 277 | 1.00 | [AS7594](https://asrank.caida.org/asns/7594) (100%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0270), and lowest for **3 AS hops** (mean loss 0.0199). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 816 | 0.0001 | 0.0270 | [0.0000, 0.0204] |
| 3 | 207 | 0.0014 | 0.0199 | [0.0000, 0.0262] |
| 5 | 19 | 0.0190 | 0.0253 | [0.0165, 0.0369] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0169), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 52 | 17 | 0.0000 | 0.0009 |
| 50–200 km | 22 | 108 | 0.0000 | 0.0000 |
| 200–1,000 km | 14 | 397 | 0.0000 | 0.0001 |
| $>5{,}000$ km | 6,254 | 6,363 | 0.0003 | 0.0169 |

### February 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0353), and lowest for **2 AS hops** (mean loss 0.0217). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 4,298 | 0.0002 | 0.0217 | [0.0000, 0.0151] |
| 3 | 733 | 0.0033 | 0.0353 | [0.0000, 0.0411] |
| 5 | 266 | 0.0204 | 0.0329 | [0.0061, 0.0403] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0287), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 291 | 17 | 0.0001 | 0.0118 |
| 50–200 km | 58 | 139 | 0.0000 | 0.0001 |
| 200–1,000 km | 141 | 742 | 0.0118 | 0.0287 |
| 1,000–5,000 km | 9 | 3,079 | 0.0090 | 0.0102 |
| $>5{,}000$ km | 24,945 | 6,363 | 0.0002 | 0.0181 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0768), and lowest for **2 AS hops** (mean loss 0.0168). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6,307 | 0.0001 | 0.0168 | [0.0000, 0.0059] |
| 3 | 763 | 0.0103 | 0.0448 | [0.0000, 0.0604] |
| 4 | 11 | 0.1309 | 0.0768 | [0.0119, 0.1309] |
| 5 | 382 | 0.0208 | 0.0341 | [0.0061, 0.0475] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0681), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 481 | 17 | 0.0013 | 0.0434 |
| 50–200 km | 20 | 53 | 0.0004 | 0.0201 |
| 200–1,000 km | 114 | 723 | 0.0128 | 0.0318 |
| 1,000–5,000 km | 15 | 3,090 | 0.0427 | 0.0681 |
| $>5{,}000$ km | 37,398 | 6,363 | 0.0003 | 0.0166 |

### April 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0668), and lowest for **2 AS hops** (mean loss 0.0137). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6,722 | 0.0001 | 0.0137 | [0.0000, 0.0043] |
| 3 | 1,012 | 0.0111 | 0.0668 | [0.0000, 0.1202] |
| 5 | 135 | 0.0244 | 0.0411 | [0.0066, 0.0693] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.0365), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 207 | 17 | 0.0000 | 0.0000 |
| 50–200 km | 73 | 54 | 0.0000 | 0.0365 |
| 200–1,000 km | 156 | 443 | 0.0000 | 0.0038 |
| 1,000–5,000 km | 355 | 3,161 | 0.0000 | 0.0001 |
| $>5{,}000$ km | 32,320 | 6,386 | 0.0002 | 0.0171 |

### May 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0814), and lowest for **2 AS hops** (mean loss 0.0180). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 8,999 | 0.0003 | 0.0180 | [0.0000, 0.0121] |
| 3 | 935 | 0.0107 | 0.0571 | [0.0001, 0.0959] |
| 5 | 1,079 | 0.0295 | 0.0814 | [0.0023, 0.0910] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0199), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 50 | 17 | 0.0000 | 0.0000 |
| 50–200 km | 4 | 111 | 0.0019 | 0.0014 |
| 200–1,000 km | 19 | 400 | 0.0000 | 0.0001 |
| 1,000–5,000 km | 14 | 1,454 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 41,091 | 6,385 | 0.0001 | 0.0199 |

### June 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0922), and lowest for **2 AS hops** (mean loss 0.0201). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 11,701 | 0.0006 | 0.0201 | [0.0000, 0.0146] |
| 3 | 1,174 | 0.0262 | 0.0728 | [0.0007, 0.1228] |
| 5 | 2,247 | 0.0484 | 0.0922 | [0.0129, 0.1137] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0235), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 4 | 17 | 0.0000 | 0.0000 |
| 50–200 km | 7 | 111 | 0.0000 | 0.0008 |
| 200–1,000 km | 22 | 518 | 0.0000 | 0.0001 |
| $>5{,}000$ km | 52,079 | 5,590 | 0.0002 | 0.0235 |

### July 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0695), and lowest for **4 AS hops** (mean loss 0.0098). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 10,999 | 0.0007 | 0.0228 | [0.0000, 0.0196] |
| 3 | 957 | 0.0187 | 0.0523 | [0.0000, 0.0788] |
| 4 | 3 | 0.0098 | 0.0098 | [0.0098, 0.0098] |
| 5 | 2,249 | 0.0297 | 0.0695 | [0.0092, 0.0892] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0193), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 12 | 32 | 0.0000 | 0.0000 |
| 50–200 km | 4 | 66 | 0.0000 | 0.0000 |
| 200–1,000 km | 36 | 462 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 47,813 | 5,590 | 0.0002 | 0.0193 |

### August 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0745), and lowest for **4 AS hops** (mean loss 0.0209). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,777 | 0.0005 | 0.0242 | [0.0000, 0.0185] |
| 3 | 260 | 0.0078 | 0.0424 | [0.0000, 0.0630] |
| 4 | 2 | 0.0209 | 0.0209 | [0.0182, 0.0235] |
| 5 | 948 | 0.0313 | 0.0745 | [0.0080, 0.0957] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0211), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 3 | 19 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 16,198 | 5,583 | 0.0001 | 0.0211 |

### September 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0556), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 951 | 0.0001 | 0.0147 | [0.0000, 0.0068] |
| 3 | 49 | 0.0084 | 0.0139 | [0.0000, 0.0242] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 5 | 525 | 0.0233 | 0.0556 | [0.0064, 0.0848] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0154), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 8,543 | 5,522 | 0.0001 | 0.0154 |

### October 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0601), and lowest for **2 AS hops** (mean loss 0.0245). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,391 | 0.0012 | 0.0245 | [0.0000, 0.0244] |
| 3 | 117 | 0.0081 | 0.0354 | [0.0000, 0.0522] |
| 5 | 745 | 0.0225 | 0.0601 | [0.0056, 0.0755] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0186), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 7 | 4 | 0.0000 | 0.0002 |
| 200–1,000 km | 20 | 398 | 0.0000 | 0.0002 |
| $>5{,}000$ km | 11,064 | 5,522 | 0.0001 | 0.0186 |

### November 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1009), and lowest for **4 AS hops** (mean loss 0.0190). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,169 | 0.0003 | 0.0233 | [0.0000, 0.0184] |
| 3 | 75 | 0.0932 | 0.1009 | [0.0088, 0.1404] |
| 4 | 2 | 0.0190 | 0.0190 | [0.0128, 0.0252] |
| 5 | 719 | 0.0250 | 0.0673 | [0.0041, 0.1017] |
| 6 | 157 | 0.0157 | 0.0269 | [0.0072, 0.0328] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0189), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 5 | 1 | 0.0000 | 0.0001 |
| 200–1,000 km | 2 | 398 | 0.0000 | 0.0000 |
| 1,000–5,000 km | 1 | 2,873 | 0.0004 | 0.0004 |
| $>5{,}000$ km | 10,133 | 5,522 | 0.0001 | 0.0189 |

### December 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0570), and lowest for **2 AS hops** (mean loss 0.0319). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,648 | 0.0014 | 0.0319 | [0.0000, 0.0305] |
| 3 | 91 | 0.0067 | 0.0536 | [0.0000, 0.0970] |
| 5 | 278 | 0.0293 | 0.0503 | [0.0040, 0.0867] |
| 6 | 99 | 0.0431 | 0.0570 | [0.0089, 0.1021] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1727), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 115 | 14 | 0.0002 | 0.0066 |
| 200–1,000 km | 36 | 751 | 0.0054 | 0.0195 |
| 1,000–5,000 km | 61 | 1,468 | 0.1906 | 0.1727 |
| $>5{,}000$ km | 6,375 | 5,522 | 0.0002 | 0.0188 |

### January 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0604), and lowest for **2 AS hops** (mean loss 0.0221). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,054 | 0.0005 | 0.0221 | [0.0000, 0.0173] |
| 3 | 120 | 0.0230 | 0.0604 | [0.0000, 0.1203] |
| 5 | 315 | 0.0498 | 0.0535 | [0.0122, 0.0849] |
| 6 | 146 | 0.0259 | 0.0516 | [0.0078, 0.0911] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0286), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,365 | 10 | 0.0010 | 0.0286 |
| 200–1,000 km | 14 | 752 | 0.0010 | 0.0189 |
| $>5{,}000$ km | 8,463 | 5,522 | 0.0002 | 0.0184 |

### February 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0723), and lowest for **2 AS hops** (mean loss 0.0202). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,242 | 0.0006 | 0.0202 | [0.0000, 0.0164] |
| 3 | 134 | 0.0181 | 0.0723 | [0.0000, 0.1249] |
| 5 | 698 | 0.0472 | 0.0683 | [0.0096, 0.0929] |
| 6 | 362 | 0.0191 | 0.0364 | [0.0013, 0.0575] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0203), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1 | 2,874 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 12,983 | 5,522 | 0.0002 | 0.0203 |

### March 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0786), and lowest for **2 AS hops** (mean loss 0.0219). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,329 | 0.0004 | 0.0219 | [0.0000, 0.0181] |
| 3 | 196 | 0.0027 | 0.0554 | [0.0000, 0.0653] |
| 5 | 754 | 0.0544 | 0.0786 | [0.0117, 0.1018] |
| 6 | 419 | 0.0254 | 0.0510 | [0.0089, 0.0740] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0417), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2 | 2 | 0.0362 | 0.0362 |
| 200–1,000 km | 3 | 211 | 0.0059 | 0.0417 |
| $>5{,}000$ km | 13,572 | 5,522 | 0.0003 | 0.0232 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0709), and lowest for **2 AS hops** (mean loss 0.0184). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,695 | 0.0002 | 0.0184 | [0.0000, 0.0093] |
| 3 | 134 | 0.0017 | 0.0443 | [0.0000, 0.0627] |
| 5 | 661 | 0.0622 | 0.0709 | [0.0109, 0.1037] |
| 6 | 425 | 0.0202 | 0.0565 | [0.0033, 0.0688] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0228), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1 | 3 | 0.0000 | 0.0000 |
| 1,000–5,000 km | 1 | 2,873 | 0.0029 | 0.0029 |
| $>5{,}000$ km | 11,189 | 5,522 | 0.0004 | 0.0228 |

### May 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0738), and lowest for **2 AS hops** (mean loss 0.0165). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,041 | 0.0002 | 0.0165 | [0.0000, 0.0078] |
| 3 | 173 | 0.0005 | 0.0470 | [0.0000, 0.0819] |
| 5 | 462 | 0.0613 | 0.0711 | [0.0143, 0.0957] |
| 6 | 396 | 0.0220 | 0.0738 | [0.0019, 0.0953] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0358), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 6 | 3,217 | 0.0262 | 0.0358 |
| $>5{,}000$ km | 8,352 | 5,522 | 0.0003 | 0.0234 |

### June 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0921), and lowest for **2 AS hops** (mean loss 0.0180). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,275 | 0.0003 | 0.0180 | [0.0000, 0.0097] |
| 3 | 188 | 0.0000 | 0.0387 | [0.0000, 0.0640] |
| 5 | 596 | 0.0714 | 0.0921 | [0.0171, 0.1174] |
| 6 | 693 | 0.0188 | 0.0745 | [0.0032, 0.0890] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0240), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $>5{,}000$ km | 11,732 | 5,522 | 0.0004 | 0.0240 |

### July 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0897), and lowest for **4 AS hops** (mean loss 0.0001). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,757 | 0.0002 | 0.0175 | [0.0000, 0.0099] |
| 3 | 206 | 0.0000 | 0.0376 | [0.0000, 0.0365] |
| 4 | 18 | 0.0000 | 0.0001 | [0.0000, 0.0000] |
| 5 | 470 | 0.0707 | 0.0897 | [0.0192, 0.1087] |
| 6 | 1,058 | 0.0126 | 0.0543 | [0.0019, 0.0595] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0236), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 19 | 10 | 0.0000 | 0.0000 |
| 1,000–5,000 km | 6 | 1,477 | 0.0000 | 0.0000 |
| $>5{,}000$ km | 13,786 | 5,522 | 0.0005 | 0.0236 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0723), and lowest for **2 AS hops** (mean loss 0.0161). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,772 | 0.0004 | 0.0161 | [0.0000, 0.0085] |
| 3 | 230 | 0.0000 | 0.0176 | [0.0000, 0.0028] |
| 5 | 457 | 0.0566 | 0.0723 | [0.0115, 0.1020] |
| 6 | 570 | 0.0139 | 0.0518 | [0.0016, 0.0708] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0218), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 11 | 9 | 0.0000 | 0.0000 |
| 200–1,000 km | 4 | 211 | 0.0130 | 0.0144 |
| 1,000–5,000 km | 28 | 2,304 | 0.0000 | 0.0207 |
| $>5{,}000$ km | 9,491 | 5,530 | 0.0004 | 0.0218 |

### September 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0613), and lowest for **2 AS hops** (mean loss 0.0150). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,353 | 0.0002 | 0.0150 | [0.0000, 0.0064] |
| 3 | 264 | 0.0000 | 0.0205 | [0.0000, 0.0174] |
| 4 | 23 | 0.0000 | 0.0304 | [0.0000, 0.0430] |
| 5 | 472 | 0.0176 | 0.0570 | [0.0020, 0.0780] |
| 6 | 1,036 | 0.0204 | 0.0613 | [0.0038, 0.0838] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0315), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 4 | 837 | 0.0000 | 0.0000 |
| 1,000–5,000 km | 53 | 3,217 | 0.0012 | 0.0315 |
| $>5{,}000$ km | 12,246 | 5,527 | 0.0002 | 0.0207 |

### October 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0591), and lowest for **4 AS hops** (mean loss 0.0114). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,290 | 0.0000 | 0.0124 | [0.0000, 0.0044] |
| 3 | 506 | 0.0006 | 0.0290 | [0.0000, 0.0396] |
| 4 | 272 | 0.0000 | 0.0114 | [0.0000, 0.0024] |
| 5 | 434 | 0.0196 | 0.0591 | [0.0028, 0.0762] |
| 6 | 1,070 | 0.0188 | 0.0526 | [0.0037, 0.0653] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0228), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 138 | 2,304 | 0.0000 | 0.0091 |
| $>5{,}000$ km | 14,578 | 5,528 | 0.0002 | 0.0228 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0545), and lowest for **2 AS hops** (mean loss 0.0159). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 4,357 | 0.0002 | 0.0159 | [0.0000, 0.0076] |
| 3 | 870 | 0.0000 | 0.0200 | [0.0000, 0.0136] |
| 4 | 4 | 0.0161 | 0.0512 | [0.0131, 0.0542] |
| 5 | 1,042 | 0.0190 | 0.0545 | [0.0025, 0.0718] |
| 6 | 1,804 | 0.0195 | 0.0537 | [0.0042, 0.0713] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0872), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2 | 211 | 0.0872 | 0.0872 |
| 1,000–5,000 km | 283 | 2,304 | 0.0000 | 0.0032 |
| $>5{,}000$ km | 17,433 | 5,529 | 0.0007 | 0.0240 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 1.4% of schools (4 of 287) are underserved (RTT $\geq 107.0$ ms and loss $\geq 0.0064$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **287**
- Underserved (top quartile RTT + loss): **4** (1.4%)
- Thresholds: RTT $\geq 107.0$ ms, loss $\geq 0.0064$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 136 | 79.3 | 12.9 | 0.0001 | 0 |
| [AS45355](https://asrank.caida.org/asns/45355) | 97 | 218.3 | 8.6 | 0.0008 | 2 |
| [AS38442](https://asrank.caida.org/asns/38442) | 43 | 87.0 | 8.8 | 0.0004 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 84.2 | 89.1 | 0.0253 | 0 |
| [AS138384](https://asrank.caida.org/asns/138384) | 3 | 2.9 | 19.6 | 0.0000 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 2 | 4.1 | 81.5 | 0.0000 | 0 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 296.3 | 0.4 | 0.0000 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 1 | 47.5 | 9.7 | 0.0000 | 0 |

### February 2025

Only 5.5% of schools (45 of 813) are underserved (RTT $\geq 89.4$ ms and loss $\geq 0.0103$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **813**
- Underserved (top quartile RTT + loss): **45** (5.5%)
- Thresholds: RTT $\geq 89.4$ ms, loss $\geq 0.0103$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 419 | 80.5 | 13.9 | 0.0003 | 23 |
| [AS38442](https://asrank.caida.org/asns/38442) | 232 | 85.9 | 12.9 | 0.0001 | 17 |
| [AS45355](https://asrank.caida.org/asns/45355) | 122 | 110.4 | 11.3 | 0.0005 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 27 | 72.7 | 76.4 | 0.0180 | 4 |
| [AS138384](https://asrank.caida.org/asns/138384) | 8 | 2.7 | 22.5 | 0.0000 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 3 | 4.0 | 65.2 | 0.0000 | 0 |
| [AS19648](https://asrank.caida.org/asns/19648) | 1 | 9.0 | 234.9 | 0.0061 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 1 | 47.4 | 9.9 | 0.0000 | 0 |

### March 2025

Only 5.8% of schools (61 of 1,048) are underserved (RTT $\geq 92.1$ ms and loss $\geq 0.0120$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,048**
- Underserved (top quartile RTT + loss): **61** (5.8%)
- Thresholds: RTT $\geq 92.1$ ms, loss $\geq 0.0120$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 522 | 83.2 | 11.6 | 0.0006 | 34 |
| [AS38442](https://asrank.caida.org/asns/38442) | 355 | 86.4 | 9.2 | 0.0001 | 24 |
| [AS45355](https://asrank.caida.org/asns/45355) | 122 | 112.5 | 12.3 | 0.0008 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 30 | 77.6 | 33.6 | 0.0211 | 3 |
| [AS138384](https://asrank.caida.org/asns/138384) | 11 | 2.6 | 20.0 | 0.0000 | 0 |
| [AS19648](https://asrank.caida.org/asns/19648) | 2 | 7.9 | 197.4 | 0.0277 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 2 | 47.4 | 9.5 | 0.0000 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 1 | 4.1 | 81.7 | 0.0000 | 0 |
| [AS2527](https://asrank.caida.org/asns/2527) | 1 | 3.4 | 44.6 | 0.0000 | 0 |
| [AS24560](https://asrank.caida.org/asns/24560) | 1 | 4.0 | 50.2 | 0.0534 | 0 |
| [AS17506](https://asrank.caida.org/asns/17506) | 1 | 6.9 | 29.9 | 0.0963 | 0 |

### April 2025

Only 6.0% of schools (62 of 1,033) are underserved (RTT $\geq 88.5$ ms and loss $\geq 0.0065$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,033**
- Underserved (top quartile RTT + loss): **62** (6.0%)
- Thresholds: RTT $\geq 88.5$ ms, loss $\geq 0.0065$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 485 | 81.8 | 13.2 | 0.0000 | 31 |
| [AS38442](https://asrank.caida.org/asns/38442) | 386 | 84.4 | 11.6 | 0.0002 | 30 |
| [AS45355](https://asrank.caida.org/asns/45355) | 121 | 108.9 | 9.2 | 0.0007 | 0 |
| [AS138384](https://asrank.caida.org/asns/138384) | 13 | 2.6 | 39.5 | 0.0000 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 12 | 74.3 | 68.4 | 0.0375 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 6 | 47.4 | 9.8 | 0.0000 | 0 |
| [AS9241](https://asrank.caida.org/asns/9241) | 4 | 76.6 | 1.7 | 0.0035 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 3 | 10.3 | 57.8 | 0.0000 | 0 |
| [AS133480](https://asrank.caida.org/asns/133480) | 3 | 199.1 | 13.3 | 0.0301 | 1 |

### May 2025

Only 7.2% of schools (89 of 1,239) are underserved (RTT $\geq 88.6$ ms and loss $\geq 0.0083$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,239**
- Underserved (top quartile RTT + loss): **89** (7.2%)
- Thresholds: RTT $\geq 88.6$ ms, loss $\geq 0.0083$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 528 | 81.7 | 12.8 | 0.0000 | 35 |
| [AS38442](https://asrank.caida.org/asns/38442) | 505 | 84.9 | 14.1 | 0.0004 | 44 |
| [AS45355](https://asrank.caida.org/asns/45355) | 123 | 84.5 | 10.5 | 0.0005 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 64 | 78.9 | 28.3 | 0.0277 | 9 |
| [AS9241](https://asrank.caida.org/asns/9241) | 9 | 77.3 | 1.7 | 0.0032 | 1 |
| [AS135409](https://asrank.caida.org/asns/135409) | 4 | 47.4 | 9.6 | 0.0000 | 0 |
| [AS138384](https://asrank.caida.org/asns/138384) | 3 | 2.6 | 27.8 | 0.0000 | 0 |
| [AS133612](https://asrank.caida.org/asns/133612) | 2 | 12.9 | 33.1 | 0.0000 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 1 | 10.4 | 68.7 | 0.0000 | 0 |

### June 2025

Only 5.9% of schools (88 of 1,483) are underserved (RTT $\geq 91.5$ ms and loss $\geq 0.0145$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,483**
- Underserved (top quartile RTT + loss): **88** (5.9%)
- Thresholds: RTT $\geq 91.5$ ms, loss $\geq 0.0145$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 652 | 85.2 | 13.3 | 0.0000 | 48 |
| [AS38442](https://asrank.caida.org/asns/38442) | 586 | 87.4 | 20.0 | 0.0008 | 35 |
| [AS45355](https://asrank.caida.org/asns/45355) | 122 | 87.0 | 10.6 | 0.0002 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 109 | 77.0 | 53.4 | 0.0447 | 5 |
| [AS9241](https://asrank.caida.org/asns/9241) | 8 | 83.4 | 1.3 | 0.0007 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 4 | 47.5 | 8.9 | 0.0000 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 2 | 10.2 | 77.4 | 0.0000 | 0 |

### July 2025

Only 6.9% of schools (98 of 1,419) are underserved (RTT $\geq 87.8$ ms and loss $\geq 0.0150$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,419**
- Underserved (top quartile RTT + loss): **98** (6.9%)
- Thresholds: RTT $\geq 87.8$ ms, loss $\geq 0.0150$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 610 | 82.1 | 13.3 | 0.0000 | 46 |
| [AS38442](https://asrank.caida.org/asns/38442) | 566 | 84.7 | 19.6 | 0.0006 | 50 |
| [AS45355](https://asrank.caida.org/asns/45355) | 121 | 82.0 | 10.3 | 0.0002 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 111 | 75.6 | 60.4 | 0.0312 | 1 |
| [AS135409](https://asrank.caida.org/asns/135409) | 4 | 47.3 | 9.5 | 0.0000 | 0 |
| [AS9241](https://asrank.caida.org/asns/9241) | 4 | 75.4 | 1.7 | 0.0003 | 0 |
| [AS138384](https://asrank.caida.org/asns/138384) | 2 | 5.5 | 44.4 | 0.0000 | 0 |
| [AS2907](https://asrank.caida.org/asns/2907) | 1 | 10.4 | 84.8 | 0.0000 | 0 |

### August 2025

Only 5.5% of schools (41 of 750) are underserved (RTT $\geq 86.2$ ms and loss $\geq 0.0088$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **750**
- Underserved (top quartile RTT + loss): **41** (5.5%)
- Thresholds: RTT $\geq 86.2$ ms, loss $\geq 0.0088$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS38442](https://asrank.caida.org/asns/38442) | 297 | 85.0 | 20.4 | 0.0007 | 31 |
| [AS4638](https://asrank.caida.org/asns/4638) | 260 | 80.8 | 12.3 | 0.0000 | 6 |
| [AS45355](https://asrank.caida.org/asns/45355) | 121 | 82.1 | 11.3 | 0.0003 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 69 | 74.6 | 53.0 | 0.0352 | 2 |
| [AS135409](https://asrank.caida.org/asns/135409) | 2 | 47.2 | 9.8 | 0.0000 | 0 |
| [AS9241](https://asrank.caida.org/asns/9241) | 1 | 75.8 | 1.3 | 0.0000 | 0 |

### September 2025

Only 5.2% of schools (21 of 402) are underserved (RTT $\geq 89.6$ ms and loss $\geq 0.0043$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **402**
- Underserved (top quartile RTT + loss): **21** (5.2%)
- Thresholds: RTT $\geq 89.6$ ms, loss $\geq 0.0043$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 185 | 85.9 | 13.0 | 0.0000 | 10 |
| [AS45355](https://asrank.caida.org/asns/45355) | 118 | 88.1 | 9.8 | 0.0002 | 5 |
| [AS38442](https://asrank.caida.org/asns/38442) | 50 | 85.4 | 15.8 | 0.0002 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 49 | 75.6 | 72.7 | 0.0228 | 4 |

### October 2025

Only 5.8% of schools (29 of 499) are underserved (RTT $\geq 91.9$ ms and loss $\geq 0.0082$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **499**
- Underserved (top quartile RTT + loss): **29** (5.8%)
- Thresholds: RTT $\geq 91.9$ ms, loss $\geq 0.0082$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 227 | 87.5 | 12.3 | 0.0000 | 13 |
| [AS45355](https://asrank.caida.org/asns/45355) | 120 | 89.9 | 8.8 | 0.0002 | 2 |
| [AS38442](https://asrank.caida.org/asns/38442) | 84 | 89.6 | 16.8 | 0.0017 | 14 |
| [AS14593](https://asrank.caida.org/asns/14593) | 62 | 74.7 | 25.8 | 0.0234 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 4 | 53.8 | 8.4 | 0.0000 | 0 |
| [AS138384](https://asrank.caida.org/asns/138384) | 2 | 6.4 | 63.0 | 0.0000 | 0 |

### November 2025

Only 5.3% of schools (23 of 436) are underserved (RTT $\geq 91.8$ ms and loss $\geq 0.0043$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **436**
- Underserved (top quartile RTT + loss): **23** (5.3%)
- Thresholds: RTT $\geq 91.8$ ms, loss $\geq 0.0043$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 205 | 88.4 | 11.4 | 0.0000 | 10 |
| [AS45355](https://asrank.caida.org/asns/45355) | 120 | 89.8 | 9.9 | 0.0001 | 2 |
| [AS38442](https://asrank.caida.org/asns/38442) | 57 | 89.2 | 12.9 | 0.0004 | 9 |
| [AS14593](https://asrank.caida.org/asns/14593) | 54 | 74.7 | 54.0 | 0.0250 | 2 |

### December 2025

Only 5.2% of schools (16 of 309) are underserved (RTT $\geq 93.4$ ms and loss $\geq 0.0017$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **309**
- Underserved (top quartile RTT + loss): **16** (5.2%)
- Thresholds: RTT $\geq 93.4$ ms, loss $\geq 0.0017$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 123 | 87.2 | 10.7 | 0.0000 | 4 |
| [AS45355](https://asrank.caida.org/asns/45355) | 118 | 90.3 | 7.4 | 0.0003 | 4 |
| [AS38442](https://asrank.caida.org/asns/38442) | 45 | 92.3 | 17.5 | 0.0006 | 7 |
| [AS14593](https://asrank.caida.org/asns/14593) | 20 | 76.0 | 42.8 | 0.0273 | 1 |
| [AS1221](https://asrank.caida.org/asns/1221) | 1 | 18.2 | 11.1 | 0.1800 | 0 |
| [AS4764](https://asrank.caida.org/asns/4764) | 1 | 17.7 | 369.0 | 0.0078 | 0 |
| [AS38195](https://asrank.caida.org/asns/38195) | 1 | 8.6 | 32.1 | 0.0001 | 0 |

### January 2026

Only 7.2% of schools (29 of 402) are underserved (RTT $\geq 93.0$ ms and loss $\geq 0.0036$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **402**
- Underserved (top quartile RTT + loss): **29** (7.2%)
- Thresholds: RTT $\geq 93.0$ ms, loss $\geq 0.0036$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 151 | 87.8 | 12.0 | 0.0000 | 12 |
| [AS45355](https://asrank.caida.org/asns/45355) | 118 | 89.1 | 10.8 | 0.0002 | 1 |
| [AS38442](https://asrank.caida.org/asns/38442) | 103 | 91.3 | 17.3 | 0.0006 | 16 |
| [AS14593](https://asrank.caida.org/asns/14593) | 23 | 71.8 | 63.6 | 0.0376 | 0 |
| [AS16509](https://asrank.caida.org/asns/16509) | 7 | 25.5 | 32.5 | 0.0011 | 0 |

### February 2026

Only 5.0% of schools (29 of 577) are underserved (RTT $\geq 93.5$ ms and loss $\geq 0.0160$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **577**
- Underserved (top quartile RTT + loss): **29** (5.0%)
- Thresholds: RTT $\geq 93.5$ ms, loss $\geq 0.0160$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 241 | 88.3 | 12.8 | 0.0000 | 24 |
| [AS38442](https://asrank.caida.org/asns/38442) | 158 | 91.6 | 19.4 | 0.0009 | 4 |
| [AS45355](https://asrank.caida.org/asns/45355) | 118 | 90.7 | 7.6 | 0.0002 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 60 | 74.7 | 58.4 | 0.0389 | 0 |

### March 2026

Only 4.9% of schools (29 of 590) are underserved (RTT $\geq 93.9$ ms and loss $\geq 0.0164$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **590**
- Underserved (top quartile RTT + loss): **29** (4.9%)
- Thresholds: RTT $\geq 93.9$ ms, loss $\geq 0.0164$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 250 | 88.4 | 11.9 | 0.0000 | 17 |
| [AS38442](https://asrank.caida.org/asns/38442) | 162 | 91.6 | 19.7 | 0.0008 | 10 |
| [AS45355](https://asrank.caida.org/asns/45355) | 120 | 90.6 | 7.9 | 0.0002 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 57 | 75.7 | 57.6 | 0.0400 | 1 |
| [AS135409](https://asrank.caida.org/asns/135409) | 1 | 51.1 | 9.2 | 0.0000 | 0 |

### April 2026

Only 5.0% of schools (25 of 498) are underserved (RTT $\geq 93.2$ ms and loss $\geq 0.0069$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **498**
- Underserved (top quartile RTT + loss): **25** (5.0%)
- Thresholds: RTT $\geq 93.2$ ms, loss $\geq 0.0069$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 216 | 88.5 | 11.4 | 0.0000 | 16 |
| [AS45355](https://asrank.caida.org/asns/45355) | 118 | 90.1 | 8.4 | 0.0004 | 3 |
| [AS38442](https://asrank.caida.org/asns/38442) | 117 | 90.8 | 22.9 | 0.0002 | 5 |
| [AS14593](https://asrank.caida.org/asns/14593) | 47 | 73.8 | 51.1 | 0.0537 | 1 |

### May 2026

Only 6.5% of schools (26 of 397) are underserved (RTT $\geq 92.9$ ms and loss $\geq 0.0067$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **397**
- Underserved (top quartile RTT + loss): **26** (6.5%)
- Thresholds: RTT $\geq 92.9$ ms, loss $\geq 0.0067$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 162 | 88.6 | 10.9 | 0.0000 | 15 |
| [AS45355](https://asrank.caida.org/asns/45355) | 115 | 88.9 | 12.0 | 0.0004 | 5 |
| [AS38442](https://asrank.caida.org/asns/38442) | 86 | 91.3 | 17.5 | 0.0003 | 5 |
| [AS14593](https://asrank.caida.org/asns/14593) | 33 | 71.8 | 49.8 | 0.0229 | 1 |
| [AS136921](https://asrank.caida.org/asns/136921) | 1 | 73.2 | 42.2 | 0.0212 | 0 |

### June 2026

Only 5.6% of schools (28 of 502) are underserved (RTT $\geq 92.9$ ms and loss $\geq 0.0140$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **502**
- Underserved (top quartile RTT + loss): **28** (5.6%)
- Thresholds: RTT $\geq 92.9$ ms, loss $\geq 0.0140$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 210 | 87.9 | 12.6 | 0.0000 | 18 |
| [AS38442](https://asrank.caida.org/asns/38442) | 126 | 90.6 | 20.1 | 0.0003 | 6 |
| [AS45355](https://asrank.caida.org/asns/45355) | 112 | 89.4 | 10.2 | 0.0004 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 54 | 67.5 | 53.4 | 0.0677 | 0 |

### July 2026

Only 5.2% of schools (30 of 577) are underserved (RTT $\geq 94.3$ ms and loss $\geq 0.0139$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **577**
- Underserved (top quartile RTT + loss): **30** (5.2%)
- Thresholds: RTT $\geq 94.3$ ms, loss $\geq 0.0139$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 238 | 88.3 | 11.8 | 0.0000 | 25 |
| [AS38442](https://asrank.caida.org/asns/38442) | 164 | 91.4 | 17.0 | 0.0003 | 4 |
| [AS45355](https://asrank.caida.org/asns/45355) | 114 | 89.1 | 12.7 | 0.0006 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 60 | 67.8 | 53.5 | 0.0766 | 1 |
| [AS135409](https://asrank.caida.org/asns/135409) | 1 | 18.3 | 24.4 | 0.0000 | 0 |

### August 2026

Only 5.1% of schools (22 of 428) are underserved (RTT $\geq 92.5$ ms and loss $\geq 0.0070$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **428**
- Underserved (top quartile RTT + loss): **22** (5.1%)
- Thresholds: RTT $\geq 92.5$ ms, loss $\geq 0.0070$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 167 | 88.2 | 11.2 | 0.0000 | 13 |
| [AS45355](https://asrank.caida.org/asns/45355) | 108 | 88.9 | 14.0 | 0.0005 | 5 |
| [AS38442](https://asrank.caida.org/asns/38442) | 103 | 91.0 | 19.3 | 0.0003 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 42 | 68.6 | 48.5 | 0.0477 | 0 |
| [AS9241](https://asrank.caida.org/asns/9241) | 5 | 72.2 | 1.8 | 0.0000 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 2 | 36.1 | 17.0 | 0.0000 | 0 |
| [AS136921](https://asrank.caida.org/asns/136921) | 1 | 73.3 | 121.4 | 0.0005 | 0 |

### September 2026

Only 4.9% of schools (25 of 506) are underserved (RTT $\geq 91.7$ ms and loss $\geq 0.0108$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **506**
- Underserved (top quartile RTT + loss): **25** (4.9%)
- Thresholds: RTT $\geq 91.7$ ms, loss $\geq 0.0108$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 204 | 88.0 | 11.1 | 0.0000 | 18 |
| [AS45355](https://asrank.caida.org/asns/45355) | 113 | 88.3 | 12.4 | 0.0003 | 3 |
| [AS38442](https://asrank.caida.org/asns/38442) | 108 | 90.5 | 21.3 | 0.0002 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 76 | 68.8 | 62.2 | 0.0168 | 1 |
| [AS135409](https://asrank.caida.org/asns/135409) | 2 | 381.5 | 4.2 | 0.0000 | 0 |
| [AS9241](https://asrank.caida.org/asns/9241) | 1 | 79.8 | 1.9 | 0.0000 | 0 |
| [AS136921](https://asrank.caida.org/asns/136921) | 1 | 73.8 | 82.4 | 0.0004 | 0 |
| [AS141470](https://asrank.caida.org/asns/141470) | 1 | 75.2 | 77.8 | 0.0539 | 0 |

### October 2026

Only 5.6% of schools (34 of 602) are underserved (RTT $\geq 92.2$ ms and loss $\geq 0.0135$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **602**
- Underserved (top quartile RTT + loss): **34** (5.6%)
- Thresholds: RTT $\geq 92.2$ ms, loss $\geq 0.0135$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 209 | 87.2 | 11.0 | 0.0000 | 20 |
| [AS38442](https://asrank.caida.org/asns/38442) | 173 | 91.3 | 17.3 | 0.0000 | 5 |
| [AS45355](https://asrank.caida.org/asns/45355) | 112 | 88.6 | 12.9 | 0.0004 | 9 |
| [AS14593](https://asrank.caida.org/asns/14593) | 104 | 68.4 | 53.0 | 0.0199 | 0 |
| [AS9241](https://asrank.caida.org/asns/9241) | 2 | 74.1 | 1.5 | 0.0000 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 2 | 182.3 | 8.0 | 0.0000 | 0 |

### November 2026

Only 5.1% of schools (38 of 751) are underserved (RTT $\geq 92.9$ ms and loss $\geq 0.0147$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **751**
- Underserved (top quartile RTT + loss): **38** (5.1%)
- Thresholds: RTT $\geq 92.9$ ms, loss $\geq 0.0147$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS4638](https://asrank.caida.org/asns/4638) | 279 | 87.0 | 11.9 | 0.0000 | 22 |
| [AS38442](https://asrank.caida.org/asns/38442) | 210 | 92.8 | 15.7 | 0.0004 | 12 |
| [AS14593](https://asrank.caida.org/asns/14593) | 143 | 70.7 | 45.5 | 0.0250 | 2 |
| [AS45355](https://asrank.caida.org/asns/45355) | 111 | 88.5 | 12.4 | 0.0006 | 2 |
| [AS9241](https://asrank.caida.org/asns/9241) | 6 | 77.2 | 1.7 | 0.0006 | 0 |
| [AS135409](https://asrank.caida.org/asns/135409) | 2 | 53.7 | 8.8 | 0.0000 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 16,890 of 17,718 traceroutes (95.3%) were attributed to a school, covering 353 of 401 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 3355 client IPs carry 353 schools: counting IPs overstates the school count by $9.50\times$. 507 IPs (15.1%) serve more than one school (up to 33), and 330 schools (93.5%) appear on more than one IP (up to 65). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 334 schools with at least 5 attributed tests, median RTT across schools is 88 ms and 17 (5.1%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 99.7% of their tests on average, and take a median of 1 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 25% of the variance in school median RTT (log scale; 5 ISPs, 333 schools), leaving 75% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.07$ | $0.182$ | 334 | no |
| AS path length vs median RTT | $-0.67$ | $<10^{-4}$ | 334 | yes |
| Transit countries vs median RTT | $-0.04$ | $0.509$ | 334 | no |
| Path churn vs median loss | $+0.25$ | $<10^{-4}$ | 334 | yes |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 4 distinct IXPs; 16,846 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 13,990 | 82.8% | 306 | Telecom Fiji Limited ([AS4638](https://asrank.caida.org/asns/4638)), Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) |
| [AKL-IX (Auckland NZ)](https://www.peeringdb.com/search?q=AKL-IX%20%28Auckland%20NZ%29) | 2,649 | 15.7% | 69 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [WLG-IX (Wellington NZ)](https://www.peeringdb.com/search?q=WLG-IX%20%28Wellington%20NZ%29) | 134 | 0.8% | 49 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [IX Australia Sydney (NSW-IX)](https://www.peeringdb.com/search?q=IX%20Australia%20Sydney%20%28NSW-IX%29) | 73 | 0.4% | 1 | Fiji International Telecomunications Ltd ([AS9241](https://asrank.caida.org/asns/9241)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `c9bfe26a` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 19 | 714 | 0.1 | 0.053 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 | yes |
| `553dd831` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 57 | 550 | 0.1 | 0.065 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 | yes |
| `1112c65a` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 29 | 500 | 0.2 | 0.011 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |
| `cd34b22a` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 6 | 408 | 0.3 | 0.108 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 | yes |
| `cb3f307b` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 52 | 297 | 0.3 | 0.006 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |
| `1bcb21e1` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 10 | 273 | 0.3 | 0.006 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |
| `e272c05a` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 21 | 208 | 0.4 | 0.015 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |
| `6d0e032a` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 9 | 181 | 0.7 | 0.002 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |
| `1fdb66a3` | Digicel Pacific Ltd ([AS45355](https://asrank.caida.org/asns/45355)) | Suva-Central-FJ | 31 | 142 | 0.2 | 0.011 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |
| `ba1eb1af` | Vodafone Fiji Limited ([AS38442](https://asrank.caida.org/asns/38442)) | Nandi-Western-FJ | 11 | 136 | 0.4 | 0.006 | 100% | [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 2 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Digicel Pacific Ltd | [AS45355](https://asrank.caida.org/asns/45355) | 102 | 88 | 4 | 100% ± 0% | 5 |
| Telecom Fiji Limited | [AS4638](https://asrank.caida.org/asns/4638) | 94 | 87 | 8 | 99% ± 6% | 8 |
| Vodafone Fiji Limited | [AS38442](https://asrank.caida.org/asns/38442) | 76 | 93 | 8 | 100% ± 0% | 4 |
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 57 | 69 | 8 | 100% ± 0% | 0 |
| Kacific Broadband Satellites Pte Ltd | [AS135409](https://asrank.caida.org/asns/135409) | 4 | 54 | 0 | 100% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 8,406 of 16,890 attributed tests (49.8%) reported a Wi-Fi link, across 196 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **26% of Wi-Fi tests (2,210, across 87 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.08 km from the school GIGA has registered, but 1 km at the 90th percentile and 94 km at worst, with 392 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 184 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 123 | 67% |
| Generation | 802.11ac | 55 | 30% |
| Generation | 802.11ax | 6 | 3% |
| Band | 2.4 GHz | 122 | 66% |
| Band | 5 GHz | 62 | 34% |
| Security | WPA2 | 174 | 95% |
| Security | Open | 8 | 4% |
| Security | WPA3 | 1 | 1% |
| Security | WPA/WEP (legacy) | 1 | 1% |

9 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 12.7 Mb/s — a ratio of 0.08. Only 4.1% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

63 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.02$ | $0.819$ | 184 | no |
| Signal strength vs RTT | $+0.10$ | $0.171$ | 184 | no |
| Signal strength vs loss | $-0.21$ | $0.005$ | 184 | yes |
| Radio rate vs throughput | $+0.41$ | $<10^{-4}$ | 184 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 14% (2 groups, 184 schools); Wi-Fi generation explains 17% (3 groups, 184 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 122 | 10.6 | 127 | -54 | 89 |
| 5 GHz | 62 | 28.2 | 433 | -53 | 87 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 123 | 10.9 | 124 | 89 |
| 802.11ac | 55 | 23.5 | 433 | 88 |
| 802.11ax | 6 | 117.8 | 870 | 70 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **179.2 ms** between the best hour (04:00, 47.5 ms) and the worst (02:00, 226.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (938 tests); quietest: 04:00 (3)
- Median RTT: best at 04:00 (47.5 ms), worst at 02:00 (226.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,295 | 84.7 | 12.3 | 0.0005 |
| Tuesday | 1,301 | 86.0 | 13.2 | 0.0002 |
| Wednesday | 1,166 | 85.9 | 14.0 | 0.0002 |
| Thursday | 1,119 | 83.5 | 13.9 | 0.0003 |
| Friday | 1,005 | 82.4 | 14.8 | 0.0002 |
| Saturday | 222 | 85.9 | 8.1 | 0.0000 |
| Sunday | 235 | 87.5 | 7.6 | 0.0000 |

- Tests/day: mean=423, min=20, max=1,112
- IPs/day: mean=80

### February 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **138.8 ms** between the best hour (22:00, 78.1 ms) and the worst (02:00, 216.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,852 tests); quietest: 02:00 (36)
- Median RTT: best at 22:00 (78.1 ms), worst at 02:00 (216.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,074 | 84.7 | 14.1 | 0.0003 |
| Tuesday | 4,929 | 84.7 | 15.0 | 0.0002 |
| Wednesday | 4,682 | 85.2 | 15.3 | 0.0003 |
| Thursday | 4,818 | 85.4 | 14.4 | 0.0004 |
| Friday | 4,031 | 84.7 | 15.3 | 0.0002 |
| Saturday | 991 | 85.1 | 7.9 | 0.0000 |
| Sunday | 1,002 | 87.7 | 7.8 | 0.0001 |

- Tests/day: mean=709, min=3, max=1,552
- IPs/day: mean=107

### March 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **78.2 ms** between the best hour (22:00, 14.3 ms) and the worst (19:00, 92.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (6,734 tests); quietest: 04:00 (52)
- Median RTT: best at 22:00 (14.3 ms), worst at 19:00 (92.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8,057 | 87.3 | 13.2 | 0.0002 |
| Tuesday | 7,417 | 88.0 | 12.3 | 0.0003 |
| Wednesday | 7,413 | 88.2 | 13.2 | 0.0002 |
| Thursday | 6,662 | 87.4 | 13.2 | 0.0003 |
| Friday | 5,936 | 87.8 | 14.3 | 0.0005 |
| Saturday | 1,302 | 86.2 | 8.7 | 0.0008 |
| Sunday | 1,336 | 86.4 | 8.6 | 0.0002 |

- Tests/day: mean=978, min=5, max=2,526
- IPs/day: mean=110

### April 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **196.5 ms** between the best hour (22:00, 2.6 ms) and the worst (05:00, 199.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (6,879 tests); quietest: 03:00 (24)
- Median RTT: best at 22:00 (2.6 ms), worst at 05:00 (199.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,950 | 86.8 | 11.1 | 0.0002 |
| Tuesday | 7,018 | 87.4 | 12.2 | 0.0003 |
| Wednesday | 7,353 | 86.9 | 11.4 | 0.0002 |
| Thursday | 7,190 | 87.6 | 11.6 | 0.0002 |
| Friday | 4,218 | 87.5 | 12.5 | 0.0002 |
| Saturday | 829 | 86.0 | 8.4 | 0.0000 |
| Sunday | 892 | 89.0 | 5.9 | 0.0002 |

- Tests/day: mean=880, min=2, max=2,877
- IPs/day: mean=114

### May 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (8.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (8,403 tests); quietest: 04:00 (18)
- Median RTT: best at 03:00 (79.0 ms), worst at 20:00 (87.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7,738 | 83.7 | 12.8 | 0.0002 |
| Tuesday | 8,664 | 82.5 | 13.4 | 0.0001 |
| Wednesday | 8,269 | 82.4 | 13.7 | 0.0001 |
| Thursday | 7,924 | 82.9 | 13.2 | 0.0002 |
| Friday | 6,745 | 83.5 | 13.1 | 0.0002 |
| Saturday | 972 | 84.6 | 14.2 | 0.0010 |
| Sunday | 1,132 | 83.7 | 8.7 | 0.0002 |

- Tests/day: mean=1,091, min=30, max=3,387
- IPs/day: mean=121

### June 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (9.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (12,574 tests); quietest: 02:00 (31)
- Median RTT: best at 01:00 (80.6 ms), worst at 20:00 (90.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10,631 | 86.2 | 12.7 | 0.0002 |
| Tuesday | 10,546 | 86.2 | 13.8 | 0.0002 |
| Wednesday | 9,877 | 84.3 | 13.9 | 0.0002 |
| Thursday | 9,829 | 85.1 | 13.2 | 0.0002 |
| Friday | 8,526 | 85.2 | 13.8 | 0.0001 |
| Saturday | 1,381 | 84.7 | 9.5 | 0.0002 |
| Sunday | 1,322 | 87.9 | 8.9 | 0.0004 |

- Tests/day: mean=1,371, min=4, max=3,304
- IPs/day: mean=150

### July 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (11.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (10,941 tests); quietest: 02:00 (37)
- Median RTT: best at 01:00 (78.9 ms), worst at 21:00 (89.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 9,012 | 81.8 | 12.8 | 0.0001 |
| Tuesday | 11,334 | 82.2 | 13.7 | 0.0001 |
| Wednesday | 10,189 | 82.2 | 13.5 | 0.0002 |
| Thursday | 7,989 | 81.7 | 13.8 | 0.0001 |
| Friday | 7,216 | 81.6 | 13.9 | 0.0001 |
| Saturday | 1,016 | 82.0 | 12.5 | 0.0017 |
| Sunday | 1,116 | 84.0 | 10.1 | 0.0034 |

- Tests/day: mean=1,330, min=90, max=3,084
- IPs/day: mean=177

### August 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (10.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,488 tests); quietest: 04:00 (9)
- Median RTT: best at 05:00 (79.8 ms), worst at 04:00 (90.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,272 | 81.9 | 14.5 | 0.0001 |
| Tuesday | 3,044 | 82.3 | 14.6 | 0.0001 |
| Wednesday | 3,092 | 82.8 | 13.0 | 0.0001 |
| Thursday | 3,004 | 82.0 | 14.5 | 0.0001 |
| Friday | 2,762 | 81.9 | 14.8 | 0.0001 |
| Saturday | 482 | 83.5 | 11.2 | 0.0022 |
| Sunday | 545 | 83.6 | 5.8 | 0.0031 |

- Tests/day: mean=415, min=55, max=1,102
- IPs/day: mean=138

### September 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (11.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,710 tests); quietest: 01:00 (6)
- Median RTT: best at 23:00 (80.7 ms), worst at 20:00 (92.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,410 | 86.9 | 12.3 | 0.0001 |
| Tuesday | 1,721 | 85.3 | 13.0 | 0.0001 |
| Wednesday | 1,903 | 86.6 | 13.8 | 0.0000 |
| Thursday | 1,512 | 86.5 | 13.4 | 0.0001 |
| Friday | 1,492 | 87.6 | 14.3 | 0.0000 |
| Saturday | 254 | 85.2 | 10.3 | 0.0001 |
| Sunday | 252 | 87.3 | 6.4 | 0.0012 |

- Tests/day: mean=276, min=43, max=480
- IPs/day: mean=107

### October 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (5.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,255 tests); quietest: 02:00 (5)
- Median RTT: best at 01:00 (85.4 ms), worst at 22:00 (91.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,033 | 88.5 | 11.9 | 0.0000 |
| Tuesday | 1,711 | 88.0 | 12.6 | 0.0001 |
| Wednesday | 2,235 | 88.4 | 11.2 | 0.0001 |
| Thursday | 2,554 | 88.4 | 12.8 | 0.0001 |
| Friday | 1,967 | 88.6 | 12.5 | 0.0001 |
| Saturday | 310 | 89.3 | 12.8 | 0.0002 |
| Sunday | 282 | 89.1 | 11.1 | 0.0011 |

- Tests/day: mean=347, min=31, max=701
- IPs/day: mean=130

### November 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (6.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,237 tests); quietest: 02:00 (7)
- Median RTT: best at 01:00 (86.7 ms), worst at 21:00 (93.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,421 | 88.4 | 11.3 | 0.0001 |
| Tuesday | 1,796 | 88.9 | 12.9 | 0.0000 |
| Wednesday | 1,796 | 88.5 | 12.4 | 0.0001 |
| Thursday | 1,712 | 88.3 | 13.3 | 0.0000 |
| Friday | 1,720 | 88.0 | 12.5 | 0.0000 |
| Saturday | 294 | 89.3 | 10.9 | 0.0003 |
| Sunday | 403 | 89.9 | 7.9 | 0.0004 |

- Tests/day: mean=327, min=45, max=562
- IPs/day: mean=125

### December 2025

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (9.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,002 tests); quietest: 03:00 (10)
- Median RTT: best at 01:00 (86.1 ms), worst at 04:00 (95.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,083 | 89.9 | 10.7 | 0.0002 |
| Tuesday | 1,333 | 89.1 | 11.4 | 0.0002 |
| Wednesday | 1,228 | 89.3 | 11.6 | 0.0002 |
| Thursday | 1,126 | 89.5 | 12.5 | 0.0001 |
| Friday | 1,132 | 88.7 | 12.8 | 0.0002 |
| Saturday | 337 | 90.9 | 9.0 | 0.0004 |
| Sunday | 374 | 91.1 | 5.9 | 0.0012 |

- Tests/day: mean=170, min=3, max=468
- IPs/day: mean=75

### January 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **166.7 ms** between the best hour (21:00, 30.5 ms) and the worst (04:00, 197.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,368 tests); quietest: 03:00 (29)
- Median RTT: best at 21:00 (30.5 ms), worst at 04:00 (197.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,603 | 88.1 | 14.1 | 0.0001 |
| Tuesday | 1,727 | 88.1 | 15.2 | 0.0001 |
| Wednesday | 1,719 | 88.2 | 14.7 | 0.0001 |
| Thursday | 1,733 | 88.0 | 15.0 | 0.0003 |
| Friday | 1,851 | 88.3 | 15.0 | 0.0004 |
| Saturday | 646 | 88.2 | 17.5 | 0.0009 |
| Sunday | 569 | 88.4 | 15.4 | 0.0005 |

- Tests/day: mean=253, min=15, max=734
- IPs/day: mean=97

### February 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **20.4 ms** between the best hour (01:00, 75.0 ms) and the worst (21:00, 95.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,528 tests); quietest: 03:00 (7)
- Median RTT: best at 01:00 (75.0 ms), worst at 21:00 (95.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,470 | 89.7 | 13.8 | 0.0002 |
| Tuesday | 2,416 | 90.1 | 13.8 | 0.0002 |
| Wednesday | 2,448 | 89.8 | 14.1 | 0.0002 |
| Thursday | 2,463 | 90.1 | 13.0 | 0.0003 |
| Friday | 2,277 | 89.5 | 14.3 | 0.0002 |
| Saturday | 451 | 91.7 | 10.7 | 0.0004 |
| Sunday | 459 | 91.9 | 8.4 | 0.0010 |

- Tests/day: mean=433, min=2, max=639
- IPs/day: mean=177

### March 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (13.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,728 tests); quietest: 03:00 (8)
- Median RTT: best at 01:00 (80.3 ms), worst at 20:00 (93.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,637 | 90.0 | 12.8 | 0.0003 |
| Tuesday | 3,051 | 89.8 | 12.7 | 0.0003 |
| Wednesday | 2,599 | 89.4 | 13.7 | 0.0001 |
| Thursday | 2,299 | 89.8 | 12.9 | 0.0002 |
| Friday | 2,056 | 90.0 | 13.3 | 0.0003 |
| Saturday | 407 | 90.7 | 12.4 | 0.0006 |
| Sunday | 528 | 90.6 | 9.1 | 0.0016 |

- Tests/day: mean=357, min=3, max=631
- IPs/day: mean=147

### April 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (16.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,174 tests); quietest: 03:00 (9)
- Median RTT: best at 01:00 (84.5 ms), worst at 22:00 (101.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,994 | 89.8 | 13.1 | 0.0004 |
| Tuesday | 1,940 | 89.5 | 13.1 | 0.0002 |
| Wednesday | 2,112 | 89.1 | 13.2 | 0.0002 |
| Thursday | 2,492 | 89.5 | 13.2 | 0.0002 |
| Friday | 1,890 | 89.2 | 14.1 | 0.0004 |
| Saturday | 346 | 90.5 | 16.1 | 0.0019 |
| Sunday | 417 | 93.6 | 10.2 | 0.0025 |

- Tests/day: mean=361, min=65, max=673
- IPs/day: mean=150

### May 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **23.6 ms** between the best hour (01:00, 75.4 ms) and the worst (22:00, 99.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,511 tests); quietest: 02:00 (4)
- Median RTT: best at 01:00 (75.4 ms), worst at 22:00 (99.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,990 | 89.1 | 12.3 | 0.0003 |
| Tuesday | 1,613 | 89.0 | 13.4 | 0.0002 |
| Wednesday | 1,722 | 88.7 | 12.1 | 0.0002 |
| Thursday | 1,429 | 88.5 | 13.8 | 0.0002 |
| Friday | 925 | 88.6 | 15.3 | 0.0003 |
| Saturday | 306 | 89.6 | 14.0 | 0.0016 |
| Sunday | 373 | 90.2 | 11.2 | 0.0017 |

- Tests/day: mean=226, min=1, max=691
- IPs/day: mean=99

### June 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **23.0 ms** between the best hour (01:00, 72.3 ms) and the worst (20:00, 95.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,679 tests); quietest: 02:00 (4)
- Median RTT: best at 01:00 (72.3 ms), worst at 20:00 (95.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,454 | 89.5 | 12.6 | 0.0004 |
| Tuesday | 2,356 | 88.9 | 13.8 | 0.0003 |
| Wednesday | 2,548 | 88.7 | 14.3 | 0.0004 |
| Thursday | 2,105 | 89.1 | 13.2 | 0.0003 |
| Friday | 1,686 | 88.4 | 15.3 | 0.0003 |
| Saturday | 283 | 88.0 | 16.5 | 0.0020 |
| Sunday | 311 | 91.4 | 12.5 | 0.0041 |

- Tests/day: mean=367, min=3, max=587
- IPs/day: mean=169

### July 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **24.9 ms** between the best hour (01:00, 70.9 ms) and the worst (02:00, 95.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,247 tests); quietest: 02:00 (11)
- Median RTT: best at 01:00 (70.9 ms), worst at 02:00 (95.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,360 | 89.3 | 13.7 | 0.0005 |
| Tuesday | 2,697 | 88.7 | 14.6 | 0.0004 |
| Wednesday | 2,729 | 88.9 | 13.6 | 0.0003 |
| Thursday | 2,982 | 89.2 | 14.2 | 0.0004 |
| Friday | 2,377 | 88.8 | 15.5 | 0.0004 |
| Saturday | 353 | 88.1 | 15.4 | 0.0035 |
| Sunday | 335 | 91.0 | 9.3 | 0.0038 |

- Tests/day: mean=384, min=1, max=1,056
- IPs/day: mean=157

### August 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (17.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,979 tests); quietest: 04:00 (2)
- Median RTT: best at 07:00 (87.0 ms), worst at 04:00 (104.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,992 | 88.6 | 13.3 | 0.0003 |
| Tuesday | 1,942 | 88.5 | 16.0 | 0.0003 |
| Wednesday | 1,676 | 89.5 | 13.3 | 0.0003 |
| Thursday | 1,698 | 88.9 | 14.4 | 0.0003 |
| Friday | 1,591 | 88.5 | 14.3 | 0.0003 |
| Saturday | 294 | 91.6 | 8.6 | 0.0007 |
| Sunday | 341 | 93.1 | 7.3 | 0.0017 |

- Tests/day: mean=251, min=1, max=583
- IPs/day: mean=112

### September 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (17.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,570 tests); quietest: 03:00 (8)
- Median RTT: best at 04:00 (86.5 ms), worst at 02:00 (104.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,405 | 88.6 | 14.1 | 0.0002 |
| Tuesday | 2,539 | 88.5 | 14.2 | 0.0002 |
| Wednesday | 2,603 | 88.6 | 14.6 | 0.0003 |
| Thursday | 2,303 | 88.5 | 14.0 | 0.0001 |
| Friday | 1,771 | 88.3 | 15.7 | 0.0002 |
| Saturday | 356 | 89.8 | 11.3 | 0.0003 |
| Sunday | 358 | 91.3 | 7.3 | 0.0008 |

- Tests/day: mean=352, min=1, max=784
- IPs/day: mean=153

### October 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

There is a pronounced diurnal RTT swing of **20.9 ms** between the best hour (01:00, 75.0 ms) and the worst (05:00, 96.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,982 tests); quietest: 01:00 (10)
- Median RTT: best at 01:00 (75.0 ms), worst at 05:00 (96.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,172 | 87.7 | 14.9 | 0.0001 |
| Tuesday | 2,823 | 88.1 | 15.2 | 0.0003 |
| Wednesday | 2,838 | 87.9 | 14.3 | 0.0002 |
| Thursday | 2,912 | 87.9 | 14.9 | 0.0002 |
| Friday | 3,141 | 87.7 | 15.4 | 0.0002 |
| Saturday | 482 | 88.7 | 12.7 | 0.0004 |
| Sunday | 427 | 89.5 | 9.1 | 0.0014 |

- Tests/day: mean=411, min=3, max=764
- IPs/day: mean=157

### November 2026

_Day-of-week and hour-of-day are in local time (Pacific/Fiji)._

RTT variation across the day is modest (12.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,552 tests); quietest: 02:00 (10)
- Median RTT: best at 02:00 (83.1 ms), worst at 22:00 (95.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,511 | 88.1 | 14.4 | 0.0005 |
| Tuesday | 3,863 | 87.9 | 14.4 | 0.0006 |
| Wednesday | 3,197 | 87.6 | 14.9 | 0.0005 |
| Thursday | 3,174 | 87.6 | 15.6 | 0.0007 |
| Friday | 2,990 | 88.0 | 15.0 | 0.0005 |
| Saturday | 463 | 88.4 | 14.7 | 0.0009 |
| Sunday | 520 | 89.1 | 12.6 | 0.0018 |

- Tests/day: mean=537, min=1, max=988
- IPs/day: mean=201

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 16.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 16.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 15.4% | 6,003 |
| hnd02 | 100.0% | 18 |
| kix02 | 100.0% | 65 |
| sin01 | 0.0% | 6 |
| wlg02 (Wellington) | 13.5% | 251 |

The median detour ratio $\rho = 2.98$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.65$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.65, median=2.98
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 5.74 | 2.98 | 6,003 |
| hnd02 | 3.57 | 1.00 | 18 |
| kix02 | 1.61 | 1.16 | 65 |
| sin01 | 1.05 | 1.05 | 6 |
| wlg02 (Wellington) | 4.88 | 2.26 | 251 |

Path stability is high: 99.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 429
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 634 / 6,343 measurements have a reverse traceroute (10.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### February 2025

Reachability is low at 20.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 19.3% | 23,776 |
| hnd02 | 100.0% | 107 |
| kix02 | 100.0% | 102 |
| mel02 | 100.0% | 12 |
| slc02 | 0.0% | 50 |
| syd03 | 99.2% | 262 |
| syd08 | 75.0% | 40 |
| wlg02 (Wellington) | 16.6% | 1,178 |

The median detour ratio $\rho = 2.98$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.40$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.40, median=2.98
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 5.56 | 2.98 | 23,776 |
| hnd02 | 1.28 | 1.00 | 107 |
| kix02 | 1.57 | 1.13 | 102 |
| mel02 | 1.04 | 1.06 | 12 |
| slc02 | 1.00 | 1.00 | 50 |
| syd03 | 1.25 | 1.00 | 262 |
| syd08 | 1.00 | 1.00 | 40 |
| wlg02 (Wellington) | 4.36 | 2.26 | 1,178 |

Path stability is high: 97.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,314
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 97.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,710 / 25,527 measurements have a reverse traceroute (10.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### March 2025

Reachability is low at 19.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 19.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 19.1% | 35,811 |
| del02 | 0.0% | 112 |
| del04 | 0.0% | 24 |
| hnd02 | 86.3% | 153 |
| kix02 | 100.0% | 114 |
| slc02 | 0.0% | 185 |
| syd03 | 95.3% | 107 |
| syd08 | 100.0% | 15 |
| wlg02 (Wellington) | 15.7% | 1,602 |

The median detour ratio $\rho = 2.98$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.74$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.74, median=2.98
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 5.87 | 2.98 | 35,811 |
| del02 | 1.05 | 1.05 | 112 |
| del04 | 1.05 | 1.05 | 24 |
| hnd02 | 1.21 | 1.00 | 153 |
| kix02 | 1.09 | 1.00 | 114 |
| slc02 | 2.64 | 3.10 | 185 |
| syd03 | 1.21 | 1.02 | 107 |
| syd08 | 1.04 | 1.05 | 15 |
| wlg02 (Wellington) | 4.68 | 2.26 | 1,602 |

Path stability is high: 96.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,472
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,538 / 38,123 measurements have a reverse traceroute (6.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### April 2025

Reachability is low at 23.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 23.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 22.7% | 31,552 |
| hnd02 | 100.0% | 240 |
| hnd07 | 100.0% | 7 |
| icn02 | 100.0% | 6 |
| kix02 | 100.0% | 118 |
| syd54825 | 92.3% | 13 |
| wlg02 (Wellington) | 21.8% | 1,514 |

The median detour ratio $\rho = 2.99$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.06$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.06, median=2.99
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 5.92 | 2.99 | 31,552 |
| hnd02 | 4.41 | 1.03 | 240 |
| hnd07 | 1.03 | 1.03 | 7 |
| icn02 | 1.01 | 1.00 | 6 |
| kix02 | 1.32 | 1.02 | 118 |
| syd54825 | 1.02 | 1.02 | 13 |
| wlg02 (Wellington) | 9.73 | 10.92 | 1,514 |

Path stability is high: 99.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,498
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,514 / 33,450 measurements have a reverse traceroute (7.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.0

### May 2025

Reachability is low at 26.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 26.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 26.5% | 39,627 |
| hnd02 | 100.0% | 52 |
| hnd07 | 100.0% | 9 |
| kix02 | 100.0% | 16 |
| syd03 | 0.0% | 11 |
| syd54825 | 0.0% | 6 |
| wlg02 (Wellington) | 26.3% | 1,723 |

The median detour ratio $\rho = 2.99$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.23, median=2.99
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 3.91 | 2.99 | 39,627 |
| hnd02 | 1.22 | 1.00 | 52 |
| hnd07 | 1.01 | 1.00 | 9 |
| kix02 | 1.30 | 1.06 | 16 |
| syd03 | 116.00 | 159.13 | 11 |
| syd54825 | 3.57 | 3.57 | 6 |
| wlg02 (Wellington) | 11.15 | 10.92 | 1,723 |

Path stability is high: 91.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,704
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 91.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,841 / 41,444 measurements have a reverse traceroute (4.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### June 2025

Reachability is low at 29.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 29.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 29.2% | 49,806 |
| hnd02 | 100.0% | 27 |
| kix02 | 100.0% | 6 |
| wlg02 (Wellington) | 24.8% | 2,273 |

The median detour ratio $\rho = 2.62$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.63, median=2.62
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.65 | 2.62 | 49,806 |
| hnd02 | 1.21 | 1.03 | 27 |
| kix02 | 2.23 | 2.20 | 6 |
| wlg02 (Wellington) | 2.28 | 2.26 | 2,273 |

Path stability is high: 99.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,085
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3,099 / 52,112 measurements have a reverse traceroute (5.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.2

### July 2025

Reachability is low at 29.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 29.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 29.7% | 45,658 |
| hnd02 | 100.0% | 47 |
| hnd07 | 100.0% | 8 |
| kix02 | 100.0% | 4 |
| wlg02 (Wellington) | 27.6% | 2,155 |

The median detour ratio $\rho = 2.62$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.60, median=2.62
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.62 | 2.62 | 45,658 |
| hnd02 | 1.41 | 1.15 | 47 |
| hnd07 | 1.02 | 1.03 | 8 |
| kix02 | 1.00 | 1.00 | 4 |
| wlg02 (Wellington) | 2.28 | 2.26 | 2,155 |

Path stability is high: 99.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,980
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,934 / 47,872 measurements have a reverse traceroute (6.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### August 2025

Reachability is low at 30.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 30.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 30.9% | 15,469 |
| hnd02 | 100.0% | 3 |
| wlg02 (Wellington) | 28.7% | 729 |

The median detour ratio $\rho = 2.62$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.61, median=2.62
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.62 | 2.62 | 15,469 |
| hnd02 | 1.05 | 1.04 | 3 |
| wlg02 (Wellington) | 2.47 | 2.48 | 729 |

Path stability is high: 99.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,120
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 984 / 16,201 measurements have a reverse traceroute (6.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### September 2025

Reachability is low at 17.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 17.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 18.0% | 8,177 |
| syd15830 | 100.0% | 1 |
| wlg02 (Wellington) | 14.2% | 366 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.91, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.61 | 2.59 | 8,177 |
| syd15830 | 2713.43 | 2713.43 | 1 |
| wlg02 (Wellington) | 2.24 | 2.18 | 366 |

Path stability is high: 99.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 621
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 239 / 8,544 measurements have a reverse traceroute (2.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.1

### October 2025

Reachability is low at 20.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 20.2% | 10,500 |
| hnd02 | 100.0% | 2 |
| hnd396982 | 100.0% | 25 |
| hnd63770 | 100.0% | 1 |
| wlg02 (Wellington) | 19.3% | 564 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.57, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.60 | 2.59 | 10,500 |
| hnd02 | 1.06 | 1.06 | 2 |
| hnd396982 | 1.03 | 1.04 | 25 |
| hnd63770 | 1.03 | 1.03 | 1 |
| wlg02 (Wellington) | 2.20 | 2.18 | 564 |

Path stability is high: 99.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 816
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 423 / 11,092 measurements have a reverse traceroute (3.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.2

### November 2025

Reachability is low at 20.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 20.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 20.8% | 9,625 |
| hnd396982 | 100.0% | 8 |
| lhe152605 | 100.0% | 3 |
| wlg02 (Wellington) | 21.1% | 506 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.72, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.74 | 2.59 | 9,625 |
| hnd396982 | 1.06 | 1.07 | 8 |
| lhe152605 | 4.53 | 5.57 | 3 |
| wlg02 (Wellington) | 2.29 | 2.18 | 506 |

Path stability is high: 81.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 695
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 81.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 288 / 10,142 measurements have a reverse traceroute (2.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.3

### December 2025

Reachability is low at 32.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 32.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 29.8% | 6,096 |
| syd03 | 100.0% | 90 |
| syd08 | 100.0% | 1 |
| syd15830 | 100.0% | 69 |
| syd396982 | 100.0% | 76 |
| wlg02 (Wellington) | 23.8% | 281 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 15.82$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.82, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.64 | 2.59 | 6,096 |
| syd03 | 38.58 | 1.67 | 90 |
| syd08 | 126.90 | 126.90 | 1 |
| syd15830 | 1164.20 | 1.76 | 69 |
| syd396982 | 52.44 | 1.60 | 76 |
| wlg02 (Wellington) | 2.21 | 2.18 | 281 |

Path stability is high: 98.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.02. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 541
- Mean distinct AS paths per flow: 1.02
- Flows with a single stable path: 98.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 289 / 6,613 measurements have a reverse traceroute (4.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.1

### January 2026

Reachability is low at 36.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 36.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 37.2% | 8,029 |
| hnd396982 | 100.0% | 1 |
| hnd63770 | 100.0% | 1 |
| lhe152605 | 0.0% | 1 |
| syd03 | 1.5% | 465 |
| syd08 | 0.0% | 16 |
| syd15830 | 100.0% | 472 |
| syd396982 | 0.0% | 430 |
| wlg02 (Wellington) | 39.0% | 433 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 57.56$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=57.56, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 70.12 | 2.59 | 8,029 |
| hnd396982 | 1.03 | 1.03 | 1 |
| hnd63770 | 1.03 | 1.03 | 1 |
| lhe152605 | 18.87 | 18.87 | 1 |
| syd03 | 1.09 | 1.09 | 465 |
| syd08 | 1.09 | 1.09 | 16 |
| syd15830 | 1.09 | 1.09 | 472 |
| syd396982 | 1.09 | 1.09 | 430 |
| wlg02 (Wellington) | 5.23 | 2.18 | 433 |

Path stability is high: 99.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 678
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 387 / 9,848 measurements have a reverse traceroute (3.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 1.9, reverse: 2.1

### February 2026

Reachability is low at 34.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 34.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 34.1% | 12,377 |
| lhe152605 | 0.0% | 2 |
| wlg02 (Wellington) | 34.7% | 605 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.88, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.90 | 2.59 | 12,377 |
| lhe152605 | 5.29 | 5.29 | 2 |
| wlg02 (Wellington) | 2.52 | 2.18 | 605 |

Path stability is high: 98.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,028
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 12,984 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 34.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 34.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 35.7% | 13,119 |
| mel02 | 0.0% | 2 |
| wlg02 (Wellington) | 3.9% | 456 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.91, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.93 | 2.59 | 13,119 |
| mel02 | 1.05 | 1.05 | 2 |
| wlg02 (Wellington) | 2.19 | 2.17 | 456 |

Path stability is high: 99.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,113
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 109 / 13,577 measurements have a reverse traceroute (0.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### April 2026

Reachability is low at 35.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 35.9% | 10,841 |
| lhe152605 | 0.0% | 1 |
| mel02 | 0.0% | 1 |
| wlg02 (Wellington) | 7.2% | 348 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.98, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 3.00 | 2.59 | 10,841 |
| lhe152605 | 2.44 | 2.44 | 1 |
| mel02 | 1.06 | 1.06 | 1 |
| wlg02 (Wellington) | 2.27 | 2.17 | 348 |

Path stability is high: 99.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.00. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 932
- Mean distinct AS paths per flow: 1.00
- Flows with a single stable path: 99.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 546 / 11,191 measurements have a reverse traceroute (4.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.6

### May 2026

Reachability is low at 36.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 36.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 36.7% | 7,958 |
| oma396982 | 90.9% | 11 |
| wlg02 (Wellington) | 36.0% | 389 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.05, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 3.07 | 2.59 | 7,958 |
| oma396982 | 2.55 | 1.59 | 11 |
| wlg02 (Wellington) | 2.62 | 2.18 | 389 |

Path stability is high: 99.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 697
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 99.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 451 / 8,358 measurements have a reverse traceroute (5.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 3.2

### June 2026

Reachability is low at 40.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 40.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 40.5% | 11,120 |
| wlg02 (Wellington) | 39.8% | 623 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.81, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.83 | 2.59 | 11,120 |
| wlg02 (Wellington) | 2.43 | 2.17 | 623 |

Path stability is high: 96.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 907
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 827 / 11,743 measurements have a reverse traceroute (7.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 3.2

### July 2026

Reachability is low at 39.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 39.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 39.9% | 13,184 |
| syd03 | 0.0% | 12 |
| syd15830 | 0.0% | 6 |
| syd396982 | 0.0% | 7 |
| wlg02 (Wellington) | 38.9% | 624 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.98, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.94 | 2.59 | 13,184 |
| syd03 | 82.40 | 82.40 | 12 |
| syd15830 | 1.09 | 1.09 | 6 |
| syd396982 | 1.09 | 1.09 | 7 |
| wlg02 (Wellington) | 2.44 | 2.09 | 624 |

Path stability is high: 94.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,072
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 94.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,057 / 13,833 measurements have a reverse traceroute (7.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.3

### August 2026

Reachability is low at 42.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 42.5% | 9,014 |
| lga04 | 0.0% | 3 |
| lga05 | 0.0% | 3 |
| lga06 | 0.0% | 6 |
| lga08 | 0.0% | 2 |
| mel03 | 100.0% | 7 |
| per01 | 100.0% | 1 |
| syd03 | 25.0% | 8 |
| syd15830 | 0.0% | 5 |
| wlg02 (Wellington) | 38.6% | 485 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.72, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.75 | 2.59 | 9,014 |
| lga04 | 1.58 | 1.58 | 3 |
| lga05 | 1.61 | 1.62 | 3 |
| lga06 | 1.59 | 1.59 | 6 |
| lga08 | 1.58 | 1.58 | 2 |
| mel03 | 1.01 | 1.01 | 7 |
| per01 | 1.02 | 1.02 | 1 |
| syd03 | 1.11 | 1.00 | 8 |
| syd15830 | 1.00 | 1.00 | 5 |
| wlg02 (Wellington) | 2.27 | 2.09 | 485 |

Path stability is high: 98.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 807
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,358 / 9,534 measurements have a reverse traceroute (14.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### September 2026

Reachability is low at 41.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 41.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 41.4% | 11,599 |
| dfw02 | 0.0% | 4 |
| dfw03 | 0.0% | 1 |
| dfw08 | 0.0% | 3 |
| dfw15830 | 0.0% | 2 |
| dfw396982 | 0.0% | 5 |
| iad03 | 0.0% | 1 |
| iad04 | 0.0% | 1 |
| mel03 | 86.7% | 30 |
| oma03 | 0.0% | 1 |
| per01 | 100.0% | 1 |
| per02 | 100.0% | 1 |
| sin01 | 37.9% | 29 |
| sin04 | 100.0% | 1 |
| sin15830 | 100.0% | 27 |
| sin396982 | 100.0% | 15 |
| syd03 | 100.0% | 1 |
| wlg02 (Wellington) | 43.7% | 613 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.96, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 3.00 | 2.59 | 11,599 |
| dfw02 | 1.76 | 1.76 | 4 |
| dfw03 | 1.76 | 1.76 | 1 |
| dfw08 | 1.75 | 1.76 | 3 |
| dfw15830 | 1.76 | 1.76 | 2 |
| dfw396982 | 1.61 | 1.61 | 5 |
| iad03 | 2.19 | 2.19 | 1 |
| iad04 | 2.11 | 2.11 | 1 |
| mel03 | 1.00 | 1.00 | 30 |
| oma03 | 1.59 | 1.59 | 1 |
| per01 | 1.02 | 1.02 | 1 |
| per02 | 1.25 | 1.25 | 1 |
| sin01 | 1.13 | 1.13 | 29 |
| sin04 | 1.13 | 1.13 | 1 |
| sin15830 | 3.98 | 4.87 | 27 |
| sin396982 | 1.13 | 1.13 | 15 |
| syd03 | 1.52 | 1.52 | 1 |
| wlg02 (Wellington) | 2.49 | 2.09 | 613 |

Path stability is high: 82.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 988
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 82.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,436 / 12,335 measurements have a reverse traceroute (11.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.1

### October 2026

Reachability is low at 37.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 37.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 37.7% | 13,993 |
| dfw396982 | 0.0% | 1 |
| fra03 | 0.0% | 6 |
| fra04 | 0.0% | 4 |
| fra15830 | 0.0% | 4 |
| fra174 | 0.0% | 10 |
| fra396982 | 0.0% | 7 |
| wlg02 (Wellington) | 39.4% | 770 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.26, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 3.30 | 2.59 | 13,993 |
| dfw396982 | 1.61 | 1.61 | 1 |
| fra03 | 1.64 | 1.64 | 6 |
| fra04 | 1.62 | 1.64 | 4 |
| fra15830 | 1.78 | 1.78 | 4 |
| fra174 | 1.63 | 1.66 | 10 |
| fra396982 | 1.21 | 1.21 | 7 |
| wlg02 (Wellington) | 2.63 | 2.10 | 770 |

Path stability is high: 83.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,162
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 83.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,955 / 14,795 measurements have a reverse traceroute (13.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 2.2

### November 2026

Reachability is low at 45.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 45.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| akl01 (Auckland) | 45.8% | 16,779 |
| dfw02 | 16.7% | 6 |
| dfw03 | 0.0% | 5 |
| dfw08 | 0.0% | 2 |
| dfw13 | 0.0% | 1 |
| dfw15830 | 0.0% | 3 |
| dfw396982 | 0.0% | 5 |
| mel03 | 100.0% | 3 |
| ord02 | 100.0% | 1 |
| ord03 | 100.0% | 1 |
| syd03 | 75.0% | 4 |
| syd15830 | 42.9% | 7 |
| wlg02 (Wellington) | 42.7% | 901 |

The median detour ratio $\rho = 2.59$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.60, median=2.59
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| akl01 (Auckland) | 2.62 | 2.59 | 16,779 |
| dfw02 | 1.75 | 1.76 | 6 |
| dfw03 | 1.79 | 1.76 | 5 |
| dfw08 | 1.76 | 1.76 | 2 |
| dfw13 | 1.61 | 1.61 | 1 |
| dfw15830 | 1.76 | 1.76 | 3 |
| dfw396982 | 1.61 | 1.61 | 5 |
| mel03 | 1.00 | 1.00 | 3 |
| ord02 | 1.61 | 1.61 | 1 |
| ord03 | 1.56 | 1.56 | 1 |
| syd03 | 1.03 | 1.03 | 4 |
| syd15830 | 1.03 | 1.00 | 7 |
| wlg02 (Wellington) | 2.23 | 2.17 | 901 |

Path stability is high: 95.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,474
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 95.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,191 / 17,718 measurements have a reverse traceroute (12.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 2.2

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS38022**, adding a mean of **63.4 ms** per traceroute (43.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 63.4 | 30.7 | 43.7% | 6,254 |
| [AS45349](https://asrank.caida.org/asns/45349) | 43.3 | 37.2 | 53.6% | 2,943 |
| [AS3356](https://asrank.caida.org/asns/3356) | 20.7 | 19.4 | 8.9% | 1,971 |
| [AS4637](https://asrank.caida.org/asns/4637) | 17.4 | 17.4 | 7.5% | 1,944 |
| [AS38442](https://asrank.caida.org/asns/38442) | 67.6 | 39.0 | 83.0% | 733 |
| [AS132528](https://asrank.caida.org/asns/132528) | 35.5 | 34.8 | 37.5% | 582 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 146 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2.9 | 2.3 | 85.0% | 65 |
| [AS45355](https://asrank.caida.org/asns/45355) | 13.6 | 8.4 | 16.4% | 61 |
| [AS138384](https://asrank.caida.org/asns/138384) | 1.2 | 0.0 | 50.9% | 43 |

By country, **NZ** contributes the most to RTT with a mean of 18.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NZ | 18.9 | 3.0 | 20,706 |
| AU | 22.4 | 0.4 | 19,295 |
| US | 7.7 | 1.5 | 9,720 |
| FJ | 25.5 | 0.0 | 872 |
| JP | 1.5 | 1.7 | 236 |
| SG | 0.3 | 0.4 | 27 |
| sg | 0.1 | 0.0 | 6 |

### February 2025

The single largest RTT contributor is **AS38022**, adding a mean of **61.2 ms** per traceroute (43.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 61.2 | 30.6 | 43.3% | 24,898 |
| [AS45349](https://asrank.caida.org/asns/45349) | 46.0 | 37.0 | 56.3% | 10,745 |
| [AS3356](https://asrank.caida.org/asns/3356) | 22.9 | 19.4 | 9.9% | 7,376 |
| [AS4637](https://asrank.caida.org/asns/4637) | 16.8 | 17.3 | 7.3% | 7,247 |
| [AS38442](https://asrank.caida.org/asns/38442) | 47.1 | 39.0 | 57.1% | 3,780 |
| [AS132528](https://asrank.caida.org/asns/132528) | 35.4 | 34.9 | 38.3% | 2,716 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3458.0 | 0.0 | 7522.2% | 568 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 464 |
| [AS137409](https://asrank.caida.org/asns/137409) | 5754.6 | 36.5 | 7087.1% | 327 |
| [AS7578](https://asrank.caida.org/asns/7578) | 0.6 | 0.3 | 0.7% | 327 |

By country, **NZ** contributes the most to RTT with a mean of 18.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NZ | 18.3 | 3.0 | 81,934 |
| AU | 64.4 | 0.4 | 80,964 |
| US | 8.0 | 1.5 | 36,077 |
| FJ | 15.1 | 0.0 | 2,738 |
| JP | 1.4 | 1.0 | 790 |
| SG | 7.5 | 1.1 | 154 |

### March 2025

The single largest RTT contributor is **AS38022**, adding a mean of **64.0 ms** per traceroute (43.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 64.0 | 30.7 | 43.5% | 37,178 |
| [AS45349](https://asrank.caida.org/asns/45349) | 39.4 | 36.5 | 46.8% | 14,825 |
| [AS3356](https://asrank.caida.org/asns/3356) | 20.4 | 19.3 | 9.2% | 12,642 |
| [AS4637](https://asrank.caida.org/asns/4637) | 16.9 | 17.4 | 7.4% | 12,203 |
| [AS38442](https://asrank.caida.org/asns/38442) | 46.6 | 39.3 | 55.8% | 5,923 |
| [AS132528](https://asrank.caida.org/asns/132528) | 35.5 | 34.9 | 38.6% | 3,543 |
| [AS14593](https://asrank.caida.org/asns/14593) | 898.5 | 0.0 | 1636.2% | 499 |
| [AS7578](https://asrank.caida.org/asns/7578) | 22.7 | 24.4 | 28.0% | 439 |
| [AS137409](https://asrank.caida.org/asns/137409) | 3670.9 | 0.7 | 4625.2% | 439 |
| [AS1221](https://asrank.caida.org/asns/1221) | 2.9 | 2.6 | 1.5% | 436 |

By country, **NZ** contributes the most to RTT with a mean of 19.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NZ | 19.0 | 3.0 | 123,708 |
| AU | 27.6 | 0.4 | 118,392 |
| US | 7.7 | 1.5 | 59,297 |
| FJ | 16.5 | 0.0 | 3,227 |
| SG | 5.0 | 1.1 | 1,310 |
| JP | 1.3 | 0.8 | 1,124 |
| IN | 3.6 | 1.6 | 160 |

### April 2025

The single largest RTT contributor is **AS38022**, adding a mean of **65.3 ms** per traceroute (43.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 65.3 | 30.7 | 43.9% | 32,812 |
| [AS45349](https://asrank.caida.org/asns/45349) | 35.2 | 37.0 | 42.5% | 12,036 |
| [AS3356](https://asrank.caida.org/asns/3356) | 21.2 | 19.4 | 9.0% | 11,237 |
| [AS4637](https://asrank.caida.org/asns/4637) | 17.0 | 17.3 | 7.3% | 10,765 |
| [AS38442](https://asrank.caida.org/asns/38442) | 41.6 | 39.2 | 48.1% | 6,308 |
| [AS132528](https://asrank.caida.org/asns/132528) | 35.6 | 34.9 | 38.3% | 2,948 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 622 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.7 | 0.1 | 1.4% | 467 |
| [AS138384](https://asrank.caida.org/asns/138384) | 2.7 | 2.1 | 95.7% | 246 |
| [AS2518](https://asrank.caida.org/asns/2518) | 7.0 | 1.1 | 401.4% | 234 |

By country, **NZ** contributes the most to RTT with a mean of 19.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NZ | 19.4 | 3.0 | 108,681 |
| AU | 9.6 | 0.4 | 102,395 |
| US | 7.8 | 1.5 | 53,880 |
| FJ | 31.6 | 0.0 | 2,552 |
| JP | 2.5 | 0.9 | 1,520 |
| ZA | 9.8 | 9.8 | 843 |

### May 2025

The single largest RTT contributor is **AS38022**, adding a mean of **42.3 ms** per traceroute (38.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 42.3 | 30.6 | 38.4% | 40,925 |
| [AS45349](https://asrank.caida.org/asns/45349) | 44.7 | 36.7 | 54.2% | 14,359 |
| [AS38442](https://asrank.caida.org/asns/38442) | 40.1 | 39.2 | 46.3% | 8,856 |
| [AS3356](https://asrank.caida.org/asns/3356) | 29.7 | 20.1 | 12.4% | 4,602 |
| [AS4637](https://asrank.caida.org/asns/4637) | 13.0 | 16.7 | 5.7% | 4,471 |
| [AS132528](https://asrank.caida.org/asns/132528) | 35.5 | 34.9 | 39.8% | 1,094 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 970 |
| [AS137409](https://asrank.caida.org/asns/137409) | 54.3 | 6.3 | 74.0% | 970 |
| [AS7578](https://asrank.caida.org/asns/7578) | 21.1 | 24.4 | 26.0% | 970 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 653 |

By country, **AU** contributes the most to RTT with a mean of 9.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 9.4 | 0.3 | 140,783 |
| NZ | 13.3 | 2.9 | 126,776 |
| US | 8.7 | 1.2 | 22,325 |
| FJ | 23.1 | 0.0 | 4,107 |
| ZA | 9.6 | 9.8 | 1,548 |
| JP | 1.4 | 0.9 | 319 |

### June 2025

The single largest RTT contributor is **AS38022**, adding a mean of **33.2 ms** per traceroute (37.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 33.2 | 31.0 | 37.2% | 51,692 |
| [AS45349](https://asrank.caida.org/asns/45349) | 36.4 | 37.1 | 42.3% | 17,570 |
| [AS38442](https://asrank.caida.org/asns/38442) | 40.3 | 39.3 | 45.2% | 11,567 |
| [AS7578](https://asrank.caida.org/asns/7578) | 1.6 | 0.3 | 2.1% | 2,186 |
| [AS137409](https://asrank.caida.org/asns/137409) | 131.8 | 27.8 | 180.4% | 2,186 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 2,181 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 857 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.8 | 0.1 | 1.6% | 778 |
| [AS3356](https://asrank.caida.org/asns/3356) | 1.0 | 0.0 | 0.5% | 529 |
| [AS9241](https://asrank.caida.org/asns/9241) | 515.4 | 429.0 | 368.8% | 195 |

By country, **NZ** contributes the most to RTT with a mean of 11.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| NZ | 11.4 | 3.0 | 150,178 |
| AU | 9.5 | 0.5 | 148,643 |
| FJ | 12.8 | 0.0 | 24,029 |
| US | 8.5 | 2.1 | 144 |
| JP | 4.7 | 1.3 | 109 |

### July 2025

The single largest RTT contributor is **AS38022**, adding a mean of **30.3 ms** per traceroute (35.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 30.3 | 30.4 | 35.3% | 47,589 |
| [AS45349](https://asrank.caida.org/asns/45349) | 44.0 | 36.8 | 52.6% | 16,204 |
| [AS38442](https://asrank.caida.org/asns/38442) | 39.8 | 38.9 | 46.4% | 10,895 |
| [AS137409](https://asrank.caida.org/asns/137409) | 66.2 | 11.6 | 94.2% | 2,219 |
| [AS7578](https://asrank.caida.org/asns/7578) | 15.5 | 13.3 | 20.3% | 2,219 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 2,218 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 700 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.8 | 0.3 | 1.7% | 577 |
| [AS3356](https://asrank.caida.org/asns/3356) | 0.1 | 0.0 | 0.1% | 577 |
| [AS4648](https://asrank.caida.org/asns/4648) | 0.2 | 0.0 | 0.2% | 210 |

By country, **AU** contributes the most to RTT with a mean of 8.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 8.6 | 0.3 | 155,877 |
| NZ | 14.3 | 9.8 | 99,926 |
| FJ | 14.4 | 0.0 | 21,806 |
| JP | 9.4 | 1.0 | 262 |

### August 2025

The single largest RTT contributor is **AS38022**, adding a mean of **29.9 ms** per traceroute (34.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 29.9 | 30.3 | 34.3% | 16,078 |
| [AS45349](https://asrank.caida.org/asns/45349) | 40.5 | 36.5 | 49.1% | 4,820 |
| [AS38442](https://asrank.caida.org/asns/38442) | 38.7 | 38.8 | 44.7% | 3,758 |
| [AS137409](https://asrank.caida.org/asns/137409) | 135.1 | 7.4 | 197.0% | 939 |
| [AS7578](https://asrank.caida.org/asns/7578) | 17.1 | 17.5 | 22.6% | 939 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 937 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 234 |
| [AS3356](https://asrank.caida.org/asns/3356) | 0.1 | 0.0 | 0.1% | 34 |
| [AS7594](https://asrank.caida.org/asns/7594) | 1.9 | 0.1 | 4.1% | 34 |
| [AS9241](https://asrank.caida.org/asns/9241) | 167.4 | 10.3 | 109.0% | 19 |

By country, **AU** contributes the most to RTT with a mean of 9.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 9.2 | 0.3 | 52,701 |
| NZ | 14.1 | 7.1 | 34,036 |
| FJ | 12.9 | 0.0 | 6,338 |
| JP | 13.4 | 0.6 | 15 |

### September 2025

The single largest RTT contributor is **AS38022**, adding a mean of **33.4 ms** per traceroute (36.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 33.4 | 34.4 | 36.0% | 8,479 |
| [AS45349](https://asrank.caida.org/asns/45349) | 31.7 | 36.9 | 36.5% | 2,888 |
| [AS38442](https://asrank.caida.org/asns/38442) | 43.5 | 37.4 | 49.2% | 948 |
| [AS7578](https://asrank.caida.org/asns/7578) | 15.8 | 13.3 | 19.7% | 523 |
| [AS137409](https://asrank.caida.org/asns/137409) | 120.5 | 11.6 | 163.4% | 523 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.0 | 0.0 | 0.0% | 521 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 49 |
| [AS174](https://asrank.caida.org/asns/174) | 27.2 | 43.6 | 31.2% | 47 |
| [AS3549](https://asrank.caida.org/asns/3549) | 9.7 | 4.4 | 10.5% | 47 |
| [AS132528](https://asrank.caida.org/asns/132528) | 126.3 | 126.3 | 148.7% | 2 |

By country, **AU** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 11.9 | 1.0 | 16,582 |
| NZ | 25.1 | 33.0 | 11,489 |
| FJ | 8.3 | 0.0 | 4,733 |
| GB | 0.0 | 0.0 | 1 |
| NL | 0.6 | 0.6 | 1 |
| US | 7.8 | 7.8 | 1 |

### October 2025

The single largest RTT contributor is **AS38022**, adding a mean of **35.9 ms** per traceroute (37.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 35.9 | 37.2 | 37.7% | 10,950 |
| [AS45349](https://asrank.caida.org/asns/45349) | 34.1 | 37.1 | 37.7% | 4,020 |
| [AS38442](https://asrank.caida.org/asns/38442) | 41.0 | 37.8 | 44.5% | 1,356 |
| [AS137409](https://asrank.caida.org/asns/137409) | 97.4 | 7.4 | 129.1% | 727 |
| [AS7578](https://asrank.caida.org/asns/7578) | 18.6 | 17.6 | 24.4% | 727 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.4 | 0.0 | 0.5% | 726 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.1% | 115 |
| [AS3549](https://asrank.caida.org/asns/3549) | 10.5 | 9.1 | 12.1% | 54 |
| [AS174](https://asrank.caida.org/asns/174) | 28.4 | 46.5 | 33.1% | 54 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.2 | 0.1 | 0.3% | 47 |

By country, **AU** contributes the most to RTT with a mean of 13.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 13.7 | 1.1 | 19,416 |
| NZ | 30.7 | 36.1 | 13,092 |
| FJ | 6.1 | 0.0 | 7,837 |
| JP | 2.5 | 2.1 | 110 |

### November 2025

The single largest RTT contributor is **AS38022**, adding a mean of **36.5 ms** per traceroute (37.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 36.5 | 37.3 | 37.0% | 10,012 |
| [AS45349](https://asrank.caida.org/asns/45349) | 35.3 | 36.7 | 38.8% | 3,190 |
| [AS38442](https://asrank.caida.org/asns/38442) | 163.9 | 37.4 | 146.2% | 1,152 |
| [AS137409](https://asrank.caida.org/asns/137409) | 114.8 | 10.1 | 147.9% | 830 |
| [AS7578](https://asrank.caida.org/asns/7578) | 39.0 | 17.5 | 49.8% | 830 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.0 | 0.4% | 829 |
| [AS174](https://asrank.caida.org/asns/174) | 31.9 | 46.4 | 34.4% | 160 |
| [AS3549](https://asrank.caida.org/asns/3549) | 9.3 | 6.4 | 10.0% | 160 |
| [AS3356](https://asrank.caida.org/asns/3356) | 21.0 | 19.3 | 9.1% | 144 |
| [AS4637](https://asrank.caida.org/asns/4637) | 14.4 | 16.9 | 6.4% | 144 |

By country, **AU** contributes the most to RTT with a mean of 22.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 22.1 | 1.1 | 18,545 |
| NZ | 30.5 | 36.1 | 12,327 |
| FJ | 11.1 | 0.0 | 6,422 |
| US | 7.1 | 1.4 | 717 |
| JP | 1.9 | 1.8 | 26 |
| PK | 26.1 | 0.5 | 15 |
| UZ | 7.6 | 0.0 | 13 |
| RU | 150.9 | 150.9 | 2 |

### December 2025

The single largest RTT contributor is **AS38022**, adding a mean of **36.3 ms** per traceroute (37.3% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 36.3 | 37.2 | 37.3% | 6,321 |
| [AS45349](https://asrank.caida.org/asns/45349) | 39.3 | 36.6 | 43.4% | 1,868 |
| [AS38442](https://asrank.caida.org/asns/38442) | 186.0 | 39.1 | 178.7% | 1,420 |
| [AS137409](https://asrank.caida.org/asns/137409) | 126.0 | 10.4 | 174.0% | 377 |
| [AS7578](https://asrank.caida.org/asns/7578) | 83.8 | 17.5 | 114.9% | 377 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.2 | 0.0 | 0.3% | 376 |
| [AS38195](https://asrank.caida.org/asns/38195) | 3.7 | 3.0 | 51.3% | 115 |
| [AS7575](https://asrank.caida.org/asns/7575) | 1.6 | 1.0 | 12.7% | 89 |
| [AS1221](https://asrank.caida.org/asns/1221) | 15.6 | 15.7 | 83.7% | 84 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1.0 | 1.0 | 8.9% | 77 |

By country, **AU** contributes the most to RTT with a mean of 24.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 24.5 | 1.1 | 14,242 |
| NZ | 31.7 | 36.1 | 7,346 |
| FJ | 23.6 | 0.0 | 4,310 |
| NL | 0.3 | 0.2 | 52 |
| US | 6.9 | 1.9 | 30 |
| GB | 0.1 | 0.0 | 26 |

### January 2026

The single largest RTT contributor is **AS38022**, adding a mean of **34.6 ms** per traceroute (37.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 34.6 | 37.1 | 37.5% | 8,422 |
| [AS45349](https://asrank.caida.org/asns/45349) | 48.4 | 36.6 | 53.2% | 2,606 |
| [AS38442](https://asrank.caida.org/asns/38442) | 141.0 | 39.1 | 126.7% | 2,193 |
| [AS16509](https://asrank.caida.org/asns/16509) | 2.8 | 0.4 | 12.4% | 856 |
| [AS7575](https://asrank.caida.org/asns/7575) | 0.5 | 0.5 | 2.8% | 464 |
| [AS137409](https://asrank.caida.org/asns/137409) | 287.4 | 11.5 | 386.1% | 462 |
| [AS7578](https://asrank.caida.org/asns/7578) | 153.5 | 17.5 | 209.2% | 462 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.0 | 0.4% | 460 |
| [AS15169](https://asrank.caida.org/asns/15169) | 1.0 | 1.0 | 5.0% | 447 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.1 | 0.0 | 0.1% | 107 |

By country, **AU** contributes the most to RTT with a mean of 26.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 26.1 | 1.0 | 20,261 |
| NZ | 27.4 | 36.0 | 10,836 |
| FJ | 25.5 | 0.0 | 6,453 |
| US | 2.4 | 0.0 | 944 |
| JP | 2.3 | 1.2 | 10 |
| PK | 26.4 | 0.7 | 5 |
| RU | 38.5 | 38.5 | 2 |
| DE | 56.6 | 56.6 | 1 |

### February 2026

The single largest RTT contributor is **AS38022**, adding a mean of **35.2 ms** per traceroute (36.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 35.2 | 37.2 | 36.9% | 12,895 |
| [AS45349](https://asrank.caida.org/asns/45349) | 33.6 | 36.7 | 36.7% | 3,963 |
| [AS38442](https://asrank.caida.org/asns/38442) | 127.5 | 39.1 | 120.7% | 3,228 |
| [AS137409](https://asrank.caida.org/asns/137409) | 615.0 | 24.2 | 764.3% | 1,063 |
| [AS7578](https://asrank.caida.org/asns/7578) | 317.4 | 17.5 | 433.4% | 1,063 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.2 | 0.0 | 0.2% | 1,039 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.1 | 0.0 | 0.1% | 134 |
| [AS174](https://asrank.caida.org/asns/174) | 18.0 | 3.6 | 22.0% | 3 |
| [AS3549](https://asrank.caida.org/asns/3549) | 13.5 | 12.1 | 16.4% | 3 |
| [AS3216](https://asrank.caida.org/asns/3216) | 84.1 | 84.1 | 50.9% | 2 |

By country, **AU** contributes the most to RTT with a mean of 49.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 49.3 | 1.1 | 25,096 |
| NZ | 29.9 | 36.0 | 15,665 |
| FJ | 26.8 | 0.0 | 11,942 |
| US | 0.0 | 0.0 | 712 |
| PK | 26.6 | 0.6 | 10 |
| UZ | 14.6 | 0.1 | 8 |
| KZ | 0.0 | 0.0 | 1 |
| RU | 69.6 | 69.6 | 1 |

### March 2026

The single largest RTT contributor is **AS38022**, adding a mean of **34.9 ms** per traceroute (36.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 34.9 | 37.1 | 36.5% | 13,487 |
| [AS45349](https://asrank.caida.org/asns/45349) | 43.3 | 37.1 | 47.2% | 4,367 |
| [AS38442](https://asrank.caida.org/asns/38442) | 132.1 | 39.1 | 128.9% | 3,311 |
| [AS137409](https://asrank.caida.org/asns/137409) | 228.8 | 9.4 | 304.3% | 1,169 |
| [AS7578](https://asrank.caida.org/asns/7578) | 77.8 | 18.3 | 106.5% | 1,169 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.2 | 0.0 | 0.3% | 1,164 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 176 |
| [AS4648](https://asrank.caida.org/asns/4648) | 4.1 | 0.0 | 5.0% | 21 |
| [AS9241](https://asrank.caida.org/asns/9241) | 851.3 | 655.1 | 833.3% | 20 |
| [AS7594](https://asrank.caida.org/asns/7594) | 4.2 | 3.3 | 8.2% | 18 |

By country, **AU** contributes the most to RTT with a mean of 25.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 25.1 | 1.1 | 26,192 |
| NZ | 29.1 | 36.0 | 16,814 |
| FJ | 29.3 | 0.0 | 13,311 |
| US | 0.0 | 0.0 | 835 |

### April 2026

The single largest RTT contributor is **AS38022**, adding a mean of **34.6 ms** per traceroute (36.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 34.6 | 37.1 | 36.2% | 11,107 |
| [AS45349](https://asrank.caida.org/asns/45349) | 42.9 | 37.0 | 47.1% | 3,579 |
| [AS38442](https://asrank.caida.org/asns/38442) | 161.0 | 39.1 | 136.8% | 2,681 |
| [AS7578](https://asrank.caida.org/asns/7578) | 103.1 | 18.4 | 141.3% | 1,079 |
| [AS137409](https://asrank.caida.org/asns/137409) | 237.7 | 6.5 | 315.4% | 1,079 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.5 | 0.0 | 0.7% | 1,076 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 134 |
| [AS3216](https://asrank.caida.org/asns/3216) | 2.7 | 2.7 | 1.7% | 1 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2.0 | 2.0 | 10.7% | 1 |
| [AS28910](https://asrank.caida.org/asns/28910) | 0.8 | 0.8 | 0.5% | 1 |

By country, **AU** contributes the most to RTT with a mean of 27.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 27.9 | 1.1 | 21,764 |
| NZ | 28.0 | 36.0 | 14,337 |
| FJ | 35.5 | 0.0 | 10,813 |
| US | 0.3 | 0.0 | 842 |
| PK | 22.2 | 7.0 | 6 |
| UZ | 0.9 | 0.4 | 4 |

### May 2026

The single largest RTT contributor is **AS38022**, adding a mean of **34.3 ms** per traceroute (36.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 34.3 | 37.0 | 36.0% | 8,269 |
| [AS45349](https://asrank.caida.org/asns/45349) | 36.0 | 37.1 | 39.4% | 2,755 |
| [AS38442](https://asrank.caida.org/asns/38442) | 97.1 | 39.1 | 85.6% | 2,010 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1.3 | 0.0 | 1.8% | 848 |
| [AS137409](https://asrank.caida.org/asns/137409) | 346.5 | 7.1 | 465.2% | 847 |
| [AS7578](https://asrank.caida.org/asns/7578) | 199.7 | 18.4 | 281.3% | 847 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 167 |
| [AS15169](https://asrank.caida.org/asns/15169) | 183.7 | 183.5 | 80.4% | 11 |
| [AS7575](https://asrank.caida.org/asns/7575) | 0.2 | 0.1 | 0.2% | 6 |
| [AS136921](https://asrank.caida.org/asns/136921) | 0.0 | 0.0 | 0.0% | 6 |

By country, **AU** contributes the most to RTT with a mean of 38.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 38.1 | 1.1 | 16,423 |
| NZ | 27.5 | 35.9 | 10,773 |
| FJ | 17.4 | 0.0 | 8,634 |
| US | 0.9 | 0.0 | 761 |

### June 2026

The single largest RTT contributor is **AS38022**, adding a mean of **33.7 ms** per traceroute (35.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 33.7 | 37.0 | 35.5% | 11,649 |
| [AS45349](https://asrank.caida.org/asns/45349) | 43.1 | 37.1 | 47.1% | 3,347 |
| [AS38442](https://asrank.caida.org/asns/38442) | 139.0 | 39.3 | 129.4% | 3,240 |
| [AS7578](https://asrank.caida.org/asns/7578) | 1520.4 | 15.5 | 2272.4% | 1,361 |
| [AS137409](https://asrank.caida.org/asns/137409) | 1733.3 | 7.2 | 2585.5% | 1,361 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1.8 | 0.0 | 2.5% | 1,273 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 188 |

By country, **AU** contributes the most to RTT with a mean of 198.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 198.4 | 1.1 | 23,595 |
| NZ | 25.6 | 35.8 | 16,136 |
| FJ | 26.0 | 0.0 | 14,242 |
| US | 1.0 | 0.0 | 222 |

### July 2026

The single largest RTT contributor is **AS38022**, adding a mean of **33.3 ms** per traceroute (35.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 33.3 | 36.9 | 35.0% | 13,731 |
| [AS45349](https://asrank.caida.org/asns/45349) | 39.5 | 37.1 | 43.0% | 4,050 |
| [AS38442](https://asrank.caida.org/asns/38442) | 145.8 | 39.3 | 131.5% | 3,747 |
| [AS7578](https://asrank.caida.org/asns/7578) | 5731.5 | 21.4 | 8502.5% | 1,705 |
| [AS137409](https://asrank.caida.org/asns/137409) | 3665.5 | 7.1 | 5461.4% | 1,705 |
| [AS14593](https://asrank.caida.org/asns/14593) | 1.7 | 0.0 | 2.5% | 1,509 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 212 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.1 | 0.0 | 0.5% | 25 |
| [AS174](https://asrank.caida.org/asns/174) | 30.2 | 46.9 | 41.7% | 18 |
| [AS3549](https://asrank.caida.org/asns/3549) | 11.3 | 11.7 | 15.6% | 18 |

By country, **AU** contributes the most to RTT with a mean of 573.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 573.0 | 1.1 | 28,502 |
| NZ | 26.5 | 35.8 | 19,456 |
| FJ | 28.1 | 0.0 | 16,270 |
| US | 0.8 | 0.0 | 278 |

### August 2026

The single largest RTT contributor is **AS38022**, adding a mean of **33.1 ms** per traceroute (34.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 33.1 | 35.9 | 34.9% | 9,441 |
| [AS45349](https://asrank.caida.org/asns/45349) | 1.0 | 1.0 | 1.1% | 2,882 |
| [AS38442](https://asrank.caida.org/asns/38442) | 218.0 | 39.8 | 202.2% | 2,758 |
| [AS132528](https://asrank.caida.org/asns/132528) | 1.2 | 1.2 | 1.2% | 2,681 |
| [AS7578](https://asrank.caida.org/asns/7578) | 23.9 | 22.3 | 33.5% | 1,059 |
| [AS137409](https://asrank.caida.org/asns/137409) | 2.2 | 0.3 | 3.0% | 1,059 |
| [AS14593](https://asrank.caida.org/asns/14593) | 6587.3 | 19.2 | 9483.3% | 1,037 |
| [AS4638](https://asrank.caida.org/asns/4638) | 1.6 | 0.9 | 2.1% | 138 |
| [AS4648](https://asrank.caida.org/asns/4648) | 2.8 | 0.3 | 2.7% | 81 |
| [AS9241](https://asrank.caida.org/asns/9241) | 656.7 | 570.4 | 632.1% | 81 |

By country, **AU** contributes the most to RTT with a mean of 207.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 207.9 | 1.5 | 22,771 |
| FJ | 58.3 | 0.3 | 10,844 |
| NZ | 5.0 | 3.0 | 3,558 |
| US | 7.1 | 7.7 | 135 |

### September 2026

The single largest RTT contributor is **AS38022**, adding a mean of **32.9 ms** per traceroute (34.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 32.9 | 36.3 | 34.8% | 12,101 |
| [AS45349](https://asrank.caida.org/asns/45349) | 28.1 | 36.8 | 30.8% | 3,511 |
| [AS38442](https://asrank.caida.org/asns/38442) | 122.3 | 39.5 | 114.7% | 3,314 |
| [AS7578](https://asrank.caida.org/asns/7578) | 3271.1 | 22.1 | 4599.3% | 1,549 |
| [AS137409](https://asrank.caida.org/asns/137409) | 1191.4 | 6.9 | 1642.0% | 1,549 |
| [AS132528](https://asrank.caida.org/asns/132528) | 2.0 | 1.2 | 2.2% | 1,524 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2780.2 | 5.7 | 4020.0% | 1,486 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.7 | 0.0 | 0.9% | 161 |
| [AS7594](https://asrank.caida.org/asns/7594) | 3.3 | 0.5 | 1.8% | 106 |
| [AS4648](https://asrank.caida.org/asns/4648) | 4.6 | 0.3 | 3.6% | 73 |

By country, **AU** contributes the most to RTT with a mean of 369.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 369.6 | 1.2 | 28,077 |
| NZ | 22.0 | 35.8 | 11,634 |
| FJ | 38.3 | 0.3 | 11,615 |
| US | 4.1 | 0.0 | 345 |
| SG | 29.0 | 0.4 | 165 |
| NL | 0.8 | 0.1 | 45 |
| GB | 0.1 | 0.0 | 18 |
| us | 65.4 | 65.4 | 2 |

### October 2026

The single largest RTT contributor is **AS38022**, adding a mean of **33.0 ms** per traceroute (34.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 33.0 | 36.9 | 34.9% | 14,733 |
| [AS45349](https://asrank.caida.org/asns/45349) | 47.1 | 37.1 | 52.6% | 4,138 |
| [AS38442](https://asrank.caida.org/asns/38442) | 68.6 | 39.2 | 58.9% | 3,557 |
| [AS7578](https://asrank.caida.org/asns/7578) | 8087.1 | 20.8 | 11660.7% | 2,050 |
| [AS137409](https://asrank.caida.org/asns/137409) | 4701.9 | 7.1 | 6654.6% | 2,050 |
| [AS14593](https://asrank.caida.org/asns/14593) | 10.2 | 0.0 | 13.6% | 1,500 |
| [AS4638](https://asrank.caida.org/asns/4638) | 0.0 | 0.0 | 0.0% | 414 |
| [AS6939](https://asrank.caida.org/asns/6939) | 132.7 | 138.6 | 55.4% | 272 |
| [AS4637](https://asrank.caida.org/asns/4637) | 40.8 | 41.3 | 17.0% | 272 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.5 | 0.5 | 0.9% | 160 |

By country, **AU** contributes the most to RTT with a mean of 819.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 819.2 | 1.1 | 32,431 |
| NZ | 24.9 | 35.8 | 20,550 |
| FJ | 16.0 | 0.0 | 12,106 |
| US | 3.4 | 0.0 | 1,689 |
| DE | 1.6 | 0.2 | 90 |
| CA | 0.5 | 0.0 | 48 |
| GB | 123.0 | 0.4 | 32 |
| NL | 113.9 | 7.0 | 28 |

### November 2026

The single largest RTT contributor is **AS38022**, adding a mean of **31.4 ms** per traceroute (33.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38022](https://asrank.caida.org/asns/38022) | 31.4 | 35.9 | 33.6% | 17,521 |
| [AS132528](https://asrank.caida.org/asns/132528) | 1.3 | 1.3 | 1.3% | 5,036 |
| [AS45349](https://asrank.caida.org/asns/45349) | 0.5 | 0.4 | 0.6% | 4,970 |
| [AS38442](https://asrank.caida.org/asns/38442) | 245.3 | 39.9 | 228.7% | 4,352 |
| [AS137409](https://asrank.caida.org/asns/137409) | 0.2 | 0.2 | 0.3% | 2,963 |
| [AS7578](https://asrank.caida.org/asns/7578) | 24.7 | 22.2 | 33.8% | 2,963 |
| [AS14593](https://asrank.caida.org/asns/14593) | 12431.6 | 601.9 | 17301.0% | 2,853 |
| [AS4638](https://asrank.caida.org/asns/4638) | 1.8 | 1.0 | 2.3% | 531 |
| [AS7594](https://asrank.caida.org/asns/7594) | 0.7 | 0.1 | 1.4% | 277 |
| [AS135409](https://asrank.caida.org/asns/135409) | 0.6 | 0.5 | 1.1% | 263 |

By country, **AU** contributes the most to RTT with a mean of 299.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| AU | 299.8 | 1.4 | 46,108 |
| FJ | 81.4 | 0.8 | 12,617 |
| NZ | 3.5 | 2.9 | 8,802 |
| US | 7.1 | 1.0 | 120 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| akl01 (Auckland) | 94.6% | 93.1% | -1.5pp |
| hnd02 | 0.3% | 0.4% | +0.1pp |
| kix02 | 1.0% | 0.4% | -0.6pp |
| mel02 | 0.0% | 0.0% | +0.0pp |
| sin01 | 0.1% | 0.0% | -0.1pp |
| slc02 | 0.0% | 0.2% | +0.2pp |
| syd03 | 0.0% | 1.0% | +1.0pp |
| syd08 | 0.0% | 0.2% | +0.2pp |
| wlg02 (Wellington) | 4.0% | 4.6% | +0.7pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 9.0 | 9.0 | -0.1 |
| **AS Path Length** (mean) | 2.4 | 2.4 | +0.0 |
| **Geo Distance** (mean) | 12121.0 km | 11626.9 km | -494.1 km |
| **Countries Traversed** (mean) | 2.2 | 2.2 | -0.0 |

### IXP Crossing

- **January 2025:** 68.9% (4,368 / 6,343)
- **February 2025:** 70.9% (18,097 / 25,527)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| AKL-IX_(Auckland_NZ):_AKL-IX | 25 | 327 | NZ |
| EdgeIX_-_Sydney:_Main | -- | 260 | AU |
| Equinix_Sydney | 4,258 | 17,265 | AU |
| JPIX_TOKYO | 18 | 107 | JP |
| JPNAP_Osaka | 40 | 57 | JP |
| NSW-IX:_NSW-IX | 27 | 81 | AU |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 6,343 | 25,527 |
| Unique transit ASNs | 8 | 10 |
| HHI | 0.294 | 0.275 |
| Top-1 share | 46.4% | 42.1% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $<50$ km | 0.0000 | 0.0001 | 52 | 291 |
| 50–200 km | 0.0000 | 0.0000 | 22 | 58 |
| 200–1,000 km | 0.0000 | 0.0118 | 14 | 141 |
| $>5{,}000$ km | 0.0003 | 0.0002 | 6,254 | 24,945 |
| 1,000–5,000 km | -- | 0.0090 | -- | 9 |
