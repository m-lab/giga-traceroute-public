# Bosnia and Herzegovina School Traceroute Analysis Results

**Country:** Bosnia and Herzegovina (BA)  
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
| School measurements | 19,992 | 89,322 | 144,085 | 84,991 | 86,510 | 83,393 | 32,996 | 16,232 | 27,331 | 28,913 | 23,154 | 24,865 | 17,780 | 25,511 | 24,852 | 21,265 | 21,592 | 17,602 | 9,682 | 12,353 | 21,661 | 22,115 | 21,159 |
| …with a usable traceroute | 19,992 (100.0%) | 89,322 (100.0%) | 144,085 (100.0%) | 84,991 (100.0%) | 86,510 (100.0%) | 83,393 (100.0%) | 32,996 (100.0%) | 16,232 (100.0%) | 27,331 (100.0%) | 28,913 (100.0%) | 23,154 (100.0%) | 24,865 (100.0%) | 17,780 (100.0%) | 25,511 (100.0%) | 24,852 (100.0%) | 21,265 (100.0%) | 21,592 (100.0%) | 17,602 (100.0%) | 9,682 (100.0%) | 12,353 (100.0%) | 21,661 (100.0%) | 22,115 (100.0%) | 21,159 (100.0%) |
| Total rows | 19,992 | 89,322 | 144,085 | 84,991 | 86,510 | 83,393 | 32,996 | 16,232 | 27,331 | 28,913 | 23,154 | 24,865 | 17,780 | 25,511 | 24,852 | 21,265 | 21,592 | 17,602 | 9,682 | 12,353 | 21,661 | 22,115 | 21,159 |
| Unique school IPs | 2,857 | 8,186 | 10,542 | 8,258 | 7,693 | 7,260 | 3,511 | 4,791 | 8,120 | 8,375 | 7,213 | 7,922 | 5,716 | 7,780 | 8,014 | 7,016 | 6,933 | 6,499 | 3,578 | 4,828 | 7,074 | 6,936 | 6,652 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 462 | 1,154 | 903 | 1,346 | 1,244 | 1,490 | 1,211 | 1,444 | 996 | 1,090 | 1,746 | 1,369 | 1,268 |
| …from schools geolocated abroad | 0 | 0 | 0 | 0 | 384 | 1,431 | 125 | 36 | 22 | 132 | 0 | 11 | 0 | 21 | 0 | 50 | 251 | 0 | 0 | 0 | 0 | 1 | 0 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 132 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 19,992 | 89,322 | 144,085 | 84,991 | 86,510 | 83,393 | 32,996 | 16,232 | 27,331 | 28,913 | 17,441 | 12,443 | 7,249 | 9,952 | 9,111 | 6,863 | 7,242 | 6,364 | 2,932 | 3,345 | 5,885 | 5,808 | 5,152 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | 142 | 610 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | -- | -- | 35 | 106 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams54825 | -- | -- | -- | -- | 145 | 651 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| beg01 | 13,139 | 58,955 | 96,770 | 54,534 | 55,912 | 52,701 | 21,313 | 10,531 | 16,727 | 17,280 | 14,176 | 15,257 | 11,331 | 16,095 | 16,037 | 13,209 | 13,058 | 10,674 | 6,676 | 8,181 | 12,978 | 13,486 | 13,110 | 65.7% | 66.0% | 67.2% | 64.2% | 64.6% | 63.2% | 64.6% | 64.9% | 61.2% | 59.8% | 61.2% | 61.4% | 63.7% | 63.1% | 64.5% | 62.1% | 60.5% | 60.6% | 69.0% | 66.2% | 59.9% | 61.0% | 62.0% |
| ber02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 48 | 239 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 1.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 4 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fog202870 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 17 | 71 | 146 | 141 | 112 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.6% | 0.7% | 0.6% | 0.5% |
| fra04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra174 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ham02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 12 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| iad02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 23 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| iad03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 25 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| iad04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 14 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 22 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 18 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 18 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr04 | -- | -- | -- | -- | 29 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr07 | -- | -- | -- | -- | 33 | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lju01 | 1,130 | 1,468 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5.7% | 1.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil06 | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sin396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| slc396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof01 | -- | -- | -- | -- | -- | -- | 9 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof02 | -- | -- | -- | -- | -- | -- | 26 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tgd01 | 5,723 | 28,899 | 47,315 | 30,457 | 30,214 | 29,307 | 11,648 | 5,700 | 10,604 | 11,501 | 8,978 | 9,597 | 6,449 | 9,416 | 8,815 | 8,006 | 8,283 | 6,928 | 2,989 | 4,101 | 8,536 | 8,474 | 7,915 | 28.6% | 32.4% | 32.8% | 35.8% | 34.9% | 35.1% | 35.3% | 35.1% | 38.8% | 39.8% | 38.8% | 38.6% | 36.3% | 36.9% | 35.5% | 37.6% | 38.4% | 39.4% | 30.9% | 33.2% | 39.4% | 38.3% | 37.4% |
| uln10076 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| zrh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske" akc. | 10,425 | 1,739 | 38,384 | 4,355 | 62,176 | 5,414 | 33,068 | 3,924 | 33,421 | 3,702 | 33,837 | 3,657 | 12,245 | 1,653 | 5,701 | 2,271 | 10,127 | 4,055 | 10,099 | 4,044 | 7,985 | 3,412 | 8,092 | 3,507 | 5,005 | 2,268 | 7,982 | 3,320 | 9,227 | 3,699 | 6,475 | 2,793 | 7,026 | 3,014 | 5,609 | 2,677 | 3,268 | 1,459 | 3,959 | 1,924 | 5,152 | 2,253 | 5,587 | 2,352 | 5,393 | 2,297 |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 5,637 | 890 | 28,656 | 3,034 | 44,223 | 3,558 | 31,381 | 3,215 | 29,386 | 2,796 | 28,590 | 2,608 | 12,494 | 1,373 | 6,058 | 1,943 | 9,550 | 2,977 | 10,078 | 3,040 | 8,249 | 2,713 | 10,314 | 3,494 | 7,426 | 2,648 | 10,190 | 3,400 | 9,617 | 3,278 | 10,217 | 3,506 | 8,767 | 2,984 | 7,971 | 3,071 | 4,461 | 1,725 | 5,606 | 2,331 | 10,604 | 3,721 | 10,456 | 3,464 | 9,682 | 3,296 |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 871 | 132 | 5,610 | 589 | 14,796 | 1,322 | 7,795 | 943 | 9,828 | 1,013 | 7,868 | 818 | 2,883 | 366 | 1,371 | 432 | 2,819 | 903 | 3,272 | 1,095 | 2,590 | 905 | 2,064 | 758 | 2,083 | 666 | 2,665 | 894 | 2,550 | 864 | 1,695 | 597 | 2,416 | 800 | 1,655 | 634 | 839 | 322 | 1,125 | 429 | 2,651 | 940 | 2,738 | 958 | 2,717 | 927 |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 2,010 | 47 | 10,258 | 78 | 13,744 | 92 | 8,111 | 75 | 8,618 | 77 | 8,104 | 83 | 3,884 | 59 | 2,225 | 74 | 3,694 | 78 | 3,886 | 74 | 3,232 | 78 | 3,453 | 72 | 2,347 | 70 | 3,270 | 68 | 2,530 | 68 | 2,495 | 70 | 2,427 | 67 | 1,888 | 64 | 907 | 43 | 1,128 | 75 | 2,460 | 74 | 2,435 | 67 | 2,378 | 65 |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 185 | 10 | 938 | 19 | 1,751 | 19 | 860 | 14 | 834 | 10 | 501 | 13 | 244 | 8 | 124 | 10 | 113 | 10 | 165 | 11 | 121 | 11 | 155 | 11 | 189 | 9 | 242 | 6 | 79 | 13 | 56 | 8 | 103 | 8 | 171 | 13 | 35 | 9 | 65 | 7 | 93 | 10 | 149 | 7 | 194 | 7 |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | 138 | 12 | 860 | 20 | 1,634 | 19 | 799 | 20 | 1,013 | 27 | 1,065 | 20 | 622 | 15 | 294 | 13 | 371 | 28 | 613 | 24 | 442 | 39 | 357 | 30 | 331 | 17 | 520 | 36 | 514 | 36 | 159 | 21 | 191 | 20 | 110 | 20 | 26 | 6 | 90 | 14 | 260 | 31 | 308 | 46 | 302 | 29 |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | 242 | 5 | 1,252 | 10 | 1,249 | 8 | 399 | 9 | 344 | 9 | 317 | 5 | 21 | 2 | 25 | 5 | 20 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 150 | 4 | 760 | 10 | 871 | 8 | 484 | 10 | 539 | 7 | 345 | 8 | 68 | 3 | 19 | 3 | 24 | 2 | 47 | 3 | 47 | 2 | 14 | 1 | 30 | 1 | 32 | 1 | 27 | 4 | 8 | 1 | 18 | 1 | -- | -- | -- | -- | 47 | 2 | 61 | 4 | 45 | 3 | 52 | 4 |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering and . | 68 | 5 | 493 | 30 | 870 | 36 | 412 | 27 | 396 | 25 | 352 | 24 | 118 | 11 | 56 | 14 | 80 | 29 | 90 | 38 | 52 | 19 | 41 | 19 | 23 | 13 | 29 | 17 | 1 | 1 | 7 | 3 | 29 | 13 | -- | -- | 7 | 5 | 14 | 9 | 19 | 9 | 29 | 15 | 22 | 11 |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | -- | -- | -- | -- | -- | -- | -- | -- | 322 | 1 | 809 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | -- | -- |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | 97 | 6 | 575 | 6 | 743 | 6 | 557 | 6 | 373 | 6 | 339 | 5 | 189 | 3 | 102 | 4 | 120 | 5 | 148 | 5 | 105 | 4 | 17 | 3 | 45 | 4 | 129 | 4 | 43 | 4 | 10 | 2 | 84 | 4 | 47 | 4 | 30 | 1 | 78 | 3 | 96 | 4 | 150 | 5 | 203 | 4 |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 56 | 1 | 435 | 3 | 657 | 5 | 265 | 3 | 291 | 3 | 219 | 4 | 106 | 3 | 84 | 4 | 95 | 3 | 93 | 2 | 61 | 2 | 99 | 2 | 65 | 2 | 81 | 2 | 8 | 3 | 19 | 2 | 67 | 2 | 43 | 2 | 20 | 1 | 85 | 3 | 76 | 4 | 93 | 3 | 83 | 3 |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | 69 | 2 | 488 | 4 | 593 | 3 | 424 | 3 | 528 | 3 | 290 | 3 | 22 | 1 | 68 | 2 | 130 | 2 | 83 | 2 | 108 | 2 | 110 | 2 | 58 | 2 | 91 | 2 | 12 | 2 | 21 | 2 | 74 | 2 | 57 | 2 | -- | -- | 46 | 2 | 64 | 2 | 35 | 2 | 47 | 2 |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 558 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | -- | -- | 155 | 21 | 274 | 44 | 26 | 5 | 27 | 6 | 2 | 1 | 4 | 2 | 47 | 9 | 86 | 23 | 125 | 30 | 67 | 19 | 20 | 8 | 53 | 12 | 107 | 24 | 190 | 39 | 5 | 3 | 20 | 9 | 43 | 9 | 14 | 5 | 45 | 17 | 69 | 16 | 35 | 8 | 4 | 1 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 30 autonomous systems connected by 62 observed edges, built from 19,283 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 111 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 62 | 19,283 |
| AS-city | 111 | 212 | 19,283 |
- IXP nodes in AS-city graph: **3**

### February 2025

The AS-level graph for this period contains 34 autonomous systems connected by 69 observed edges, built from 84,850 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 124 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 34 | 69 | 84,850 |
| AS-city | 124 | 249 | 84,850 |
- IXP nodes in AS-city graph: **3**

### March 2025

The AS-level graph for this period contains 31 autonomous systems connected by 59 observed edges, built from 134,426 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 123 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 59 | 134,426 |
| AS-city | 123 | 251 | 134,426 |
- IXP nodes in AS-city graph: **2**

### April 2025

The AS-level graph for this period contains 32 autonomous systems connected by 63 observed edges, built from 78,467 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 138 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 32 | 63 | 78,467 |
| AS-city | 138 | 287 | 78,467 |
- IXP nodes in AS-city graph: **3**

### May 2025

The AS-level graph for this period contains 49 autonomous systems connected by 94 observed edges, built from 80,316 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 213 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 49 | 94 | 80,316 |
| AS-city | 213 | 464 | 80,316 |
- IXP nodes in AS-city graph: **3**

### June 2025

The AS-level graph for this period contains 42 autonomous systems connected by 74 observed edges, built from 77,487 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 175 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 42 | 74 | 77,487 |
| AS-city | 175 | 361 | 77,487 |
- IXP nodes in AS-city graph: **5**

### July 2025

The AS-level graph for this period contains 30 autonomous systems connected by 52 observed edges, built from 29,975 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 120 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 52 | 29,975 |
| AS-city | 120 | 213 | 29,975 |
- IXP nodes in AS-city graph: **4**

### August 2025

The AS-level graph for this period contains 33 autonomous systems connected by 56 observed edges, built from 15,036 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 339 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 56 | 15,036 |
| AS-city | 339 | 563 | 15,036 |
- IXP nodes in AS-city graph: **3**

### September 2025

The AS-level graph for this period contains 33 autonomous systems connected by 57 observed edges, built from 25,528 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 128 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 57 | 25,528 |
| AS-city | 128 | 241 | 25,540 |
- IXP nodes in AS-city graph: **4**

### October 2025

The AS-level graph for this period contains 38 autonomous systems connected by 76 observed edges, built from 27,615 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 221 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 38 | 76 | 27,615 |
| AS-city | 221 | 414 | 27,616 |
- IXP nodes in AS-city graph: **4**

### November 2025

The AS-level graph for this period contains 32 autonomous systems connected by 57 observed edges, built from 23,146 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 220 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 32 | 57 | 23,146 |
| AS-city | 220 | 398 | 23,146 |
- IXP nodes in AS-city graph: **3**

### December 2025

The AS-level graph for this period contains 40 autonomous systems connected by 71 observed edges, built from 24,860 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 165 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 40 | 71 | 24,860 |
| AS-city | 165 | 313 | 24,860 |
- IXP nodes in AS-city graph: **4**

### January 2026

The AS-level graph for this period contains 32 autonomous systems connected by 54 observed edges, built from 17,780 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 301 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 32 | 54 | 17,780 |
| AS-city | 301 | 505 | 17,780 |
- IXP nodes in AS-city graph: **3**

### February 2026

The AS-level graph for this period contains 31 autonomous systems connected by 53 observed edges, built from 25,510 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 386 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 53 | 25,510 |
| AS-city | 386 | 788 | 25,511 |
- IXP nodes in AS-city graph: **2**

### March 2026

The AS-level graph for this period contains 30 autonomous systems connected by 52 observed edges, built from 24,851 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 473 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 52 | 24,851 |
| AS-city | 473 | 831 | 24,851 |
- IXP nodes in AS-city graph: **2**

### April 2026

The AS-level graph for this period contains 37 autonomous systems connected by 60 observed edges, built from 21,247 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 133 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 60 | 21,247 |
| AS-city | 133 | 252 | 21,247 |
- IXP nodes in AS-city graph: **3**

### May 2026

The AS-level graph for this period contains 44 autonomous systems connected by 80 observed edges, built from 21,591 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 158 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 44 | 80 | 21,591 |
| AS-city | 158 | 327 | 21,592 |
- IXP nodes in AS-city graph: **5**

### June 2026

The AS-level graph for this period contains 31 autonomous systems connected by 59 observed edges, built from 17,602 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 141 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 31 | 59 | 17,602 |
| AS-city | 141 | 277 | 17,602 |
- IXP nodes in AS-city graph: **3**

### July 2026

The AS-level graph for this period contains 30 autonomous systems connected by 53 observed edges, built from 9,682 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 331 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 53 | 9,682 |
| AS-city | 331 | 600 | 9,682 |
- IXP nodes in AS-city graph: **3**

### August 2026

The AS-level graph for this period contains 34 autonomous systems connected by 67 observed edges, built from 12,353 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 175 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 34 | 67 | 12,353 |
| AS-city | 175 | 322 | 12,353 |
- IXP nodes in AS-city graph: **2**

### September 2026

The AS-level graph for this period contains 41 autonomous systems connected by 89 observed edges, built from 21,661 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 197 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 41 | 89 | 21,661 |
| AS-city | 197 | 383 | 21,661 |
- IXP nodes in AS-city graph: **2**

### October 2026

The AS-level graph for this period contains 38 autonomous systems connected by 77 observed edges, built from 22,107 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 210 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 38 | 77 | 22,107 |
| AS-city | 210 | 400 | 22,110 |
- IXP nodes in AS-city graph: **2**

### November 2026

The AS-level graph for this period contains 42 autonomous systems connected by 77 observed edges, built from 21,156 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 244 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 42 | 77 | 21,156 |
| AS-city | 244 | 403 | 21,156 |
- IXP nodes in AS-city graph: **3**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 636 km (median 364 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 8.0 | 7.6 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 635.7 / 363.6 | 635.7 / 363.6 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 628 km (median 358 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 627.8 / 358.2 | 627.8 / 358.2 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 614 km (median 348 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 614.0 / 347.6 | 614.0 / 347.6 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **7.3 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 659 km (median 381 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.3 / 8.0 | 7.3 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 659.0 / 380.8 | 659.0 / 380.8 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 732 km (median 450 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 731.7 / 449.8 | 731.7 / 449.8 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 699 km (median 415 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 699.4 / 414.7 | 699.4 / 414.7 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **7.5 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 667 km (median 392 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.5 / 8.0 | 7.5 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 667.3 / 391.7 | 667.3 / 391.7 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 629 km (median 433 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 629.4 / 433.3 | 629.4 / 433.3 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **7.5 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 701 km (median 469 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.5 / 8.0 | 7.5 / 8.0 |
| **AS Path Length** | 2.7 / 3.0 | 2.7 / 3.0 |
| **Geographic Distance (km)** | 700.6 / 469.3 | 700.6 / 469.3 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 679 km (median 584 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 8.0 | 7.7 / 8.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 678.7 / 584.1 | 678.7 / 584.1 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **7.8 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 715 km (median 649 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.8 / 8.0 | 7.8 / 8.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 714.5 / 648.6 | 714.5 / 648.6 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 708 km (median 548 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 8.0 | 7.6 / 8.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 708.3 / 547.6 | 708.3 / 547.6 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.9 autonomous systems** on average. The mean geographic path distance is 647 km (median 435 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.9 / 3.0 | 2.9 / 3.0 |
| **Geographic Distance (km)** | 646.8 / 435.4 | 646.8 / 435.4 |
| **Countries Traversed** | 2.4 / 2.0 | 2.4 / 2.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **7.5 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 614 km (median 434 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.5 / 8.0 | 7.5 / 8.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 614.1 / 434.2 | 614.1 / 434.2 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 587 km (median 406 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 586.7 / 405.8 | 586.7 / 405.8 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 672 km (median 473 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 8.0 | 7.4 / 8.0 |
| **AS Path Length** | 2.8 / 3.0 | 2.8 / 3.0 |
| **Geographic Distance (km)** | 672.1 / 473.0 | 672.1 / 473.0 |
| **Countries Traversed** | 2.3 / 2.0 | 2.3 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 1,005 km (median 786 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 8.0 | 8.3 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 1005.2 / 786.2 | 1005.2 / 786.2 |
| **Countries Traversed** | 2.9 / 3.0 | 2.9 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 1,216 km (median 823 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 8.0 | 8.3 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 1216.3 / 822.7 | 1216.3 / 822.7 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 1,106 km (median 800 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 8.0 | 7.7 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 1106.5 / 800.5 | 1106.5 / 800.5 |
| **Countries Traversed** | 2.7 / 2.0 | 2.7 / 2.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **8.4 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 980 km (median 914 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.4 / 8.0 | 8.4 / 8.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 979.9 / 913.5 | 979.9 / 913.5 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **8.4 IP hops** and cross **3.2 autonomous systems** on average. The mean geographic path distance is 1,043 km (median 898 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.4 / 8.0 | 8.4 / 8.0 |
| **AS Path Length** | 3.2 / 3.0 | 3.2 / 3.0 |
| **Geographic Distance (km)** | 1043.0 / 898.2 | 1043.0 / 898.2 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **8.0 IP hops** and cross **3.0 autonomous systems** on average. The mean geographic path distance is 935 km (median 608 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.0 / 8.0 | 8.0 / 8.0 |
| **AS Path Length** | 3.0 / 3.0 | 3.0 / 3.0 |
| **Geographic Distance (km)** | 934.6 / 608.4 | 934.6 / 608.4 |
| **Countries Traversed** | 2.9 / 2.0 | 2.9 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **8.6 IP hops** and cross **3.3 autonomous systems** on average. The mean geographic path distance is 998 km (median 620 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.6 / 8.0 | 8.6 / 8.0 |
| **AS Path Length** | 3.3 / 3.0 | 3.3 / 3.0 |
| **Geographic Distance (km)** | 998.2 / 619.7 | 998.2 / 619.7 |
| **Countries Traversed** | 3.1 / 2.0 | 3.1 / 2.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

With a crossing rate of $f_{\text{IXP}} = 11,934 / 19,992 = 59.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 59.7% of tests cross at least one IXP (11,934 / 19,992)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 90.8% | 0.91 | 13,139 |
| lju01 | 0.0% | 0.00 | 1,130 |
| tgd01 | 0.0% | 0.00 | 5,723 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **100.0%** | 242 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **100.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 97 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.9%), [B-IX](https://www.peeringdb.com/search?q=B-IX) (2.1%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **97.8%** | 138 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.8%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **79.2%** | 10,425 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (79.2%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **78.9%** | 185 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (78.9%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **76.8%** | 69 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (76.8%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **62.5%** | 56 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (62.5%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 35.8% | 2,010 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (35.2%), [VIX](https://www.peeringdb.com/search?q=VIX) (0.6%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 35.4% | 5,637 | [VIX](https://www.peeringdb.com/search?q=VIX) (24.7%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (10.8%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 27.6% | 871 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (27.6%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 4.4% | 68 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.4%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.0% | 150 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 34 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 10,529 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,403 | AT, BA | beg01 |
| [B-IX](https://www.peeringdb.com/search?q=B-IX) | 2 | BG | beg01 |

### February 2025

With a crossing rate of $f_{\text{IXP}} = 53,281 / 89,322 = 59.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 59.7% of tests cross at least one IXP (53,281 / 89,322)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 90.4% | 0.90 | 58,955 |
| lju01 | 0.0% | 0.00 | 1,468 |
| tgd01 | 0.0% | 0.00 | 28,899 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **100.0%** | 112 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **98.5%** | 267 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (98.5%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **95.4%** | 1,252 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.4%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **94.9%** | 488 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.9%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **93.4%** | 575 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (93.4%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **93.3%** | 860 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (93.3%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.2%** | 38,384 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.2%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **79.8%** | 435 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (79.8%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **79.5%** | 938 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (79.5%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | 43.9% | 155 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (43.9%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 38.6% | 10,258 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (38.6%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 38.1% | 28,656 | [VIX](https://www.peeringdb.com/search?q=VIX) (24.5%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (13.6%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.0%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 33.0% | 5,610 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (33.0%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 6.7% | 493 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (6.7%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 2.8% | 760 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.8%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 79 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 46,256 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 7,025 | BA | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 3 | BA | beg01 |

### March 2025

With a crossing rate of $f_{\text{IXP}} = 85,293 / 144,085 = 59.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 59.2% of tests cross at least one IXP (85,293 / 144,085)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 88.1% | 0.88 | 96,770 |
| tgd01 | 0.0% | 0.00 | 47,315 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 233 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **100.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **98.7%** | 743 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (98.7%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **98.3%** | 657 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (98.3%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **97.3%** | 1,249 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.3%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **96.1%** | 593 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.1%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **92.6%** | 1,751 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (92.6%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **88.2%** | 1,634 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (88.2%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **84.2%** | 62,176 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (84.2%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | 44.2% | 274 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (44.2%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 36.7% | 44,223 | [VIX](https://www.peeringdb.com/search?q=VIX) (22.2%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (14.5%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 36.1% | 13,744 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (36.1%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 34.8% | 14,796 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (34.8%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 1.0% | 870 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.0%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | 0.0% | 129 | -- |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.0% | 871 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 132 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 75,487 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 9,806 | BA | beg01 |

### April 2025

With a crossing rate of $f_{\text{IXP}} = 46,892 / 84,991 = 55.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.2% of tests cross at least one IXP (46,892 / 84,991)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 86.0% | 0.86 | 54,534 |
| tgd01 | 0.0% | 0.00 | 30,457 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 141 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **100.0%** | 399 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **100.0%** | 265 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 26 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **99.1%** | 424 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (99.1%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **97.8%** | 557 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.8%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **95.0%** | 799 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.0%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **85.5%** | 860 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (85.5%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **82.0%** | 33,068 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (82.0%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 37.1% | 7,795 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (37.1%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 35.0% | 31,381 | [VIX](https://www.peeringdb.com/search?q=VIX) (21.8%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (13.2%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 32.1% | 8,111 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (32.0%), [VIX](https://www.peeringdb.com/search?q=VIX) (0.1%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.7% | 412 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.7%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.2% | 484 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.2%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | 0.0% | 179 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 90 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 40,060 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 6,832 | AT, BA | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 3 | BA | beg01 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 48,467 / 86,510 = 56.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 56.0% of tests cross at least one IXP (48,467 / 86,510)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 142 |
| ams11 | 0.0% | 0.00 | 35 |
| ams54825 | 0.0% | 0.00 | 145 |
| beg01 | 86.7% | 0.87 | 55,912 |
| lhr04 | 0.0% | 0.00 | 29 |
| lhr07 | 0.0% | 0.00 | 33 |
| tgd01 | 0.0% | 0.00 | 30,214 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 198 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 27 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **100.0%** | 8 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 528 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **98.6%** | 291 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (98.6%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **97.9%** | 373 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.9%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **97.6%** | 1,013 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.6%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (7.8%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **97.1%** | 344 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.1%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **84.5%** | 834 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (84.5%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **84.1%** | 33,421 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (84.1%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 38.8% | 9,828 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (38.8%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 36.5% | 8,618 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (36.4%), [VIX](https://www.peeringdb.com/search?q=VIX) (0.1%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 33.8% | 29,386 | [VIX](https://www.peeringdb.com/search?q=VIX) (21.7%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (12.1%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 2.3% | 396 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (2.3%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 0.0% | 62 | -- |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | 0.0% | 204 | -- |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.0% | 539 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 118 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 322 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 42,082 | BG, RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 6,385 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 79 | CZ | beg01 |

### June 2025

With a crossing rate of $f_{\text{IXP}} = 46,295 / 83,393 = 55.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.5% of tests cross at least one IXP (46,295 / 83,393)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 610 |
| ams11 | 0.0% | 0.00 | 106 |
| ams54825 | 40.9% | 0.41 | 651 |
| beg01 | 87.3% | 0.87 | 52,701 |
| lhr04 | 0.0% | 0.00 | 6 |
| lhr07 | 0.0% | 0.00 | 12 |
| tgd01 | 0.0% | 0.00 | 29,307 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 71 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 2 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 290 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 339 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **99.5%** | 219 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (99.5%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **97.7%** | 1,065 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.7%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (7.7%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **95.2%** | 501 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.2%) |
| [AS8400](https://asrank.caida.org/asns/8400) | TELEKOM SRBIJA a.d. | **94.1%** | 34 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.1%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **94.0%** | 317 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.0%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.0%** | 33,837 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.0%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | 47.7% | 558 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (25.6%), [PITER-IX Moscow](https://www.peeringdb.com/search?q=PITER-IX%20Moscow) (22.0%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 39.3% | 7,868 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (39.3%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 33.8% | 28,590 | [VIX](https://www.peeringdb.com/search?q=VIX) (22.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (11.7%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 29.9% | 8,104 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (29.9%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 1.4% | 352 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (1.4%) |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 0.0% | 18 | -- |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | 0.0% | 52 | -- |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.0% | 345 | -- |
| [AS43940](https://asrank.caida.org/asns/43940) | Drustvo za telekomunikacije "MTEL". | 0.0% | 12 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 10 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 809 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 39,728 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 6,301 | BA | beg01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 143 | NL | ams54825 |
| [PITER-IX Moscow](https://www.peeringdb.com/search?q=PITER-IX%20Moscow) | 123 | NL | ams54825 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 82 | CZ | beg01 |

### July 2025

With a crossing rate of $f_{\text{IXP}} = 18,163 / 32,996 = 55.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.0% of tests cross at least one IXP (18,163 / 32,996)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 85.2% | 0.86 | 21,313 |
| sof01 | 0.0% | 0.00 | 9 |
| sof02 | 0.0% | 0.00 | 26 |
| tgd01 | 0.0% | 0.00 | 11,648 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **100.0%** | 21 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 4 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 22 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 189 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **99.1%** | 106 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (99.1%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **99.0%** | 622 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (92.4%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (24.0%), [VIX](https://www.peeringdb.com/search?q=VIX) (6.6%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **98.4%** | 244 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (98.4%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **80.3%** | 12,245 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (80.3%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 39.6% | 2,883 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (39.6%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 37.7% | 12,494 | [VIX](https://www.peeringdb.com/search?q=VIX) (20.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (17.8%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 32.7% | 3,884 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (32.7%) |
| [AS8400](https://asrank.caida.org/asns/8400) | TELEKOM SRBIJA a.d. | 5.4% | 37 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.4%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.8% | 118 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (0.8%) |
| [AS5391](https://asrank.caida.org/asns/5391) | Hrvatski Telekom d.d. | 0.0% | 55 | -- |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.0% | 68 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 4 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 15,628 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,535 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 149 | CZ | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 2 | RS | beg01 |

### August 2025

With a crossing rate of $f_{\text{IXP}} = 9,041 / 16,232 = 55.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.7% of tests cross at least one IXP (9,041 / 16,232)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 85.9% | 0.86 | 10,531 |
| mil06 | 0.0% | 0.00 | 1 |
| tgd01 | 0.0% | 0.00 | 5,700 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 6 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **100.0%** | 25 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 47 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 68 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 102 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **96.9%** | 294 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (73.1%), [VIX](https://www.peeringdb.com/search?q=VIX) (23.8%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **95.2%** | 84 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.2%) |
| [AS12810](https://asrank.caida.org/asns/12810) | VIPnet d.o.o. | **83.9%** | 31 | [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (83.9%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.9%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **80.5%** | 5,701 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (80.5%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 40.1% | 6,058 | [VIX](https://www.peeringdb.com/search?q=VIX) (22.1%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (18.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 38.9% | 2,225 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (38.7%), [VIX](https://www.peeringdb.com/search?q=VIX) (0.2%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 34.7% | 1,371 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (34.7%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 33.1% | 124 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (33.1%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (20.2%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 5.3% | 19 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (5.3%) |
| [AS5391](https://asrank.caida.org/asns/5391) | Hrvatski Telekom d.d. | 0.0% | 3 | -- |
| [AS13046](https://asrank.caida.org/asns/13046) | ISKON INTERNET d.d. za informatiku. | 0.0% | 2 | -- |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 56 | -- |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | 0.0% | 6 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 10 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 7,627 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,414 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 51 | AT, DE | beg01 |

### September 2025

With a crossing rate of $f_{\text{IXP}} = 14,653 / 27,331 = 53.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 53.6% of tests cross at least one IXP (14,653 / 27,331)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 87.6% | 0.88 | 16,727 |
| tgd01 | 0.0% | 0.00 | 10,604 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 39 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS42571](https://asrank.caida.org/asns/42571) | Telrad doo | **100.0%** | 20 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 86 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **100.0%** | 3 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 130 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 120 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **97.9%** | 95 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.9%) |
| [AS8400](https://asrank.caida.org/asns/8400) | TELEKOM SRBIJA a.d. | **95.5%** | 22 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.5%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **94.9%** | 371 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (69.8%), [VIX](https://www.peeringdb.com/search?q=VIX) (25.1%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **81.6%** | 10,127 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (81.6%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **65.5%** | 113 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (65.5%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (60.2%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 39.1% | 2,819 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (39.1%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 34.4% | 9,550 | [VIX](https://www.peeringdb.com/search?q=VIX) (21.0%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (13.5%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 28.6% | 3,694 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (28.6%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 3.8% | 80 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.8%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | 0.0% | 31 | -- |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | 0.0% | 24 | -- |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 12,558 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,095 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 68 | DE | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 2 | HU | beg01 |

### October 2025

With a crossing rate of $f_{\text{IXP}} = 15,806 / 28,913 = 54.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 54.7% of tests cross at least one IXP (15,806 / 28,913)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 91.5% | 0.96 | 17,280 |
| iad02 | 0.0% | 0.00 | 23 |
| iad03 | 0.0% | 0.00 | 25 |
| iad04 | 0.0% | 0.00 | 14 |
| lga04 | 0.0% | 0.00 | 22 |
| lga05 | 0.0% | 0.00 | 18 |
| lga06 | 0.0% | 0.00 | 12 |
| lga08 | 0.0% | 0.00 | 18 |
| tgd01 | 0.0% | 0.00 | 11,501 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 34 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **100.0%** | 93 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 83 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **99.3%** | 148 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (99.3%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **97.1%** | 613 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (86.3%), [VIX](https://www.peeringdb.com/search?q=VIX) (18.8%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **96.0%** | 125 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.0%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **82.6%** | 10,099 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (82.6%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **72.3%** | 47 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (72.3%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **65.8%** | 38 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (65.8%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 46.1% | 165 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (45.5%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (42.4%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 39.3% | 10,078 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (27.9%), [VIX](https://www.peeringdb.com/search?q=VIX) (18.6%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.2%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 38.9% | 3,272 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (38.9%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 26.1% | 3,886 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (26.1%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 6.7% | 90 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (6.7%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | 0.0% | 10 | -- |
| [AS204957](https://asrank.caida.org/asns/204957) | ITL-Bulgaria Ltd. | 0.0% | 132 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 14,583 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,987 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 70 | DE | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 17 | HU | beg01 |

### November 2025

With a crossing rate of $f_{\text{IXP}} = 13,798 / 23,154 = 59.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 59.6% of tests cross at least one IXP (13,798 / 23,154)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 97.3% | 1.10 | 14,176 |
| tgd01 | 0.0% | 0.00 | 8,978 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 32 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 47 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 32 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **100.0%** | 61 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 67 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **100.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 21 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **97.1%** | 105 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.1%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **95.4%** | 108 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.4%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **95.0%** | 442 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.0%), [VIX](https://www.peeringdb.com/search?q=VIX) (42.8%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.2%** | 7,985 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.2%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | **66.1%** | 121 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (66.1%), [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (59.5%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | **51.6%** | 8,249 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (51.6%), [VIX](https://www.peeringdb.com/search?q=VIX) (19.3%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 39.7% | 2,590 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (39.7%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 27.6% | 3,232 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (27.6%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 3.8% | 52 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (3.8%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 13,797 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,784 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 72 | DE | beg01 |

### December 2025

With a crossing rate of $f_{\text{IXP}} = 14,022 / 24,865 = 56.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 56.4% of tests cross at least one IXP (14,022 / 24,865)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 91.9% | 1.08 | 15,257 |
| fra04 | 0.0% | 0.00 | 4 |
| fra174 | 0.0% | 0.00 | 2 |
| fra396982 | 0.0% | 0.00 | 1 |
| tgd01 | 0.0% | 0.00 | 9,597 |
| zrh02 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 27 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 14 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 31 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 20 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 50 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 110 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 17 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **96.6%** | 357 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.6%), [VIX](https://www.peeringdb.com/search?q=VIX) (32.8%) |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | **90.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (90.0%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.7%** | 8,092 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.7%) |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | **62.6%** | 99 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (62.6%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 46.6% | 10,314 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (46.6%), [VIX](https://www.peeringdb.com/search?q=VIX) (21.4%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.0%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 38.7% | 155 | [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) (38.7%), [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (38.7%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 32.1% | 2,064 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (32.1%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 29.7% | 3,453 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (29.7%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 9.8% | 41 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (9.8%) |
| [AS3209](https://asrank.caida.org/asns/3209) | Vodafone GmbH | 0.0% | 3 | -- |
| [AS6805](https://asrank.caida.org/asns/6805) | Telefonica Germany GmbH & Co.OHG | 0.0% | 8 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 14,022 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,325 | AT, BA | beg01 |
| [Peering.cz](https://www.peeringdb.com/search?q=Peering.cz) | 60 | DE | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 1 | HU | beg01 |

### January 2026

With a crossing rate of $f_{\text{IXP}} = 9,406 / 17,780 = 52.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 52.9% of tests cross at least one IXP (9,406 / 17,780)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 83.0% | 1.02 | 11,331 |
| tgd01 | 0.0% | 0.00 | 6,449 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 19 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 53 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 58 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 45 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **97.6%** | 331 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.6%), [VIX](https://www.peeringdb.com/search?q=VIX) (7.6%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **93.8%** | 96 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (93.8%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **93.3%** | 30 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (93.3%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.6%** | 5,005 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.6%), [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (0.1%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | **52.5%** | 7,426 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (52.5%), [VIX](https://www.peeringdb.com/search?q=VIX) (28.1%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 29.5% | 2,347 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (29.5%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 23 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,083 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 65 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 189 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 9,402 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,110 | AT, BA | beg01 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 4 | NL | beg01 |

### February 2026

With a crossing rate of $f_{\text{IXP}} = 13,482 / 25,511 = 52.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 52.8% of tests cross at least one IXP (13,482 / 25,511)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 83.8% | 1.02 | 16,095 |
| tgd01 | 0.0% | 0.00 | 9,416 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8400](https://asrank.caida.org/asns/8400) | TELEKOM SRBIJA a.d. | **100.0%** | 21 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 70 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 32 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 22 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 107 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 60 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 91 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 129 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **97.3%** | 520 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.3%), [VIX](https://www.peeringdb.com/search?q=VIX) (22.5%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.8%** | 7,982 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.8%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 47.0% | 10,190 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (47.0%), [VIX](https://www.peeringdb.com/search?q=VIX) (27.4%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 29.3% | 3,270 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (29.3%) |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 4.5% | 242 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (4.5%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 29 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,665 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 81 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 13,482 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,910 | AT, BA | beg01 |

### March 2026

With a crossing rate of $f_{\text{IXP}} = 13,784 / 24,852 = 55.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.5% of tests cross at least one IXP (13,784 / 24,852)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 86.0% | 1.03 | 16,037 |
| tgd01 | 0.0% | 0.00 | 8,815 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 3 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 27 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 190 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 51 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 43 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **99.4%** | 514 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (99.4%), [VIX](https://www.peeringdb.com/search?q=VIX) (19.3%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **91.7%** | 12 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (91.7%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **84.2%** | 9,227 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (84.2%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 48.0% | 9,617 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (48.0%), [VIX](https://www.peeringdb.com/search?q=VIX) (27.4%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 22.1% | 2,530 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (22.1%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 1 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,550 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 8 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 79 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 13,784 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,738 | AT, BA | beg01 |

### April 2026

With a crossing rate of $f_{\text{IXP}} = 11,035 / 21,265 = 51.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 51.9% of tests cross at least one IXP (11,035 / 21,265)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 83.5% | 1.04 | 13,209 |
| ber02 | 0.0% | 0.00 | 48 |
| ham02 | 0.0% | 0.00 | 2 |
| tgd01 | 0.0% | 0.00 | 8,006 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 24 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 8 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 3 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 5 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 21 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 21 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **99.4%** | 159 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (99.4%), [VIX](https://www.peeringdb.com/search?q=VIX) (42.1%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.3%** | 6,475 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.3%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 46.2% | 10,217 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (46.1%), [VIX](https://www.peeringdb.com/search?q=VIX) (25.6%), [BiX](https://www.peeringdb.com/search?q=BiX) (0.0%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 27.0% | 2,495 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (27.0%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 50 | -- |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 7 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 1,695 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 19 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 56 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 11,033 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,682 | AT, BA | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 1 | HU | beg01 |

### May 2026

With a crossing rate of $f_{\text{IXP}} = 9,846 / 21,592 = 45.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 45.6% of tests cross at least one IXP (9,846 / 21,592)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 75.4% | 0.90 | 13,058 |
| ber02 | 0.0% | 0.00 | 239 |
| ham02 | 0.0% | 0.00 | 12 |
| tgd01 | 0.0% | 0.00 | 8,283 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 12 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 20 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **100.0%** | 74 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 84 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **94.8%** | 191 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.2%), [VIX](https://www.peeringdb.com/search?q=VIX) (36.6%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (0.5%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **81.7%** | 7,026 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (81.7%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **66.7%** | 18 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (66.7%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **66.7%** | 39 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (66.7%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **57.4%** | 68 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (57.4%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 33.9% | 8,767 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (32.3%), [VIX](https://www.peeringdb.com/search?q=VIX) (20.6%), [BiX](https://www.peeringdb.com/search?q=BiX) (1.6%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 28.3% | 2,427 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (28.2%), [CIX](https://www.peeringdb.com/search?q=CIX) (0.1%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 50 | -- |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 29 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,416 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 67 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 103 | -- |
| [AS209854](https://asrank.caida.org/asns/209854) | Cyberzone S.A. | 0.0% | 201 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 9,705 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,875 | AT, BA | beg01 |
| [BiX](https://www.peeringdb.com/search?q=BiX) | 137 | HU | beg01 |
| [CIX](https://www.peeringdb.com/search?q=CIX) | 3 | HR | tgd01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 1 | BG | beg01 |

### June 2026

With a crossing rate of $f_{\text{IXP}} = 8,560 / 17,602 = 48.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 48.6% of tests cross at least one IXP (8,560 / 17,602)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 80.2% | 0.99 | 10,674 |
| tgd01 | 0.0% | 0.00 | 6,928 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 6 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 43 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 2 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 47 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **96.4%** | 110 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (92.7%), [VIX](https://www.peeringdb.com/search?q=VIX) (37.3%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (3.6%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **94.7%** | 57 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.7%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **79.4%** | 5,609 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (79.4%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 42.4% | 7,971 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (42.4%), [VIX](https://www.peeringdb.com/search?q=VIX) (24.4%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 24.8% | 1,888 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (24.8%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 1,655 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 43 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 171 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 8,556 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,986 | AT, BA | beg01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 4 | BG | beg01 |

### July 2026

With a crossing rate of $f_{\text{IXP}} = 5,377 / 9,682 = 55.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.5% of tests cross at least one IXP (5,377 / 9,682)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 80.5% | 0.98 | 6,676 |
| fog202870 | 0.0% | 0.00 | 17 |
| tgd01 | 0.0% | 0.00 | 2,989 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **100.0%** | 26 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (92.3%), [VIX](https://www.peeringdb.com/search?q=VIX) (42.3%), [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) (7.7%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 52 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 14 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 23 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **100.0%** | 30 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **78.8%** | 3,268 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (78.8%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | **52.6%** | 4,461 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (52.6%), [VIX](https://www.peeringdb.com/search?q=VIX) (26.6%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 34.4% | 907 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (34.4%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 7 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 839 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 20 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 35 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 5,375 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 1,196 | AT | beg01 |
| [BIX.BG](https://www.peeringdb.com/search?q=BIX.BG) | 2 | BG | beg01 |

### August 2026

With a crossing rate of $f_{\text{IXP}} = 6,798 / 12,353 = 55.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.0% of tests cross at least one IXP (6,798 / 12,353)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 83.1% | 1.18 | 8,181 |
| fog202870 | 0.0% | 0.00 | 71 |
| tgd01 | 0.0% | 0.00 | 4,101 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 47 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 2 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **96.7%** | 90 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.7%), [VIX](https://www.peeringdb.com/search?q=VIX) (17.8%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **96.4%** | 28 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.4%) |
| [AS47959](https://asrank.caida.org/asns/47959) | Telinea d.o.o. | **96.3%** | 27 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.3%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **95.7%** | 46 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.7%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **95.6%** | 45 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.6%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **93.6%** | 78 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (93.6%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **87.5%** | 8 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (87.5%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **80.8%** | 3,959 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (80.8%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | **51.3%** | 5,606 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (51.3%), [VIX](https://www.peeringdb.com/search?q=VIX) (50.9%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 32.2% | 1,128 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (32.2%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 7.1% | 14 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (7.1%) |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 1,125 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 85 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 65 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 6,798 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,872 | AT | beg01 |

### September 2026

With a crossing rate of $f_{\text{IXP}} = 10,399 / 21,661 = 48.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 48.0% of tests cross at least one IXP (10,399 / 21,661)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 80.1% | 1.09 | 12,978 |
| fog202870 | 0.0% | 0.00 | 146 |
| tgd01 | 0.0% | 0.00 | 8,536 |
| uln10076 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **100.0%** | 61 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 2 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **97.9%** | 96 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.9%), [VIX](https://www.peeringdb.com/search?q=VIX) (1.0%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **97.6%** | 42 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.6%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **97.1%** | 69 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.1%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **96.9%** | 64 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.9%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **93.1%** | 260 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (93.1%), [VIX](https://www.peeringdb.com/search?q=VIX) (18.5%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **83.0%** | 5,152 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (83.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **80.0%** | 5 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (80.0%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 44.9% | 10,604 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (44.9%), [VIX](https://www.peeringdb.com/search?q=VIX) (34.6%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 32.0% | 2,460 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (32.0%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 19 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,651 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 76 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 93 | -- |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 10,399 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 3,718 | AT, BA | beg01 |

### October 2026

With a crossing rate of $f_{\text{IXP}} = 11,125 / 22,115 = 50.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 50.3% of tests cross at least one IXP (11,125 / 22,115)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 82.5% | 1.04 | 13,486 |
| dfw08 | 0.0% | 0.00 | 5 |
| dfw15830 | 0.0% | 0.00 | 1 |
| fog202870 | 0.0% | 0.00 | 141 |
| mia02 | 0.0% | 0.00 | 1 |
| mia04 | 0.0% | 0.00 | 2 |
| mia05 | 0.0% | 0.00 | 4 |
| sin396982 | 0.0% | 0.00 | 1 |
| tgd01 | 0.0% | 0.00 | 8,474 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **100.0%** | 38 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **100.0%** | 10 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 2 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **97.3%** | 150 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.3%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **94.5%** | 308 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.5%), [VIX](https://www.peeringdb.com/search?q=VIX) (29.9%) |
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **94.3%** | 35 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.3%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **94.3%** | 35 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (94.3%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **91.1%** | 45 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (91.1%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **84.2%** | 5,587 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (84.2%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 47.6% | 10,456 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (47.6%), [VIX](https://www.peeringdb.com/search?q=VIX) (26.8%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 34.9% | 2,435 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (34.9%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 29 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,738 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 93 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 149 | -- |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | 0.0% | 4 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 11,125 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 2,899 | AT, BA | beg01 |

### November 2026

With a crossing rate of $f_{\text{IXP}} = 10,816 / 21,159 = 51.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 51.1% of tests cross at least one IXP (10,816 / 21,159)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| beg01 | 82.5% | 1.18 | 13,110 |
| dfw02 | 0.0% | 0.00 | 3 |
| dfw03 | 0.0% | 0.00 | 2 |
| dfw08 | 0.0% | 0.00 | 4 |
| dfw13 | 0.0% | 0.00 | 1 |
| dfw15830 | 0.0% | 0.00 | 1 |
| dfw396982 | 0.0% | 0.00 | 3 |
| fog202870 | 0.0% | 0.00 | 112 |
| mia04 | 0.0% | 0.00 | 1 |
| mia05 | 0.0% | 0.00 | 1 |
| nuq03 | 0.0% | 0.00 | 2 |
| nuq08 | 100.0% | 1.00 | 1 |
| oma03 | 0.0% | 0.00 | 1 |
| slc396982 | 0.0% | 0.00 | 1 |
| sof01 | 0.0% | 0.00 | 1 |
| tgd01 | 0.0% | 0.00 | 7,915 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS59847](https://asrank.caida.org/asns/59847) | WIRAC.NET d.o.o. | **100.0%** | 4 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS202632](https://asrank.caida.org/asns/202632) | TXTV d.o.o. Tuzla | **100.0%** | 1 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (100.0%) |
| [AS212572](https://asrank.caida.org/asns/212572) | NEON Solucije d.o.o. Kalesija | **97.9%** | 47 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.9%) |
| [AS39826](https://asrank.caida.org/asns/39826) | Terc Trade Company d.o.o. | **97.5%** | 40 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.5%) |
| [AS35107](https://asrank.caida.org/asns/35107) | MEDIA SKY d.o.o. za proizvodnju, p. | **97.4%** | 39 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.4%) |
| [AS216200](https://asrank.caida.org/asns/216200) | Dinnet d.o.o. Gracanica | **97.0%** | 203 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (97.0%) |
| [AS35567](https://asrank.caida.org/asns/35567) | DASTO semtel d.o.o. | **96.2%** | 52 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (96.2%) |
| [AS21107](https://asrank.caida.org/asns/21107) | Blicnet d.o.o. | **95.7%** | 302 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (95.7%), [VIX](https://www.peeringdb.com/search?q=VIX) (32.8%) |
| [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike Srpske. | **85.8%** | 5,393 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (85.8%), [Equinix Palo Alto](https://www.peeringdb.com/search?q=Equinix%20Palo%20Alto) (0.0%) |
| [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | 48.2% | 9,682 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (48.2%), [VIX](https://www.peeringdb.com/search?q=VIX) (46.8%) |
| [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | 36.2% | 2,378 | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) (36.2%) |
| [AS16178](https://asrank.caida.org/asns/16178) | Logosoft , information engineering. | 0.0% | 22 | -- |
| [AS20875](https://asrank.caida.org/asns/20875) | HT d.o.o. Mostar | 0.0% | 2,717 | -- |
| [AS57869](https://asrank.caida.org/asns/57869) | MISS.NET d.o.o. | 0.0% | 83 | -- |
| [AS57888](https://asrank.caida.org/asns/57888) | Telesat d.o.o. | 0.0% | 194 | -- |
| [AS60588](https://asrank.caida.org/asns/60588) | VOIP TELECOM SAS | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 10,815 | RS | beg01 |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 4,630 | AT, BA | beg01 |
| [Equinix Palo Alto](https://www.peeringdb.com/search?q=Equinix%20Palo%20Alto) | 1 | US | nuq08 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **HR** is the most common transit country (36.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 36.8% | 7,362 |
| CZ | 5.3% | 1,052 |
| AT | 4.1% | 823 |
| DE | 3.6% | 724 |
| CH | 3.6% | 718 |
| IT | 3.6% | 718 |
| HU | 1.2% | 238 |
| RS | 0.5% | 99 |
| SI | 0.4% | 86 |
| BG | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 36.2% | 7,230 |
| RS | 6.5% | 1,294 |
| US | 6.2% | 1,242 |
| CZ | 4.7% | 944 |
| SE | 3.6% | 723 |
| DE | 3.6% | 722 |
| SI | 0.5% | 95 |

### February 2025

By IP geolocation, **HR** is the most common transit country (40.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 40.2% | 35,901 |
| CZ | 6.5% | 5,796 |
| AT | 1.4% | 1,264 |
| CH | 0.9% | 797 |
| IT | 0.9% | 797 |
| DE | 0.9% | 797 |
| HU | 0.4% | 351 |
| SI | 0.4% | 349 |
| RS | 0.3% | 266 |
| DK | 0.0% | 34 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 40.5% | 36,184 |
| US | 7.4% | 6,641 |
| CZ | 7.4% | 6,577 |
| RS | 7.1% | 6,380 |
| DE | 0.9% | 800 |
| SE | 0.9% | 797 |
| SI | 0.5% | 488 |
| DK | 0.0% | 34 |

### March 2025

By IP geolocation, **HR** is the most common transit country (41.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 41.3% | 59,515 |
| CZ | 7.5% | 10,855 |
| RS | 0.7% | 1,079 |
| AT | 0.2% | 316 |
| RO | 0.1% | 192 |
| HU | 0.1% | 192 |
| DK | 0.0% | 39 |
| SI | 0.0% | 27 |
| DE | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 42.4% | 61,114 |
| US | 8.6% | 12,416 |
| PL | 7.3% | 10,511 |
| RS | 6.1% | 8,768 |
| CZ | 1.2% | 1,713 |
| SI | 0.5% | 650 |
| DK | 0.1% | 154 |
| SE | 0.0% | 1 |

### April 2025

By IP geolocation, **HR** is the most common transit country (44.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 44.4% | 37,755 |
| CZ | 7.8% | 6,602 |
| AT | 4.2% | 3,573 |
| RS | 3.8% | 3,191 |
| BG | 1.0% | 855 |
| HU | 0.2% | 183 |
| SI | 0.0% | 21 |
| DE | 0.0% | 5 |
| NL | 0.0% | 4 |
| SK | 0.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 44.7% | 37,974 |
| US | 8.6% | 7,270 |
| RS | 6.5% | 5,522 |
| PL | 4.5% | 3,847 |
| SK | 4.1% | 3,461 |
| SE | 0.7% | 571 |
| SI | 0.5% | 433 |
| DK | 0.0% | 13 |
| GB | 0.0% | 5 |

### May 2025

By IP geolocation, **HR** is the most common transit country (43.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 43.8% | 37,884 |
| AT | 9.2% | 7,971 |
| CZ | 8.3% | 7,187 |
| RS | 6.5% | 5,586 |
| BG | 2.9% | 2,486 |
| DE | 0.4% | 311 |
| HU | 0.3% | 292 |
| SE | 0.1% | 92 |
| US | 0.1% | 85 |
| GB | 0.1% | 72 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 43.9% | 37,987 |
| US | 9.1% | 7,899 |
| RS | 6.3% | 5,477 |
| HU | 3.3% | 2,877 |
| DE | 3.2% | 2,735 |
| SK | 2.6% | 2,272 |
| SE | 1.0% | 886 |
| SI | 0.7% | 635 |
| GB | 0.2% | 189 |
| EU | 0.2% | 171 |

### June 2025

By IP geolocation, **HR** is the most common transit country (43.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 43.1% | 35,969 |
| CZ | 7.3% | 6,081 |
| RS | 6.8% | 5,682 |
| AT | 1.3% | 1,051 |
| DE | 0.7% | 607 |
| HU | 0.6% | 499 |
| SI | 0.5% | 384 |
| GB | 0.4% | 334 |
| US | 0.4% | 317 |
| SE | 0.2% | 200 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 43.0% | 35,843 |
| US | 8.7% | 7,225 |
| RS | 6.8% | 5,682 |
| GB | 4.4% | 3,658 |
| HU | 4.2% | 3,512 |
| SE | 1.2% | 988 |
| EU | 0.7% | 616 |
| SI | 0.7% | 571 |
| DE | 0.4% | 338 |
| IT | 0.0% | 12 |

### July 2025

By IP geolocation, **HR** is the most common transit country (45.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 45.7% | 15,066 |
| CZ | 9.5% | 3,120 |
| RS | 7.3% | 2,421 |
| AT | 2.2% | 730 |
| SI | 0.6% | 196 |
| HU | 0.6% | 183 |
| DE | 0.5% | 161 |
| SK | 0.1% | 36 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 45.0% | 14,863 |
| GB | 11.0% | 3,614 |
| US | 10.4% | 3,416 |
| RS | 8.0% | 2,648 |
| SE | 1.4% | 471 |
| DE | 0.5% | 149 |
| SI | 0.4% | 133 |

### August 2025

By IP geolocation, **HR** is the most common transit country (45.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 45.9% | 7,443 |
| CZ | 8.1% | 1,314 |
| RS | 2.1% | 339 |
| AT | 1.4% | 229 |
| DE | 0.6% | 102 |
| SI | 0.5% | 76 |
| GB | 0.2% | 40 |
| NL | 0.2% | 25 |
| HU | 0.1% | 21 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 46.0% | 7,459 |
| US | 10.4% | 1,685 |
| AT | 8.5% | 1,380 |
| RS | 8.4% | 1,360 |
| GB | 2.4% | 397 |
| SI | 0.9% | 143 |
| SE | 0.7% | 107 |
| CZ | 0.2% | 25 |
| NL | 0.2% | 25 |

### September 2025

By IP geolocation, **HR** is the most common transit country (48.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 48.3% | 13,191 |
| RS | 9.6% | 2,630 |
| CZ | 6.9% | 1,878 |
| AT | 0.8% | 227 |
| SI | 0.6% | 159 |
| DE | 0.4% | 107 |
| NL | 0.2% | 68 |
| HU | 0.2% | 42 |
| BG | 0.0% | 9 |
| RO | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 48.3% | 13,191 |
| RS | 9.6% | 2,635 |
| AT | 9.3% | 2,552 |
| US | 9.1% | 2,494 |
| SI | 0.9% | 237 |
| SE | 0.4% | 113 |
| CZ | 0.2% | 68 |
| NL | 0.2% | 68 |
| GB | 0.1% | 40 |

### October 2025

By IP geolocation, **HR** is the most common transit country (49.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 49.6% | 14,343 |
| CZ | 7.1% | 2,055 |
| RS | 2.3% | 674 |
| AT | 1.2% | 337 |
| SI | 0.6% | 170 |
| DE | 0.5% | 153 |
| HU | 0.3% | 93 |
| NL | 0.2% | 70 |
| SK | 0.0% | 14 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 49.6% | 14,338 |
| AT | 14.0% | 4,059 |
| RS | 9.9% | 2,872 |
| US | 9.5% | 2,742 |
| SE | 1.1% | 317 |
| PL | 1.0% | 294 |
| SI | 0.9% | 249 |
| GB | 0.3% | 82 |
| CZ | 0.2% | 70 |
| NL | 0.2% | 70 |

### November 2025

By IP geolocation, **HR** is the most common transit country (49.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 49.9% | 11,558 |
| RS | 9.6% | 2,215 |
| CZ | 6.1% | 1,423 |
| AT | 1.4% | 334 |
| SK | 1.3% | 297 |
| SI | 1.1% | 249 |
| DE | 0.5% | 106 |
| NL | 0.3% | 72 |
| HU | 0.2% | 42 |
| SE | 0.1% | 13 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 49.9% | 11,558 |
| PL | 24.7% | 5,717 |
| US | 10.9% | 2,526 |
| RS | 10.1% | 2,336 |
| SI | 1.3% | 299 |
| SE | 1.1% | 245 |
| CZ | 0.3% | 72 |
| NL | 0.3% | 72 |
| GB | 0.1% | 29 |
| DE | 0.0% | 2 |

### December 2025

By IP geolocation, **HR** is the most common transit country (49.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 49.1% | 12,214 |
| AL | 26.4% | 6,561 |
| CZ | 3.8% | 953 |
| RS | 3.6% | 898 |
| SK | 3.1% | 763 |
| AT | 2.3% | 577 |
| SI | 0.8% | 190 |
| DE | 0.7% | 162 |
| HU | 0.5% | 117 |
| NL | 0.2% | 60 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 49.1% | 12,197 |
| PL | 18.4% | 4,566 |
| RS | 9.8% | 2,427 |
| US | 9.4% | 2,344 |
| RO | 5.0% | 1,245 |
| SE | 1.6% | 404 |
| GB | 1.5% | 375 |
| SI | 1.1% | 270 |
| CZ | 0.2% | 60 |
| NL | 0.2% | 60 |

### January 2026

By IP geolocation, **HR** is the most common transit country (46.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 46.1% | 8,193 |
| RS | 7.5% | 1,331 |
| AT | 6.8% | 1,208 |
| AL | 6.7% | 1,191 |
| SK | 3.6% | 648 |
| DE | 1.0% | 180 |
| HU | 0.9% | 158 |
| SI | 0.7% | 121 |
| NL | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 45.9% | 8,158 |
| RS | 9.3% | 1,655 |
| PL | 9.2% | 1,627 |
| AT | 7.0% | 1,253 |
| RO | 6.7% | 1,184 |
| GB | 6.7% | 1,183 |
| US | 4.2% | 749 |
| SE | 1.8% | 320 |
| SI | 0.8% | 138 |

### February 2026

By IP geolocation, **HR** is the most common transit country (46.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 46.0% | 11,731 |
| RS | 9.0% | 2,296 |
| AT | 6.6% | 1,688 |
| SK | 3.0% | 766 |
| DE | 0.9% | 225 |
| HU | 0.8% | 194 |
| SI | 0.7% | 171 |
| FR | 0.0% | 1 |
| GB | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 45.9% | 11,697 |
| AT | 15.0% | 3,823 |
| RS | 9.1% | 2,314 |
| GB | 6.2% | 1,573 |
| US | 4.1% | 1,039 |
| PL | 3.8% | 976 |
| SE | 2.0% | 509 |
| IT | 1.1% | 270 |
| SI | 0.9% | 237 |

### March 2026

By IP geolocation, **HR** is the most common transit country (43.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 43.3% | 10,756 |
| RS | 7.7% | 1,910 |
| AT | 5.4% | 1,338 |
| SK | 2.4% | 591 |
| SI | 0.7% | 178 |
| IT | 0.4% | 104 |
| BG | 0.4% | 103 |
| DE | 0.3% | 77 |
| HU | 0.3% | 70 |
| SE | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 43.3% | 10,753 |
| IT | 16.1% | 4,009 |
| RS | 7.9% | 1,972 |
| GB | 5.0% | 1,246 |
| US | 4.0% | 1,001 |
| AT | 3.6% | 895 |
| SE | 1.3% | 326 |
| SI | 0.7% | 186 |

### April 2026

By IP geolocation, **HR** is the most common transit country (46.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 46.4% | 9,869 |
| RS | 8.3% | 1,765 |
| AT | 5.4% | 1,153 |
| SK | 4.0% | 852 |
| IT | 1.4% | 295 |
| BG | 1.4% | 294 |
| SI | 0.7% | 139 |
| DE | 0.3% | 73 |
| HU | 0.3% | 66 |
| RO | 0.2% | 50 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 46.3% | 9,841 |
| AT | 22.4% | 4,772 |
| RS | 8.6% | 1,820 |
| US | 5.9% | 1,253 |
| GB | 5.0% | 1,071 |
| SE | 2.2% | 466 |
| IT | 1.4% | 295 |
| SI | 0.7% | 159 |
| RO | 0.2% | 50 |
| SG | 0.0% | 6 |

### May 2026

By IP geolocation, **HR** is the dominant transit country, appearing in 51.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 51.5% **DOMINANT** | 11,111 |
| AT | 21.6% | 4,668 |
| DE | 9.7% | 2,101 |
| HU | 9.0% | 1,937 |
| IT | 8.1% | 1,759 |
| RS | 7.8% | 1,681 |
| SK | 3.5% | 746 |
| BG | 2.4% | 527 |
| AL | 1.5% | 333 |
| SE | 0.9% | 201 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 42.4% | 9,157 |
| SE | 13.2% | 2,849 |
| GB | 12.2% | 2,636 |
| RO | 10.9% | 2,351 |
| EU | 8.8% | 1,899 |
| RS | 8.1% | 1,743 |
| US | 6.4% | 1,377 |
| AT | 2.1% | 462 |
| AL | 1.5% | 333 |
| SI | 1.1% | 230 |

### June 2026

By IP geolocation, **HR** is the most common transit country (48.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 48.9% | 8,613 |
| AT | 28.4% | 5,002 |
| IT | 15.4% | 2,709 |
| DE | 15.4% | 2,705 |
| HU | 12.7% | 2,240 |
| RS | 8.1% | 1,422 |
| SK | 3.9% | 692 |
| BG | 3.4% | 606 |
| AL | 1.2% | 217 |
| US | 1.0% | 182 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 33.9% | 5,971 |
| RO | 19.5% | 3,426 |
| SE | 18.0% | 3,170 |
| EU | 15.5% | 2,728 |
| RS | 8.1% | 1,419 |
| US | 7.0% | 1,224 |
| GB | 5.5% | 971 |
| AL | 1.2% | 217 |
| IT | 1.1% | 194 |
| SI | 0.6% | 104 |

### July 2026

By IP geolocation, **HR** is the most common transit country (40.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 40.6% | 3,930 |
| AT | 24.8% | 2,400 |
| IT | 11.6% | 1,119 |
| HU | 10.0% | 973 |
| DE | 7.5% | 726 |
| RS | 5.9% | 576 |
| SK | 5.0% | 480 |
| BG | 4.3% | 413 |
| US | 1.1% | 106 |
| SI | 0.5% | 47 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 31.6% | 3,060 |
| RO | 25.1% | 2,431 |
| US | 10.6% | 1,029 |
| EU | 9.9% | 961 |
| SE | 9.7% | 943 |
| RS | 6.1% | 595 |
| GB | 3.9% | 381 |
| IT | 1.7% | 167 |
| SI | 0.5% | 47 |
| AL | 0.1% | 11 |

### August 2026

By IP geolocation, **HR** is the most common transit country (39.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 39.9% | 4,927 |
| AT | 37.1% | 4,589 |
| IT | 10.3% | 1,271 |
| HU | 8.5% | 1,047 |
| DE | 5.9% | 735 |
| SK | 5.0% | 618 |
| RS | 4.9% | 604 |
| BG | 1.4% | 177 |
| SI | 0.6% | 72 |
| SE | 0.4% | 52 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 35.3% | 4,363 |
| RO | 24.2% | 2,994 |
| SE | 9.7% | 1,197 |
| EU | 9.0% | 1,112 |
| US | 8.7% | 1,079 |
| RS | 6.2% | 770 |
| GB | 4.4% | 546 |
| IT | 1.3% | 159 |
| SI | 0.7% | 81 |
| SG | 0.1% | 7 |

### September 2026

By IP geolocation, **HR** is the most common transit country (40.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 40.6% | 8,784 |
| AT | 34.2% | 7,403 |
| HU | 14.5% | 3,131 |
| IT | 14.2% | 3,081 |
| DE | 7.6% | 1,644 |
| SK | 5.8% | 1,266 |
| RS | 3.5% | 749 |
| BG | 0.9% | 201 |
| SE | 0.6% | 129 |
| SI | 0.6% | 125 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 37.1% | 8,035 |
| SE | 15.8% | 3,413 |
| EU | 14.6% | 3,158 |
| SK | 12.5% | 2,710 |
| RO | 9.1% | 1,962 |
| RS | 7.7% | 1,676 |
| US | 7.5% | 1,635 |
| GB | 5.7% | 1,238 |
| AT | 1.1% | 247 |
| SI | 0.9% | 188 |

### October 2026

By IP geolocation, **HR** is the most common transit country (48.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 48.4% | 10,697 |
| IT | 14.3% | 3,171 |
| DE | 13.7% | 3,040 |
| AT | 13.3% | 2,940 |
| HU | 12.3% | 2,714 |
| SK | 4.6% | 1,017 |
| RS | 3.8% | 840 |
| BG | 1.6% | 357 |
| FR | 1.3% | 288 |
| GB | 0.8% | 167 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 34.2% | 7,558 |
| AT | 23.3% | 5,150 |
| SE | 16.6% | 3,680 |
| EU | 15.1% | 3,337 |
| RS | 7.2% | 1,588 |
| US | 6.0% | 1,329 |
| GB | 5.2% | 1,160 |
| FR | 0.8% | 178 |
| AL | 0.7% | 164 |
| SI | 0.7% | 160 |

### November 2026

By IP geolocation, **HR** is the most common transit country (46.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 46.8% | 9,898 |
| AT | 13.6% | 2,875 |
| IT | 13.5% | 2,851 |
| DE | 12.7% | 2,695 |
| HU | 11.3% | 2,383 |
| RS | 8.7% | 1,847 |
| SK | 4.1% | 868 |
| BG | 3.2% | 667 |
| FR | 1.0% | 222 |
| SE | 1.0% | 217 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| HR | 34.2% | 7,236 |
| AT | 22.9% | 4,850 |
| SE | 15.2% | 3,210 |
| EU | 14.3% | 3,034 |
| RS | 7.2% | 1,522 |
| US | 6.5% | 1,371 |
| GB | 5.7% | 1,200 |
| FR | 1.0% | 210 |
| AL | 0.9% | 185 |
| SI | 0.7% | 153 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from BA is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

19,992 of 19,992 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 59.5% | 11,900 |
| `BA -> HR -> ME` | 28.2% | 5,629 |
| `BA -> HR -> CZ -> RS` | 4.9% | 982 |
| `BA -> AT -> DE -> CH -> IT -> SI` | 1.6% | 315 |
| `BA -> HR -> SI` | 1.1% | 219 |
| `BA -> SI` | 0.9% | 185 |
| `BA -> HR -> AT -> DE -> CH -> IT -> SI` | 0.9% | 171 |
| `BA -> HU -> AT -> DE -> CH -> IT -> SI` | 0.8% | 153 |
| `BA -> HR -> RS` | 0.7% | 140 |
| `BA -> RS -> HR -> ME` | 0.5% | 93 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 60.0% | 11,999 |
| BA → HR | 36.3% | 7,266 |
| HR → ME | 28.6% | 5,723 |
| CZ → RS | 5.3% | 1,052 |
| HR → CZ | 4.9% | 982 |
| AT → DE | 3.6% | 720 |
| DE → CH | 3.6% | 718 |
| CH → IT | 3.6% | 718 |
| IT → SI | 3.6% | 718 |
| BA → AT | 1.6% | 317 |
| HR → SI | 1.2% | 247 |
| BA → SI | 1.2% | 245 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 13,238 | 7 | BA (91%) *(first hop)* | -- |
| HR | 7,362 | 4 | BA (99%) *(first hop)* | -- |
| ME | 5,723 | 1 | HR (100%) **gated** | HR |
| SI | 1,216 | 4 | IT (59%) | -- |
| CZ | 1,052 | 3 | HR (93%) **gated** | -- |
| AT | 823 | 5 | BA (39%) *(first hop)* | -- |
| DE | 724 | 2 | AT (99%) **gated** | -- |
| CH | 718 | 1 | DE (100%) **gated** | AT, DE |
| IT | 718 | 1 | CH (100%) **gated** | AT, CH, DE |
| HU | 238 | 3 | BA (65%) *(first hop)* | -- |
| BG | 4 | 2 | BA (50%) *(first hop)* | -- |
| SK | 4 | 1 | AT (100%) **gated** | AT, DE, SI |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (93%), **DE** behind **AT** (99%), **CH** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

89,322 of 89,322 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 58.6% | 52,338 |
| `BA -> HR -> ME` | 32.1% | 28,646 |
| `BA -> HR -> CZ -> RS` | 6.1% | 5,439 |
| `BA -> HR -> RS` | 0.8% | 741 |
| `BA -> AT -> DE -> CH -> IT -> SI` | 0.4% | 345 |
| `BA -> HR -> SI` | 0.4% | 317 |
| `BA -> SI` | 0.3% | 260 |
| `BA -> RS -> HR -> ME` | 0.2% | 220 |
| `BA -> HU -> AT -> DE -> CH -> IT -> SI` | 0.2% | 206 |
| `BA -> HR -> AT -> DE -> CH -> IT -> SI` | 0.2% | 155 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 58.9% | 52,604 |
| BA → HR | 39.9% | 35,650 |
| HR → ME | 32.4% | 28,897 |
| CZ → RS | 6.5% | 5,796 |
| HR → CZ | 6.1% | 5,439 |
| AT → DE | 0.9% | 797 |
| DE → CH | 0.9% | 797 |
| CH → IT | 0.9% | 797 |
| IT → SI | 0.9% | 797 |
| HR → RS | 0.8% | 741 |
| HR → SI | 0.6% | 504 |
| BA → SI | 0.5% | 422 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 59,221 | 6 | BA (89%) *(first hop)* | -- |
| HR | 35,901 | 3 | BA (99%) *(first hop)* | -- |
| ME | 28,899 | 2 | HR (100%) **gated** | -- |
| CZ | 5,796 | 4 | HR (94%) **gated** | -- |
| SI | 1,817 | 5 | IT (44%) | -- |
| AT | 1,264 | 4 | BA (28%) *(first hop)* | -- |
| DE | 797 | 1 | AT (100%) **gated** | AT |
| CH | 797 | 1 | DE (100%) **gated** | AT, DE |
| IT | 797 | 1 | CH (100%) **gated** | AT, CH, DE |
| HU | 351 | 2 | BA (74%) *(first hop)* | -- |
| DK | 34 | 1 | BA (100%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (94%), **DE** behind **AT** (100%), **CH** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

144,085 of 144,085 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 58.6% | 84,497 |
| `BA -> HR -> ME` | 31.9% | 46,026 |
| `BA -> HR -> CZ -> RS` | 7.3% | 10,590 |
| `BA -> HR -> RS` | 1.0% | 1,468 |
| `BA -> RS -> HR -> ME` | 0.6% | 887 |
| `BA -> HR -> AT -> CZ -> RS` | 0.1% | 146 |
| `BA -> RS -> RO -> HU -> HR -> ME` | 0.1% | 112 |
| `BA -> CZ -> HR -> ME` | 0.1% | 110 |
| `BA -> RS -> AT -> RO -> HU -> HR -> ME` | 0.1% | 80 |
| `BA -> DK -> HR -> ME` | 0.0% | 38 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 59.4% | 85,576 |
| BA → HR | 40.4% | 58,250 |
| HR → ME | 32.8% | 47,291 |
| CZ → RS | 7.5% | 10,745 |
| HR → CZ | 7.3% | 10,590 |
| HR → RS | 1.0% | 1,468 |
| RS → HR | 0.6% | 887 |
| RO → HU | 0.1% | 192 |
| HU → HR | 0.1% | 192 |
| HR → AT | 0.1% | 162 |
| AT → CZ | 0.1% | 146 |
| BA → CZ | 0.1% | 115 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 97,849 | 5 | BA (87%) *(first hop)* | -- |
| HR | 59,515 | 7 | BA (98%) *(first hop)* | -- |
| ME | 47,315 | 2 | HR (100%) **gated** | -- |
| CZ | 10,855 | 4 | HR (98%) **gated** | -- |
| AT | 316 | 4 | HR (51%) | -- |
| RO | 192 | 2 | RS (58%) | RS |
| HU | 192 | 1 | RO (100%) **gated** | RO, RS |
| DK | 39 | 1 | BA (100%) *(first hop)* | -- |
| SI | 27 | 1 | BA (100%) *(first hop)* | -- |
| DE | 4 | 1 | HR (100%) **gated** | HR |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (98%), **HU** behind **RO** (100%), **DE** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

84,991 of 84,991 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 53.7% | 45,614 |
| `BA -> HR -> ME` | 29.5% | 25,103 |
| `BA -> HR -> CZ -> RS` | 6.9% | 5,879 |
| `BA -> RS -> HR -> ME` | 3.7% | 3,186 |
| `BA -> AT -> HR -> ME` | 2.5% | 2,122 |
| `BA -> BG -> RS` | 1.0% | 824 |
| `BA -> AT -> RS` | 0.9% | 725 |
| `BA -> HR -> RS` | 0.8% | 698 |
| `BA -> HR -> AT -> CZ -> RS` | 0.6% | 521 |
| `BA -> HR -> HU -> AT -> CZ -> RS` | 0.2% | 137 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 57.4% | 48,802 |
| BA → HR | 38.1% | 32,370 |
| HR → ME | 35.8% | 30,449 |
| CZ → RS | 7.8% | 6,602 |
| HR → CZ | 7.0% | 5,915 |
| RS → HR | 3.8% | 3,189 |
| BA → AT | 3.4% | 2,887 |
| AT → HR | 2.5% | 2,161 |
| BA → BG | 1.0% | 855 |
| BG → RS | 1.0% | 824 |
| AT → RS | 0.9% | 747 |
| HR → RS | 0.8% | 701 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 57,725 | 9 | BA (85%) *(first hop)* | -- |
| HR | 37,755 | 6 | BA (86%) *(first hop)* | -- |
| ME | 30,457 | 2 | HR (100%) **gated** | -- |
| CZ | 6,602 | 6 | HR (90%) **gated** | -- |
| AT | 3,573 | 5 | BA (81%) *(first hop)* | -- |
| BG | 855 | 1 | BA (100%) *(first hop)* | -- |
| HU | 183 | 3 | HR (76%) | -- |
| SI | 21 | 3 | HR (48%) | -- |
| DE | 5 | 1 | AT (100%) **gated** | AT, HR |
| NL | 4 | 1 | BA (100%) *(first hop)* | -- |
| SK | 3 | 1 | HU (100%) **gated** | HU |
| RO | 2 | 2 | AT (50%) | RS |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (90%), **DE** behind **AT** (100%), **SK** behind **HU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

86,510 of 86,510 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 50.5% | 43,723 |
| `BA -> HR -> ME` | 22.3% | 19,251 |
| `BA -> HR -> CZ -> RS` | 7.2% | 6,243 |
| `BA -> RS -> HR -> ME` | 6.4% | 5,574 |
| `BA -> AT -> HR -> ME` | 6.1% | 5,234 |
| `BA -> BG -> RS` | 2.7% | 2,360 |
| `BA -> AT -> RS` | 1.9% | 1,686 |
| `BA -> HR -> AT -> CZ -> RS` | 0.7% | 598 |
| `BA -> HR -> RS` | 0.6% | 546 |
| `BA -> DE -> RS` | 0.3% | 236 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 57.0% | 49,309 |
| HR → ME | 34.9% | 30,196 |
| BA → HR | 31.0% | 26,819 |
| CZ → RS | 8.3% | 7,187 |
| BA → AT | 8.3% | 7,167 |
| HR → CZ | 7.3% | 6,340 |
| RS → HR | 6.4% | 5,574 |
| AT → HR | 6.2% | 5,354 |
| BA → BG | 2.9% | 2,485 |
| BG → RS | 2.7% | 2,361 |
| AT → RS | 2.0% | 1,702 |
| AT → CZ | 1.0% | 829 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 61,498 | 9 | BA (80%) *(first hop)* | -- |
| HR | 37,884 | 5 | BA (71%) *(first hop)* | -- |
| ME | 30,214 | 2 | HR (100%) **gated** | -- |
| AT | 7,971 | 5 | BA (90%) *(first hop)* | -- |
| CZ | 7,187 | 4 | HR (88%) **gated** | -- |
| BG | 2,486 | 2 | BA (100%) *(first hop)* | -- |
| NL | 322 | 3 | BA (55%) *(first hop)* | -- |
| DE | 311 | 3 | BA (76%) *(first hop)* | -- |
| HU | 292 | 4 | HR (55%) | -- |
| GB | 134 | 4 | SE (36%) | -- |
| SE | 92 | 1 | BA (100%) *(first hop)* | -- |
| US | 85 | 3 | SE (52%) | -- |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (88%), **IT** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

83,393 of 83,393 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 54.4% | 45,378 |
| `BA -> HR -> ME` | 28.3% | 23,605 |
| `BA -> RS -> HR -> ME` | 6.8% | 5,672 |
| `BA -> HR -> CZ -> RS` | 6.3% | 5,254 |
| `BA -> HR -> RS` | 0.8% | 662 |
| `BA -> NL` | 0.7% | 602 |
| `BA -> HR -> AT -> CZ -> RS` | 0.6% | 540 |
| `BA -> SI -> DE -> AT -> HU -> RS` | 0.3% | 223 |
| `BA -> HR -> HU -> AT -> CZ -> RS` | 0.2% | 195 |
| `BA -> DE -> RS` | 0.2% | 161 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 61.2% | 51,050 |
| BA → HR | 36.3% | 30,270 |
| HR → ME | 35.1% | 29,304 |
| CZ → RS | 7.3% | 6,075 |
| RS → HR | 6.8% | 5,682 |
| HR → CZ | 6.3% | 5,254 |
| AT → CZ | 1.0% | 817 |
| HR → RS | 0.8% | 662 |
| BA → NL | 0.7% | 602 |
| HR → AT | 0.7% | 546 |
| BA → SI | 0.5% | 384 |
| SI → DE | 0.4% | 334 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 58,383 | 9 | BA (87%) *(first hop)* | -- |
| HR | 35,969 | 5 | BA (84%) *(first hop)* | -- |
| ME | 29,307 | 2 | HR (100%) **gated** | -- |
| CZ | 6,081 | 3 | HR (86%) **gated** | -- |
| NL | 1,367 | 5 | BA (44%) *(first hop)* | -- |
| AT | 1,051 | 4 | HR (52%) | -- |
| DE | 607 | 3 | SI (55%) | -- |
| HU | 499 | 4 | AT (45%) | -- |
| SI | 384 | 1 | BA (100%) *(first hop)* | -- |
| GB | 352 | 3 | BA (45%) *(first hop)* | -- |
| US | 317 | 3 | BA (39%) *(first hop)* | -- |
| SE | 200 | 1 | BA (100%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (86%), **IT** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

32,996 of 32,996 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 53.5% | 17,656 |
| `BA -> HR -> ME` | 27.9% | 9,213 |
| `BA -> HR -> CZ -> RS` | 7.4% | 2,452 |
| `BA -> RS -> HR -> ME` | 7.2% | 2,382 |
| `BA -> HR -> RS` | 1.5% | 484 |
| `BA -> HR -> AT -> CZ -> RS` | 1.0% | 317 |
| `BA -> HR -> HU -> AT -> CZ -> RS` | 0.5% | 154 |
| `BA -> SI -> DE -> AT -> CZ -> RS` | 0.5% | 149 |
| `BA -> ME` | 0.1% | 47 |
| `BA -> SI -> AT -> RS` | 0.1% | 41 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 60.8% | 20,073 |
| BA → HR | 38.4% | 12,678 |
| HR → ME | 35.2% | 11,601 |
| CZ → RS | 9.5% | 3,120 |
| HR → CZ | 7.4% | 2,452 |
| RS → HR | 7.2% | 2,386 |
| AT → CZ | 1.9% | 620 |
| HR → RS | 1.5% | 484 |
| HR → AT | 1.1% | 357 |
| BA → SI | 0.6% | 196 |
| HU → AT | 0.5% | 169 |
| HR → HU | 0.5% | 160 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 23,734 | 7 | BA (85%) *(first hop)* | -- |
| HR | 15,066 | 3 | BA (84%) *(first hop)* | -- |
| ME | 11,648 | 2 | HR (100%) **gated** | -- |
| CZ | 3,120 | 5 | HR (79%) | -- |
| AT | 730 | 5 | HR (49%) | -- |
| SI | 196 | 1 | BA (100%) *(first hop)* | -- |
| HU | 183 | 3 | HR (87%) **gated** | -- |
| DE | 161 | 2 | SI (93%) **gated** | -- |
| SK | 36 | 1 | AT (100%) **gated** | AT, HR |
| BG | 35 | 2 | AT (77%) | RS |

Gated relationships found: **ME** behind **HR** (100%), **HU** behind **HR** (87%), **DE** behind **SI** (93%), **SK** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

16,232 of 16,232 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 53.5% | 8,678 |
| `BA -> HR -> ME` | 33.0% | 5,351 |
| `BA -> HR -> CZ -> RS` | 7.9% | 1,289 |
| `BA -> RS -> HR -> ME` | 2.1% | 339 |
| `BA -> HR -> RS` | 2.1% | 334 |
| `BA -> SI -> AT -> RS` | 0.5% | 74 |
| `BA -> HR -> AT -> DE -> GB -> RS` | 0.2% | 32 |
| `BA -> HR -> AT -> DE -> RS` | 0.2% | 29 |
| `BA -> AT -> RS` | 0.2% | 26 |
| `BA -> HR -> AT -> CZ -> RS` | 0.2% | 25 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 55.6% | 9,017 |
| BA → HR | 43.8% | 7,103 |
| HR → ME | 35.1% | 5,691 |
| CZ → RS | 8.1% | 1,314 |
| HR → CZ | 7.9% | 1,289 |
| RS → HR | 2.1% | 339 |
| HR → RS | 2.1% | 334 |
| HR → AT | 0.7% | 108 |
| AT → RS | 0.6% | 102 |
| AT → DE | 0.6% | 101 |
| BA → SI | 0.5% | 76 |
| SI → AT | 0.5% | 74 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 10,870 | 8 | BA (83%) *(first hop)* | -- |
| HR | 7,443 | 3 | BA (95%) *(first hop)* | -- |
| ME | 5,700 | 2 | HR (100%) **gated** | -- |
| CZ | 1,314 | 2 | HR (98%) **gated** | HR |
| AT | 229 | 4 | HR (47%) | -- |
| DE | 102 | 2 | AT (99%) **gated** | AT, HR |
| SI | 76 | 1 | BA (100%) *(first hop)* | -- |
| GB | 40 | 1 | DE (100%) **gated** | AT, DE, HR |
| NL | 25 | 2 | DE (96%) **gated** | AT, HR |
| HU | 21 | 1 | HR (100%) **gated** | HR |
| IT | 1 | 1 | BA (100%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (98%), **DE** behind **AT** (99%), **GB** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

27,331 of 27,331 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 51.1% | 13,968 |
| `BA -> HR -> ME` | 29.1% | 7,951 |
| `BA -> RS -> HR -> ME` | 9.6% | 2,626 |
| `BA -> HR -> CZ -> RS` | 6.8% | 1,857 |
| `BA -> HR -> RS` | 2.2% | 610 |
| `BA -> SI -> AT -> RS` | 0.3% | 93 |
| `BA -> SI -> RS` | 0.2% | 61 |
| `BA -> HR -> AT -> DE -> NL -> RS` | 0.2% | 50 |
| `BA -> HR -> HU -> AT -> DE -> RS` | 0.1% | 23 |
| `BA -> HR -> AT -> CZ -> RS` | 0.1% | 18 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 60.7% | 16,594 |
| HR → ME | 38.8% | 10,592 |
| BA → HR | 38.6% | 10,550 |
| RS → HR | 9.6% | 2,630 |
| CZ → RS | 6.9% | 1,878 |
| HR → CZ | 6.8% | 1,857 |
| HR → RS | 2.2% | 610 |
| BA → SI | 0.6% | 159 |
| AT → DE | 0.4% | 105 |
| AT → RS | 0.4% | 102 |
| SI → AT | 0.3% | 93 |
| HR → AT | 0.3% | 93 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 19,357 | 10 | BA (86%) *(first hop)* | -- |
| HR | 13,191 | 4 | BA (80%) *(first hop)* | -- |
| ME | 10,604 | 2 | HR (100%) **gated** | -- |
| CZ | 1,878 | 4 | HR (99%) **gated** | -- |
| AT | 227 | 4 | SI (41%) | -- |
| SI | 159 | 1 | BA (100%) *(first hop)* | -- |
| DE | 107 | 2 | AT (98%) **gated** | AT, HR |
| NL | 68 | 2 | DE (97%) **gated** | AT, HR |
| HU | 42 | 3 | HR (93%) **gated** | -- |
| BG | 9 | 1 | BA (100%) *(first hop)* | -- |
| RO | 2 | 1 | BA (100%) *(first hop)* | -- |
| SK | 2 | 1 | HU (100%) **gated** | HU |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (99%), **DE** behind **AT** (98%), **NL** behind **DE** (97%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

28,913 of 28,913 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 49.3% | 14,257 |
| `BA -> HR -> ME` | 37.2% | 10,767 |
| `BA -> HR -> CZ -> RS` | 6.9% | 1,981 |
| `BA -> RS -> HR -> ME` | 2.3% | 673 |
| `BA -> HR -> RS` | 2.3% | 668 |
| `BA -> US` | 0.5% | 132 |
| `BA -> SI -> AT -> RS` | 0.4% | 115 |
| `BA -> HR -> AT -> DE -> RS` | 0.2% | 55 |
| `BA -> HR -> AT -> DE -> NL -> RS` | 0.2% | 47 |
| `BA -> HR -> AT -> CZ -> RS` | 0.2% | 45 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 51.6% | 14,931 |
| BA → HR | 47.1% | 13,625 |
| HR → ME | 39.7% | 11,485 |
| CZ → RS | 7.1% | 2,055 |
| HR → CZ | 6.9% | 1,981 |
| RS → HR | 2.3% | 673 |
| HR → RS | 2.3% | 668 |
| BA → SI | 0.6% | 170 |
| HR → AT | 0.5% | 156 |
| AT → DE | 0.5% | 151 |
| BA → US | 0.5% | 132 |
| AT → RS | 0.4% | 126 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 17,954 | 9 | BA (83%) *(first hop)* | -- |
| HR | 14,343 | 5 | BA (95%) *(first hop)* | -- |
| ME | 11,501 | 2 | HR (100%) **gated** | -- |
| CZ | 2,055 | 4 | HR (96%) **gated** | -- |
| AT | 337 | 4 | HR (46%) | -- |
| SI | 170 | 1 | BA (100%) *(first hop)* | -- |
| DE | 153 | 3 | AT (99%) **gated** | HR |
| US | 132 | 1 | BA (100%) *(first hop)* | -- |
| HU | 93 | 3 | HR (57%) | -- |
| NL | 70 | 2 | DE (99%) **gated** | AT, HR |
| SK | 14 | 1 | HU (100%) **gated** | HU |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (96%), **DE** behind **AT** (99%), **NL** behind **DE** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

23,154 of 23,154 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 48.9% | 11,324 |
| `BA -> HR -> ME` | 29.1% | 6,749 |
| `BA -> RS -> HR -> ME` | 9.6% | 2,215 |
| `BA -> HR -> CZ -> RS` | 6.0% | 1,395 |
| `BA -> HR -> RS` | 3.3% | 775 |
| `BA -> HR -> SK -> RS` | 1.2% | 272 |
| `BA -> SI -> AT -> RS` | 0.8% | 189 |
| `BA -> SI -> RS` | 0.2% | 53 |
| `BA -> HR -> AT -> DE -> NL -> RS` | 0.2% | 38 |
| `BA -> HR -> AT -> CZ -> RS` | 0.1% | 27 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 58.5% | 13,539 |
| BA → HR | 40.3% | 9,333 |
| HR → ME | 38.8% | 8,974 |
| RS → HR | 9.6% | 2,215 |
| CZ → RS | 6.1% | 1,423 |
| HR → CZ | 6.0% | 1,395 |
| HR → RS | 3.3% | 775 |
| SK → RS | 1.3% | 297 |
| HR → SK | 1.2% | 272 |
| BA → SI | 1.1% | 249 |
| AT → RS | 0.9% | 201 |
| SI → AT | 0.8% | 189 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 16,391 | 8 | BA (83%) *(first hop)* | -- |
| HR | 11,558 | 4 | BA (81%) *(first hop)* | -- |
| ME | 8,978 | 2 | HR (100%) **gated** | -- |
| CZ | 1,423 | 2 | HR (98%) **gated** | -- |
| AT | 334 | 5 | SI (57%) | -- |
| SK | 297 | 2 | HR (92%) **gated** | -- |
| SI | 249 | 1 | BA (100%) *(first hop)* | -- |
| DE | 106 | 3 | AT (98%) **gated** | -- |
| NL | 72 | 3 | DE (89%) **gated** | AT, HR |
| HU | 42 | 2 | HR (98%) **gated** | -- |
| SE | 13 | 2 | DE (54%) | HR |

Gated relationships found: **ME** behind **HR** (100%), **CZ** behind **HR** (98%), **SK** behind **HR** (92%), **DE** behind **AT** (98%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

24,865 of 24,865 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 49.9% | 12,410 |
| `BA -> HR -> AL -> ME` | 25.5% | 6,349 |
| `BA -> HR -> ME` | 9.3% | 2,314 |
| `BA -> HR -> CZ -> RS` | 3.8% | 937 |
| `BA -> RS -> HR -> ME` | 2.8% | 702 |
| `BA -> HR -> SK -> RS` | 2.8% | 690 |
| `BA -> HR -> RS` | 2.1% | 531 |
| `BA -> HR -> AT -> RS` | 1.2% | 289 |
| `BA -> RS -> HR -> AL -> ME` | 0.8% | 195 |
| `BA -> SI -> AT -> RS` | 0.5% | 116 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 53.5% | 13,308 |
| BA → HR | 45.4% | 11,280 |
| HR → AL | 26.4% | 6,561 |
| AL → ME | 26.4% | 6,561 |
| HR → ME | 12.2% | 3,036 |
| CZ → RS | 3.8% | 953 |
| HR → CZ | 3.8% | 937 |
| RS → HR | 3.6% | 897 |
| SK → RS | 3.1% | 763 |
| HR → SK | 2.8% | 690 |
| HR → RS | 2.1% | 531 |
| AT → RS | 1.6% | 406 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 16,155 | 9 | BA (82%) *(first hop)* | -- |
| HR | 12,214 | 6 | BA (92%) *(first hop)* | -- |
| ME | 9,597 | 2 | AL (68%) | HR |
| AL | 6,561 | 1 | HR (100%) **gated** | HR |
| CZ | 953 | 2 | HR (98%) **gated** | HR |
| SK | 763 | 2 | HR (90%) **gated** | -- |
| AT | 577 | 5 | HR (58%) | -- |
| SI | 190 | 2 | BA (99%) *(first hop)* | -- |
| DE | 167 | 4 | AT (91%) **gated** | -- |
| HU | 117 | 2 | HR (97%) **gated** | -- |
| NL | 60 | 3 | DE (80%) **gated** | AT, HR |
| SE | 22 | 3 | HR (50%) | HR |

Gated relationships found: **AL** behind **HR** (100%), **CZ** behind **HR** (98%), **SK** behind **HR** (90%), **DE** behind **AT** (91%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

17,780 of 17,780 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 52.8% | 9,396 |
| `BA -> HR -> ME` | 22.3% | 3,964 |
| `BA -> RS -> HR -> ME` | 7.2% | 1,287 |
| `BA -> HR -> AL -> ME` | 6.3% | 1,122 |
| `BA -> HR -> AT -> RS` | 5.6% | 1,003 |
| `BA -> HR -> SK -> RS` | 3.0% | 528 |
| `BA -> HR -> HU -> AT -> DE -> RS` | 0.9% | 158 |
| `BA -> SK -> RS` | 0.6% | 109 |
| `BA -> SI -> RS` | 0.3% | 53 |
| `BA -> RS -> HR -> AL -> ME` | 0.2% | 44 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 60.3% | 10,727 |
| BA → HR | 38.4% | 6,830 |
| HR → ME | 29.6% | 5,258 |
| RS → HR | 7.5% | 1,331 |
| HR → AL | 6.7% | 1,191 |
| AL → ME | 6.7% | 1,191 |
| AT → RS | 5.8% | 1,028 |
| HR → AT | 5.8% | 1,025 |
| SK → RS | 3.6% | 648 |
| HR → SK | 3.0% | 528 |
| AT → DE | 1.0% | 180 |
| DE → RS | 1.0% | 180 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 12,662 | 7 | BA (85%) *(first hop)* | -- |
| HR | 8,193 | 3 | BA (83%) *(first hop)* | -- |
| ME | 6,449 | 2 | HR (82%) **gated** | HR |
| AT | 1,208 | 3 | HR (85%) **gated** | -- |
| AL | 1,191 | 1 | HR (100%) **gated** | HR |
| SK | 648 | 3 | HR (81%) **gated** | -- |
| DE | 180 | 1 | AT (100%) **gated** | AT, HR |
| HU | 158 | 1 | HR (100%) **gated** | HR |
| SI | 121 | 2 | BA (91%) *(first hop)* | -- |
| NL | 4 | 1 | BA (100%) *(first hop)* | -- |

Gated relationships found: **ME** behind **HR** (82%), **AT** behind **HR** (85%), **AL** behind **HR** (100%), **SK** behind **HR** (81%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

25,511 of 25,511 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 53.3% | 13,596 |
| `BA -> HR -> ME` | 27.8% | 7,103 |
| `BA -> RS -> HR -> ME` | 9.0% | 2,296 |
| `BA -> HR -> AT -> RS` | 5.3% | 1,346 |
| `BA -> HR -> SK -> RS` | 2.9% | 736 |
| `BA -> HR -> HU -> AT -> DE -> RS` | 0.8% | 193 |
| `BA -> SI -> AT -> RS` | 0.5% | 117 |
| `BA -> SI -> RS` | 0.1% | 37 |
| `BA -> HR -> AT -> DE -> RS` | 0.1% | 31 |
| `BA -> SK -> RS` | 0.1% | 30 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 62.3% | 15,892 |
| BA → HR | 36.9% | 9,418 |
| HR → ME | 36.9% | 9,416 |
| RS → HR | 9.0% | 2,296 |
| AT → RS | 5.7% | 1,463 |
| HR → AT | 5.4% | 1,377 |
| SK → RS | 3.0% | 766 |
| HR → SK | 2.9% | 736 |
| AT → DE | 0.9% | 225 |
| DE → RS | 0.9% | 224 |
| HR → HU | 0.8% | 194 |
| HU → AT | 0.8% | 194 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 18,391 | 7 | BA (86%) *(first hop)* | -- |
| HR | 11,731 | 3 | BA (80%) *(first hop)* | -- |
| ME | 9,416 | 1 | HR (100%) **gated** | HR |
| AT | 1,688 | 3 | HR (82%) **gated** | -- |
| SK | 766 | 2 | HR (96%) **gated** | -- |
| DE | 225 | 1 | AT (100%) **gated** | AT, HR |
| HU | 194 | 1 | HR (100%) **gated** | HR |
| SI | 171 | 1 | BA (100%) *(first hop)* | -- |
| FR | 1 | 1 | DE (100%) **gated** | AT, DE, HR, HU |
| GB | 1 | 1 | FR (100%) **gated** | AT, DE, FR, HR, HU |

Gated relationships found: **ME** behind **HR** (100%), **AT** behind **HR** (82%), **SK** behind **HR** (96%), **DE** behind **AT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

24,852 of 24,852 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 56.2% | 13,975 |
| `BA -> HR -> ME` | 27.5% | 6,842 |
| `BA -> RS -> HR -> ME` | 7.7% | 1,910 |
| `BA -> HR -> AT -> RS` | 4.7% | 1,161 |
| `BA -> HR -> SK -> RS` | 2.4% | 587 |
| `BA -> HR -> IT -> BG -> RS` | 0.4% | 102 |
| `BA -> SI -> AT -> RS` | 0.4% | 99 |
| `BA -> HR -> HU -> AT -> DE -> RS` | 0.3% | 64 |
| `BA -> SI -> HR -> ME` | 0.3% | 63 |
| `BA -> SI -> RS` | 0.1% | 16 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 63.9% | 15,885 |
| HR → ME | 35.5% | 8,815 |
| BA → HR | 35.3% | 8,783 |
| RS → HR | 7.7% | 1,910 |
| AT → RS | 5.1% | 1,261 |
| HR → AT | 4.7% | 1,169 |
| SK → RS | 2.4% | 591 |
| HR → SK | 2.4% | 587 |
| BA → SI | 0.7% | 178 |
| HR → IT | 0.4% | 104 |
| IT → BG | 0.4% | 103 |
| BG → RS | 0.4% | 102 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 17,947 | 8 | BA (89%) *(first hop)* | -- |
| HR | 10,756 | 3 | BA (82%) *(first hop)* | -- |
| ME | 8,815 | 1 | HR (100%) **gated** | HR |
| AT | 1,338 | 3 | HR (87%) **gated** | -- |
| SK | 591 | 4 | HR (99%) **gated** | -- |
| SI | 178 | 1 | BA (100%) *(first hop)* | -- |
| IT | 104 | 1 | HR (100%) **gated** | HR |
| BG | 103 | 1 | IT (100%) **gated** | HR, IT |
| DE | 77 | 1 | AT (100%) **gated** | AT |
| HU | 70 | 2 | HR (94%) **gated** | -- |
| SE | 2 | 1 | DE (100%) **gated** | AT, DE, HR, HU |

Gated relationships found: **ME** behind **HR** (100%), **AT** behind **HR** (87%), **SK** behind **HR** (99%), **IT** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

21,265 of 21,265 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 51.3% | 10,905 |
| `BA -> HR -> ME` | 29.1% | 6,182 |
| `BA -> RS -> HR -> ME` | 8.3% | 1,765 |
| `BA -> HR -> AT -> RS` | 4.6% | 982 |
| `BA -> HR -> SK -> RS` | 2.3% | 494 |
| `BA -> SK -> RS` | 1.6% | 342 |
| `BA -> HR -> IT -> BG -> RS` | 1.4% | 294 |
| `BA -> SI -> AT -> RS` | 0.3% | 67 |
| `BA -> SI -> HR -> ME` | 0.3% | 56 |
| `BA -> HR -> HU -> AT -> DE -> RS` | 0.2% | 50 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 59.6% | 12,670 |
| BA → HR | 37.8% | 8,045 |
| HR → ME | 37.6% | 8,006 |
| RS → HR | 8.3% | 1,765 |
| AT → RS | 5.1% | 1,080 |
| HR → AT | 4.7% | 991 |
| SK → RS | 4.0% | 852 |
| HR → SK | 2.3% | 494 |
| BA → SK | 1.6% | 342 |
| HR → IT | 1.4% | 295 |
| IT → BG | 1.4% | 294 |
| BG → RS | 1.4% | 294 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 14,974 | 7 | BA (85%) *(first hop)* | -- |
| HR | 9,869 | 4 | BA (82%) *(first hop)* | -- |
| ME | 8,006 | 1 | HR (100%) **gated** | HR |
| AT | 1,153 | 5 | HR (86%) **gated** | -- |
| SK | 852 | 7 | HR (58%) | -- |
| IT | 295 | 1 | HR (100%) **gated** | HR |
| BG | 294 | 1 | IT (100%) **gated** | HR, IT |
| SI | 139 | 1 | BA (100%) *(first hop)* | -- |
| DE | 123 | 4 | AT (59%) | -- |
| HU | 66 | 2 | HR (76%) | -- |
| RO | 50 | 1 | BA (100%) *(first hop)* | -- |
| GB | 30 | 1 | HR (100%) **gated** | HR |

Gated relationships found: **ME** behind **HR** (100%), **AT** behind **HR** (86%), **IT** behind **HR** (100%), **BG** behind **IT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

21,592 of 21,592 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 43.4% | 9,370 |
| `BA -> HR -> ME` | 21.5% | 4,635 |
| `BA -> HR -> AT -> RS` | 9.8% | 2,118 |
| `BA -> RS -> HR -> ME` | 7.8% | 1,681 |
| `BA -> HR -> HU -> AT -> DE -> IT -> ME` | 4.6% | 1,000 |
| `BA -> HR -> AT -> DE -> IT -> ME` | 2.3% | 493 |
| `BA -> HR -> SK -> RS` | 1.5% | 331 |
| `BA -> HR -> HU -> AT -> BG -> AL -> ME` | 1.1% | 237 |
| `BA -> HU -> SK -> RS` | 1.0% | 225 |
| `BA -> HU -> AT -> DE -> RS` | 1.0% | 217 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 51.2% | 11,051 |
| BA → HR | 43.4% | 9,363 |
| HR → ME | 29.6% | 6,383 |
| HR → AT | 12.6% | 2,720 |
| AT → RS | 10.9% | 2,344 |
| AT → DE | 9.2% | 1,990 |
| RS → HR | 7.8% | 1,681 |
| HU → AT | 7.5% | 1,624 |
| IT → ME | 7.3% | 1,566 |
| DE → IT | 7.1% | 1,526 |
| HR → HU | 6.3% | 1,355 |
| SK → RS | 3.5% | 746 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 14,739 | 8 | BA (75%) *(first hop)* | -- |
| HR | 11,111 | 3 | BA (84%) *(first hop)* | -- |
| ME | 8,283 | 4 | HR (77%) | -- |
| AT | 4,668 | 6 | HR (58%) | -- |
| DE | 2,352 | 8 | AT (85%) **gated** | -- |
| HU | 1,937 | 2 | HR (70%) | -- |
| IT | 1,759 | 4 | DE (87%) **gated** | -- |
| SK | 746 | 6 | HR (44%) | -- |
| BG | 527 | 4 | AT (62%) | -- |
| AL | 333 | 1 | BG (100%) **gated** | BG |
| SE | 201 | 1 | BA (100%) *(first hop)* | -- |
| SI | 178 | 1 | BA (100%) *(first hop)* | -- |

Gated relationships found: **DE** behind **AT** (85%), **IT** behind **DE** (87%), **AL** behind **BG** (100%), **UA** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

17,602 of 17,602 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 40.7% | 7,165 |
| `BA -> HR -> ME` | 15.8% | 2,774 |
| `BA -> HR -> HU -> AT -> DE -> IT -> ME` | 8.6% | 1,506 |
| `BA -> RS -> HR -> ME` | 8.1% | 1,417 |
| `BA -> AT -> RS` | 7.6% | 1,335 |
| `BA -> HR -> AT -> DE -> IT -> ME` | 4.8% | 846 |
| `BA -> HR -> AT -> RS` | 4.6% | 805 |
| `BA -> HR -> SK -> RS` | 3.3% | 575 |
| `BA -> HR -> IT -> BG -> RS` | 1.1% | 194 |
| `BA -> US -> HU -> BG -> RS` | 1.0% | 182 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 48.8% | 8,582 |
| BA → HR | 40.3% | 7,102 |
| HR → ME | 23.8% | 4,194 |
| AT → DE | 14.7% | 2,584 |
| IT → ME | 14.3% | 2,511 |
| DE → IT | 13.8% | 2,427 |
| AT → RS | 12.4% | 2,187 |
| HU → AT | 10.7% | 1,885 |
| HR → HU | 10.1% | 1,784 |
| HR → AT | 9.8% | 1,718 |
| RS → HR | 8.1% | 1,417 |
| BA → AT | 7.6% | 1,335 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 12,096 | 7 | BA (71%) *(first hop)* | -- |
| HR | 8,613 | 4 | BA (82%) *(first hop)* | -- |
| ME | 6,928 | 5 | HR (61%) | -- |
| AT | 5,002 | 7 | HU (38%) | -- |
| IT | 2,709 | 6 | DE (90%) **gated** | -- |
| DE | 2,705 | 5 | AT (96%) **gated** | -- |
| HU | 2,240 | 5 | HR (80%) | -- |
| SK | 692 | 3 | HR (83%) **gated** | -- |
| BG | 606 | 4 | AT (36%) | -- |
| AL | 217 | 1 | BG (100%) **gated** | BG |
| US | 182 | 1 | BA (100%) *(first hop)* | -- |
| SE | 143 | 2 | BA (64%) *(first hop)* | -- |

Gated relationships found: **IT** behind **DE** (90%), **DE** behind **AT** (96%), **SK** behind **HR** (83%), **AL** behind **BG** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

9,682 of 9,682 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 43.0% | 4,167 |
| `BA -> HR -> ME` | 14.8% | 1,433 |
| `BA -> AT -> RS` | 12.2% | 1,185 |
| `BA -> RS -> HR -> ME` | 5.9% | 573 |
| `BA -> HR -> SK -> RS` | 4.9% | 477 |
| `BA -> HR -> HU -> AT -> DE -> IT -> ME` | 4.8% | 468 |
| `BA -> HR -> AT -> RS` | 3.4% | 330 |
| `BA -> HR -> AT -> DE -> IT -> ME` | 1.9% | 181 |
| `BA -> HR -> IT -> BG -> RS` | 1.7% | 167 |
| `BA -> HU -> BG -> RS` | 1.6% | 151 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 49.0% | 4,740 |
| BA → HR | 34.2% | 3,308 |
| HR → ME | 20.9% | 2,028 |
| AT → RS | 15.8% | 1,526 |
| BA → AT | 12.2% | 1,185 |
| IT → ME | 9.8% | 950 |
| AT → DE | 7.2% | 700 |
| DE → IT | 7.1% | 688 |
| HR → AT | 6.3% | 612 |
| HR → HU | 6.1% | 591 |
| HU → AT | 6.1% | 588 |
| RS → HR | 5.9% | 573 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 7,252 | 8 | BA (65%) *(first hop)* | -- |
| HR | 3,930 | 4 | BA (84%) *(first hop)* | -- |
| ME | 2,989 | 3 | HR (68%) | -- |
| AT | 2,400 | 6 | BA (49%) *(first hop)* | -- |
| IT | 1,136 | 6 | DE (61%) | -- |
| HU | 973 | 5 | HR (61%) | -- |
| DE | 726 | 3 | AT (96%) **gated** | -- |
| SK | 480 | 3 | HR (99%) **gated** | -- |
| BG | 413 | 3 | HU (57%) | -- |
| US | 106 | 2 | BA (77%) *(first hop)* | -- |
| SI | 47 | 1 | BA (100%) *(first hop)* | -- |
| SE | 35 | 2 | BA (77%) *(first hop)* | -- |

Gated relationships found: **DE** behind **AT** (96%), **SK** behind **HR** (99%), **AL** behind **BG** (100%), **SG** behind **HR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

12,353 of 12,353 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 31.4% | 3,881 |
| `BA -> AT -> RS` | 23.1% | 2,849 |
| `BA -> HR -> ME` | 19.3% | 2,381 |
| `BA -> RS -> HR -> ME` | 4.7% | 583 |
| `BA -> HR -> AT -> RS` | 3.9% | 479 |
| `BA -> HR -> HU -> AT -> DE -> IT -> ME` | 2.6% | 322 |
| `BA -> HR -> AT -> SK -> RS` | 2.6% | 322 |
| `BA -> HR -> SK -> RS` | 2.3% | 289 |
| `BA -> HU -> IT -> ME` | 1.7% | 213 |
| `BA -> HU -> AT -> IT -> ME` | 1.6% | 198 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 36.2% | 4,467 |
| BA → HR | 34.9% | 4,306 |
| AT → RS | 27.1% | 3,346 |
| HR → ME | 24.2% | 2,988 |
| BA → AT | 23.1% | 2,849 |
| IT → ME | 9.0% | 1,112 |
| HR → AT | 7.8% | 967 |
| HU → AT | 6.1% | 755 |
| AT → DE | 5.7% | 709 |
| DE → IT | 5.4% | 672 |
| BA → HU | 5.2% | 639 |
| SK → RS | 5.0% | 618 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 8,785 | 8 | BA (51%) *(first hop)* | -- |
| HR | 4,927 | 5 | BA (87%) *(first hop)* | -- |
| AT | 4,589 | 5 | BA (62%) *(first hop)* | -- |
| ME | 4,101 | 3 | HR (73%) | -- |
| IT | 1,342 | 5 | DE (50%) | -- |
| HU | 1,047 | 4 | BA (61%) *(first hop)* | -- |
| DE | 735 | 3 | AT (96%) **gated** | -- |
| SK | 618 | 4 | AT (52%) | -- |
| BG | 177 | 2 | IT (90%) **gated** | -- |
| SI | 72 | 1 | BA (100%) *(first hop)* | -- |
| SE | 52 | 2 | HR (73%) | -- |

Gated relationships found: **DE** behind **AT** (96%), **BG** behind **IT** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

21,661 of 21,661 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 33.6% | 7,285 |
| `BA -> HR -> ME` | 20.6% | 4,467 |
| `BA -> AT -> RS` | 13.9% | 3,018 |
| `BA -> HR -> AT -> RS` | 5.2% | 1,129 |
| `BA -> HU -> AT -> IT -> ME` | 4.4% | 950 |
| `BA -> HU -> AT -> DE -> IT -> ME` | 4.4% | 944 |
| `BA -> HR -> AT -> SK -> RS` | 3.5% | 765 |
| `BA -> RS -> HR -> ME` | 3.4% | 738 |
| `BA -> HR -> SK -> RS` | 2.2% | 481 |
| `BA -> HU -> IT -> ME` | 2.1% | 460 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 37.0% | 8,023 |
| BA → HR | 36.3% | 7,869 |
| HR → ME | 24.8% | 5,374 |
| AT → RS | 19.4% | 4,202 |
| IT → ME | 14.0% | 3,035 |
| BA → AT | 13.9% | 3,018 |
| BA → HU | 11.6% | 2,512 |
| HU → AT | 10.5% | 2,284 |
| HR → AT | 9.4% | 2,044 |
| DE → IT | 7.1% | 1,542 |
| AT → DE | 6.5% | 1,410 |
| SK → RS | 5.8% | 1,266 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 13,727 | 7 | BA (58%) *(first hop)* | -- |
| HR | 8,784 | 6 | BA (90%) *(first hop)* | -- |
| ME | 8,536 | 5 | HR (63%) | -- |
| AT | 7,403 | 5 | BA (41%) *(first hop)* | -- |
| IT | 3,227 | 7 | DE (48%) | -- |
| HU | 3,131 | 2 | BA (80%) *(first hop)* | -- |
| DE | 1,644 | 3 | AT (86%) **gated** | -- |
| SK | 1,266 | 3 | AT (61%) | -- |
| BG | 201 | 7 | HU (30%) | -- |
| SE | 129 | 2 | BA (74%) *(first hop)* | -- |
| SI | 125 | 1 | BA (100%) *(first hop)* | -- |
| AL | 123 | 1 | BG (100%) **gated** | BG |

Gated relationships found: **DE** behind **AT** (86%), **AL** behind **BG** (100%), **TR** behind **HU** (100%), **GB** behind **AT** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

22,115 of 22,115 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 49.8% | 11,014 |
| `BA -> HR -> ME` | 19.7% | 4,347 |
| `BA -> HR -> HU -> DE -> IT -> ME` | 5.6% | 1,234 |
| `BA -> HR -> AT -> RS` | 4.7% | 1,041 |
| `BA -> HR -> SK -> RS` | 4.5% | 1,003 |
| `BA -> HR -> HU -> AT -> DE -> IT -> ME` | 3.6% | 803 |
| `BA -> RS -> HR -> ME` | 3.4% | 743 |
| `BA -> HR -> AT -> DE -> IT -> ME` | 3.3% | 719 |
| `BA -> HR -> IT` | 0.6% | 127 |
| `BA -> HR -> RS` | 0.5% | 119 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 53.2% | 11,760 |
| BA → HR | 44.5% | 9,844 |
| HR → ME | 23.2% | 5,128 |
| IT → ME | 14.3% | 3,171 |
| DE → IT | 13.3% | 2,949 |
| HR → HU | 10.8% | 2,386 |
| HR → AT | 8.4% | 1,850 |
| AT → DE | 7.4% | 1,642 |
| HU → DE | 5.8% | 1,287 |
| AT → RS | 5.1% | 1,133 |
| SK → RS | 4.6% | 1,017 |
| HR → SK | 4.5% | 1,003 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 14,326 | 7 | BA (82%) *(first hop)* | -- |
| HR | 10,697 | 6 | BA (92%) *(first hop)* | -- |
| ME | 8,474 | 9 | HR (61%) | -- |
| IT | 3,312 | 7 | DE (89%) **gated** | -- |
| DE | 3,040 | 4 | AT (54%) | -- |
| AT | 2,940 | 4 | HR (63%) | -- |
| HU | 2,714 | 4 | HR (88%) **gated** | -- |
| SK | 1,017 | 3 | HR (99%) **gated** | -- |
| BG | 357 | 7 | FR (50%) | -- |
| FR | 288 | 4 | GB (56%) | -- |
| GB | 167 | 6 | AT (94%) **gated** | -- |
| AL | 164 | 1 | BG (100%) **gated** | BG |

Gated relationships found: **IT** behind **DE** (89%), **HU** behind **HR** (88%), **SK** behind **HR** (99%), **GB** behind **AT** (94%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

21,158 of 21,159 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BA -> RS` | 50.4% | 10,673 |
| `BA -> HR -> ME` | 19.2% | 4,063 |
| `BA -> HR -> AT -> RS` | 5.6% | 1,190 |
| `BA -> HR -> HU -> RS -> DE -> IT -> ME` | 4.8% | 1,007 |
| `BA -> HR -> HU -> AT -> DE -> IT -> ME` | 4.2% | 898 |
| `BA -> HR -> SK -> RS` | 3.8% | 812 |
| `BA -> RS -> HR -> ME` | 3.8% | 797 |
| `BA -> HR -> AT -> DE -> IT -> ME` | 2.4% | 508 |
| `BA -> BG -> IT -> ME` | 1.3% | 271 |
| `BA -> SI -> AT -> RS` | 0.5% | 99 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BA → RS | 54.2% | 11,472 |
| BA → HR | 42.5% | 8,998 |
| HR → ME | 23.1% | 4,877 |
| IT → ME | 13.5% | 2,850 |
| DE → IT | 11.8% | 2,493 |
| HR → HU | 10.5% | 2,212 |
| HR → AT | 8.3% | 1,758 |
| AT → DE | 7.2% | 1,524 |
| AT → RS | 6.1% | 1,289 |
| HU → RS | 4.9% | 1,036 |
| RS → DE | 4.9% | 1,035 |
| HU → AT | 4.7% | 987 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RS | 14,957 | 9 | BA (77%) *(first hop)* | -- |
| HR | 9,898 | 8 | BA (91%) *(first hop)* | -- |
| ME | 7,915 | 6 | HR (62%) | -- |
| IT | 2,963 | 8 | DE (84%) **gated** | -- |
| AT | 2,875 | 5 | HR (61%) | -- |
| DE | 2,695 | 6 | AT (57%) | -- |
| HU | 2,383 | 5 | HR (93%) **gated** | -- |
| SK | 868 | 4 | HR (94%) **gated** | -- |
| BG | 668 | 5 | BA (42%) *(first hop)* | -- |
| FR | 222 | 4 | DE (86%) **gated** | -- |
| SE | 217 | 3 | HU (41%) | -- |
| AL | 185 | 2 | BG (97%) **gated** | BG |

Gated relationships found: **IT** behind **DE** (84%), **HU** behind **HR** (93%), **SK** behind **HR** (94%), **FR** behind **DE** (86%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **43.4%** of international tests traverse the single most-used transit AS (AS8400), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.348$, top operator AS8400 carries 48.7% of tests (2,177 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.354$, top operator AS8400 carries 49.1% of tests (2,325 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.354$, top operator AS8400 carries 49.1% of tests (2,325 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 8,681 | 43.4% |
| 2 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 7,084 | 35.4% |
| 3 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 2,206 | 11.0% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,204 | 6.0% |
| 5 | [AS25248](https://asrank.caida.org/asns/25248) | Radiokomunikace | CZ | 944 | 4.7% |
| 6 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 728 | 3.6% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 723 | 3.6% |
| 8 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 720 | 3.6% |
| 9 | [AS34779](https://asrank.caida.org/asns/34779) | T-2 d.o.o. | SI | 404 | 2.0% |
| 10 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 212 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 5,637 | 0.51 | [AS5391](https://asrank.caida.org/asns/5391) (43%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 68 | 0.92 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 871 | 0.48 | [AS5391](https://asrank.caida.org/asns/5391) (63%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 138 | 0.96 | [AS8400](https://asrank.caida.org/asns/8400) (98%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 10,425 | 0.65 | [AS8400](https://asrank.caida.org/asns/8400) (79%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 150 | 0.92 | [AS9146](https://asrank.caida.org/asns/9146) (96%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,010 | 0.53 | [AS5391](https://asrank.caida.org/asns/5391) (64%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 242 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 56 | 0.53 | [AS25248](https://asrank.caida.org/asns/25248) (62%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 185 | 0.45 | [AS31042](https://asrank.caida.org/asns/31042) (61%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 10 | 1.00 | [AS25248](https://asrank.caida.org/asns/25248) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 34 | 0.68 | [AS9146](https://asrank.caida.org/asns/9146) (12%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 69 | 0.62 | [AS25248](https://asrank.caida.org/asns/25248) (77%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 97 | 1.00 | [AS31042](https://asrank.caida.org/asns/31042) (100%) |


### February 2025

Chokepoint coverage: **39.7%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.350$, top operator AS8400 carries 44.6% of tests (12,029 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.356$, top operator AS8400 carries 45.0% of tests (12,701 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.356$, top operator AS8400 carries 45.0% of tests (12,701 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 35,438 | 39.7% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 34,498 | 38.6% |
| 3 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 11,439 | 12.8% |
| 4 | [AS25248](https://asrank.caida.org/asns/25248) | Radiokomunikace | CZ | 6,577 | 7.4% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 6,574 | 7.4% |
| 6 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 1,816 | 2.0% |
| 7 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 898 | 1.0% |
| 8 | [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | BA | 833 | 0.9% |
| 9 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 800 | 0.9% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 797 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 28,656 | 0.60 | [AS5391](https://asrank.caida.org/asns/5391) (43%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 493 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 5,610 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (67%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 860 | 0.87 | [AS8400](https://asrank.caida.org/asns/8400) (93%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 38,384 | 0.71 | [AS8400](https://asrank.caida.org/asns/8400) (83%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 760 | 0.61 | [AS9146](https://asrank.caida.org/asns/9146) (76%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 267 | 0.97 | [AS8400](https://asrank.caida.org/asns/8400) (99%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 10,258 | 0.53 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 1,252 | 0.91 | [AS8400](https://asrank.caida.org/asns/8400) (95%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 435 | 0.68 | [AS25248](https://asrank.caida.org/asns/25248) (80%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 938 | 0.49 | [AS31042](https://asrank.caida.org/asns/31042) (65%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 155 | 0.46 | [AS9146](https://asrank.caida.org/asns/9146) (52%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 112 | 1.00 | [AS25248](https://asrank.caida.org/asns/25248) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 79 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (14%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 488 | 0.55 | [AS25248](https://asrank.caida.org/asns/25248) (70%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 575 | 0.88 | [AS31042](https://asrank.caida.org/asns/31042) (93%) |


### March 2025

Chokepoint coverage: **41.3%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.357$, top operator AS8400 carries 44.8% of tests (20,133 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.364$, top operator AS8400 carries 45.2% of tests (21,295 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.364$, top operator AS8400 carries 45.2% of tests (21,295 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 59,515 | 41.3% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 55,544 | 38.5% |
| 3 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 15,917 | 11.0% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 12,224 | 8.5% |
| 5 | [AS42656](https://asrank.caida.org/asns/42656) | Allegro.pl | PL | 10,511 | 7.3% |
| 6 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 2,803 | 1.9% |
| 7 | [AS25248](https://asrank.caida.org/asns/25248) | Radiokomunikace | CZ | 1,713 | 1.2% |
| 8 | [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | BA | 1,204 | 0.8% |
| 9 | [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | BA | 794 | 0.6% |
| 10 | [AS9119](https://asrank.caida.org/asns/9119) | Softnet Europe | SI | 582 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 44,223 | 0.59 | [AS5391](https://asrank.caida.org/asns/5391) (40%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 870 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 14,796 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (65%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 1,634 | 0.79 | [AS8400](https://asrank.caida.org/asns/8400) (88%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 62,176 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 129 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 871 | 0.94 | [AS9146](https://asrank.caida.org/asns/9146) (97%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 233 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 13,744 | 0.54 | [AS5391](https://asrank.caida.org/asns/5391) (64%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 1,249 | 0.95 | [AS8400](https://asrank.caida.org/asns/8400) (97%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 657 | 0.68 | [AS42656](https://asrank.caida.org/asns/42656) (80%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 1,751 | 0.70 | [AS31042](https://asrank.caida.org/asns/31042) (83%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 274 | 0.48 | [AS8400](https://asrank.caida.org/asns/8400) (44%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 10 | 0.68 | [AS25248](https://asrank.caida.org/asns/25248) (80%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 132 | 0.98 | [AS9146](https://asrank.caida.org/asns/9146) (75%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 593 | 0.93 | [AS9119](https://asrank.caida.org/asns/9119) (96%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 743 | 0.97 | [AS31042](https://asrank.caida.org/asns/31042) (99%) |


### April 2025

Chokepoint coverage: **43.8%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.352$, top operator AS5391 carries 42.8% of tests (13,768 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.358$, top operator AS5391 carries 43.2% of tests (14,431 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.358$, top operator AS5391 carries 43.2% of tests (14,468 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 37,239 | 43.8% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 28,533 | 33.6% |
| 3 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 9,325 | 11.0% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 7,259 | 8.5% |
| 5 | [AS42656](https://asrank.caida.org/asns/42656) | Allegro.pl | PL | 3,847 | 4.5% |
| 6 | [AS35328](https://asrank.caida.org/asns/35328) | DSI DATA | SK | 3,461 | 4.1% |
| 7 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 1,457 | 1.7% |
| 8 | [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | BA | 721 | 0.8% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 571 | 0.7% |
| 10 | [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | BA | 460 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 31,381 | 0.61 | [AS5391](https://asrank.caida.org/asns/5391) (43%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 412 | 0.99 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 7,795 | 0.47 | [AS5391](https://asrank.caida.org/asns/5391) (63%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 799 | 0.90 | [AS8400](https://asrank.caida.org/asns/8400) (95%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 33,068 | 0.71 | [AS8400](https://asrank.caida.org/asns/8400) (82%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 179 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 484 | 0.89 | [AS9146](https://asrank.caida.org/asns/9146) (94%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 141 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 8,111 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (68%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 399 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 265 | 0.50 | [AS35328](https://asrank.caida.org/asns/35328) (54%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 860 | 0.62 | [AS31042](https://asrank.caida.org/asns/31042) (77%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 26 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 90 | 0.97 | [AS9146](https://asrank.caida.org/asns/9146) (71%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 424 | 0.98 | [AS9119](https://asrank.caida.org/asns/9119) (99%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 557 | 0.96 | [AS31042](https://asrank.caida.org/asns/31042) (98%) |


### May 2025

Chokepoint coverage: **43.1%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.340$, top operator AS5391 carries 41.2% of tests (13,180 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.346$, top operator AS5391 carries 41.6% of tests (13,855 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.347$, top operator AS5391 carries 41.6% of tests (13,984 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 37,285 | 43.1% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 29,761 | 34.4% |
| 3 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 7,632 | 8.8% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 5,627 | 6.5% |
| 5 | [AS31042](https://asrank.caida.org/asns/31042) | Serbia BroadBand | RS | 4,398 | 5.1% |
| 6 | [AS29278](https://asrank.caida.org/asns/29278) | Rackhost | HU | 2,877 | 3.3% |
| 7 | [AS61955](https://asrank.caida.org/asns/61955) | ColocationIX | DE | 2,603 | 3.0% |
| 8 | [AS35328](https://asrank.caida.org/asns/35328) | DSI DATA | SK | 2,272 | 2.6% |
| 9 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 1,751 | 2.0% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 886 | 1.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 29,386 | 0.63 | [AS5391](https://asrank.caida.org/asns/5391) (44%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 62 | 0.50 | [AS2914](https://asrank.caida.org/asns/2914) (48%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 396 | 0.96 | [AS5391](https://asrank.caida.org/asns/5391) (98%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 9,828 | 0.43 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 1,013 | 0.72 | [AS8400](https://asrank.caida.org/asns/8400) (85%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 33,421 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 204 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 539 | 0.98 | [AS9146](https://asrank.caida.org/asns/9146) (99%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 198 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 8,618 | 0.47 | [AS5391](https://asrank.caida.org/asns/5391) (63%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 344 | 0.94 | [AS8400](https://asrank.caida.org/asns/8400) (97%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 291 | 0.34 | [AS35328](https://asrank.caida.org/asns/35328) (42%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 834 | 0.28 | [AS31042](https://asrank.caida.org/asns/31042) (39%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 27 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 8 | 0.53 | [AS61955](https://asrank.caida.org/asns/61955) (62%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 118 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (56%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 322 | 0.77 | [AS1299](https://asrank.caida.org/asns/1299) (45%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 528 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 373 | 0.48 | [AS21215](https://asrank.caida.org/asns/21215) (51%) |


### June 2025

Chokepoint coverage: **42.4%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.355$, top operator AS8400 carries 41.8% of tests (13,115 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.358$, top operator AS8400 carries 42.0% of tests (13,469 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.359$, top operator AS8400 carries 42.1% of tests (13,518 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 35,366 | 42.4% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 29,400 | 35.3% |
| 3 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 8,654 | 10.4% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 6,596 | 7.9% |
| 5 | [AS29278](https://asrank.caida.org/asns/29278) | Rackhost | HU | 3,512 | 4.2% |
| 6 | [AS60064](https://asrank.caida.org/asns/60064) | HOSTPALACE | GB | 3,234 | 3.9% |
| 7 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 1,388 | 1.7% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 988 | 1.2% |
| 9 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 581 | 0.7% |
| 10 | [AS14693](https://asrank.caida.org/asns/14693) | Baptist Health | US | 448 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8400](https://asrank.caida.org/asns/8400) (TSSRB - Telekom Srbija) | 34 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (6%) |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 28,590 | 0.65 | [AS5391](https://asrank.caida.org/asns/5391) (45%) |
| [AS14061](https://asrank.caida.org/asns/14061) (DigitalOcean, LLC) | 18 | 0.00 | direct |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 352 | 0.97 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 7,868 | 0.45 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 1,065 | 0.48 | [AS8400](https://asrank.caida.org/asns/8400) (66%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 33,837 | 0.72 | [AS8400](https://asrank.caida.org/asns/8400) (83%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 52 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 345 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 71 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 8,104 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (70%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 317 | 0.89 | [AS8400](https://asrank.caida.org/asns/8400) (94%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 558 | 0.50 | [AS15830](https://asrank.caida.org/asns/15830) (44%) |
| [AS43940](https://asrank.caida.org/asns/43940) (Drustvo za telekomunikac.) | 12 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 219 | 0.53 | [AS29278](https://asrank.caida.org/asns/29278) (63%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 501 | 0.40 | [AS21215](https://asrank.caida.org/asns/21215) (45%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 10 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (60%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 809 | 0.77 | [AS15830](https://asrank.caida.org/asns/15830) (41%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 290 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 339 | 0.80 | [AS21215](https://asrank.caida.org/asns/21215) (88%) |


### July 2025

Chokepoint coverage: **44.3%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.345$, top operator AS5391 carries 42.5% of tests (5,696 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.346$, top operator AS5391 carries 42.5% of tests (5,725 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.346$, top operator AS5391 carries 42.5% of tests (5,725 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 14,615 | 44.3% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 10,362 | 31.4% |
| 3 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 4,241 | 12.9% |
| 4 | [AS60064](https://asrank.caida.org/asns/60064) | HOSTPALACE | GB | 3,614 | 11.0% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 3,397 | 10.3% |
| 6 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 620 | 1.9% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 445 | 1.3% |
| 8 | [AS42560](https://asrank.caida.org/asns/42560) | Telemach d.o.o. Sarajevo | BA | 168 | 0.5% |
| 9 | [AS5405](https://asrank.caida.org/asns/5405) | Inter.link | DE | 149 | 0.5% |
| 10 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 107 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS5391](https://asrank.caida.org/asns/5391) (Croatian Telecom) | 55 | 0.00 | direct |
| [AS8400](https://asrank.caida.org/asns/8400) (TSSRB - Telekom Srbija) | 37 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (24%) |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 12,494 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (38%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 118 | 0.98 | [AS5391](https://asrank.caida.org/asns/5391) (99%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,883 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (60%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 622 | 0.53 | [AS8400](https://asrank.caida.org/asns/8400) (68%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 12,245 | 0.68 | [AS8400](https://asrank.caida.org/asns/8400) (80%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 68 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (43%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 3,884 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (67%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 21 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 106 | 0.98 | [AS60064](https://asrank.caida.org/asns/60064) (99%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 244 | 0.56 | [AS21215](https://asrank.caida.org/asns/21215) (69%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 22 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 189 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### August 2025

Chokepoint coverage: **45.2%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.325$, top operator AS5391 carries 42.2% of tests (2,738 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.326$, top operator AS5391 carries 42.2% of tests (2,761 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.326$, top operator AS5391 carries 42.2% of tests (2,761 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 7,339 | 45.2% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 4,896 | 30.2% |
| 3 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,324 | 14.3% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,649 | 10.2% |
| 5 | [AS8447](https://asrank.caida.org/asns/8447) | A1 Telekom Austria AG | AT | 1,380 | 8.5% |
| 6 | [AS60064](https://asrank.caida.org/asns/60064) | HOSTPALACE | GB | 319 | 2.0% |
| 7 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 308 | 1.9% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 107 | 0.7% |
| 9 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 78 | 0.5% |
| 10 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 71 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 6,058 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (37%) |
| [AS12810](https://asrank.caida.org/asns/12810) (VIPnet d.o.o.) | 31 | 0.73 | [AS8447](https://asrank.caida.org/asns/8447) (84%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 56 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 1,371 | 0.53 | [AS5391](https://asrank.caida.org/asns/5391) (65%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 294 | 0.59 | [AS8400](https://asrank.caida.org/asns/8400) (73%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 5,701 | 0.69 | [AS8400](https://asrank.caida.org/asns/8400) (80%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 6 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 19 | 0.81 | [AS9146](https://asrank.caida.org/asns/9146) (89%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 6 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,225 | 0.51 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 25 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 84 | 0.51 | [AS8447](https://asrank.caida.org/asns/8447) (64%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 124 | 0.43 | [AS9002](https://asrank.caida.org/asns/9002) (62%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 47 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 10 | 0.00 | direct |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 68 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 102 | 0.91 | [AS21215](https://asrank.caida.org/asns/21215) (95%) |


### September 2025

Chokepoint coverage: **47.9%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.359$, top operator AS5391 carries 45.4% of tests (4,012 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.361$, top operator AS5391 carries 45.5% of tests (4,067 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.361$, top operator AS5391 carries 45.5% of tests (4,067 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 13,078 | 47.9% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 8,671 | 31.7% |
| 3 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 3,818 | 14.0% |
| 4 | [AS8447](https://asrank.caida.org/asns/8447) | A1 Telekom Austria AG | AT | 2,552 | 9.3% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,487 | 9.1% |
| 6 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 328 | 1.2% |
| 7 | [AS9119](https://asrank.caida.org/asns/9119) | Softnet Europe | SI | 130 | 0.5% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 113 | 0.4% |
| 9 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 98 | 0.4% |
| 10 | [AS24785](https://asrank.caida.org/asns/24785) | Joint Transit | NL | 68 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8400](https://asrank.caida.org/asns/8400) (TSSRB - Telekom Srbija) | 22 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (5%) |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 9,550 | 0.64 | [AS5391](https://asrank.caida.org/asns/5391) (45%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 80 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,819 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (60%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 371 | 0.55 | [AS8400](https://asrank.caida.org/asns/8400) (70%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 10,127 | 0.70 | [AS8400](https://asrank.caida.org/asns/8400) (82%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 31 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 24 | 1.00 | [AS9146](https://asrank.caida.org/asns/9146) (100%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 39 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 3,694 | 0.59 | [AS5391](https://asrank.caida.org/asns/5391) (71%) |
| [AS42571](https://asrank.caida.org/asns/42571) (Telrad doo) | 20 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 95 | 0.96 | [AS8447](https://asrank.caida.org/asns/8447) (98%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 113 | 0.48 | [AS8447](https://asrank.caida.org/asns/8447) (60%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 86 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 7 | 0.00 | direct |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 130 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 120 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### October 2025

Chokepoint coverage: **49.0%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.331$, top operator AS5391 carries 43.5% of tests (2,512 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.331$, top operator AS5391 carries 43.5% of tests (2,538 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.331$, top operator AS5391 carries 43.5% of tests (2,538 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 14,179 | 49.0% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 8,981 | 31.1% |
| 3 | [AS8447](https://asrank.caida.org/asns/8447) | A1 Telekom Austria AG | AT | 4,059 | 14.0% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 4,038 | 14.0% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,754 | 9.5% |
| 6 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 491 | 1.7% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 317 | 1.1% |
| 8 | [AS31229](https://asrank.caida.org/asns/31229) | Beyond.pl | PL | 294 | 1.0% |
| 9 | [AS26548](https://asrank.caida.org/asns/26548) | Purevoltage Hosting | US | 132 | 0.5% |
| 10 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 116 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 10,078 | 0.51 | [AS5391](https://asrank.caida.org/asns/5391) (47%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 90 | 0.88 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 3,272 | 0.51 | [AS5391](https://asrank.caida.org/asns/5391) (60%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 613 | 0.63 | [AS8400](https://asrank.caida.org/asns/8400) (78%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 10,099 | 0.71 | [AS8400](https://asrank.caida.org/asns/8400) (83%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 38 | 0.46 | [AS8447](https://asrank.caida.org/asns/8447) (58%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 47 | 0.49 | [AS8447](https://asrank.caida.org/asns/8447) (64%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 34 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 3,886 | 0.61 | [AS5391](https://asrank.caida.org/asns/5391) (74%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 93 | 0.92 | [AS8447](https://asrank.caida.org/asns/8447) (96%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 165 | 0.39 | [AS9002](https://asrank.caida.org/asns/9002) (50%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 125 | 0.92 | [AS8400](https://asrank.caida.org/asns/8400) (96%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 10 | 0.00 | direct |
| [AS204957](https://asrank.caida.org/asns/204957) (ITL-Bulgaria Ltd.) | 132 | 0.30 | [AS6079](https://asrank.caida.org/asns/6079) (41%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 83 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 148 | 0.99 | [AS21215](https://asrank.caida.org/asns/21215) (99%) |


### November 2025

Chokepoint coverage: **49.5%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.304$, top operator AS5391 carries 38.8% of tests (9 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.304$, top operator AS5391 carries 38.8% of tests (16 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.304$, top operator AS5391 carries 38.8% of tests (9 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 11,457 | 49.5% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 6,974 | 30.1% |
| 3 | [AS31229](https://asrank.caida.org/asns/31229) | Beyond.pl | PL | 5,717 | 24.7% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 3,349 | 14.5% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,521 | 10.9% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 245 | 1.1% |
| 7 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 230 | 1.0% |
| 8 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 194 | 0.8% |
| 9 | [AS9119](https://asrank.caida.org/asns/9119) | Softnet Europe | SI | 105 | 0.5% |
| 10 | [AS9146](https://asrank.caida.org/asns/9146) | BH Telecom d.d. Sarajevo | BA | 94 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 8,249 | 0.46 | [AS31229](https://asrank.caida.org/asns/31229) (52%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 52 | 0.93 | [AS5391](https://asrank.caida.org/asns/5391) (96%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,590 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (60%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 442 | 0.46 | [AS8400](https://asrank.caida.org/asns/8400) (52%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 7,985 | 0.72 | [AS8400](https://asrank.caida.org/asns/8400) (83%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 32 | 1.00 | [AS31229](https://asrank.caida.org/asns/31229) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 47 | 1.00 | [AS31229](https://asrank.caida.org/asns/31229) (100%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 32 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 3,232 | 0.60 | [AS5391](https://asrank.caida.org/asns/5391) (72%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 61 | 1.00 | [AS31229](https://asrank.caida.org/asns/31229) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 121 | 0.43 | [AS31229](https://asrank.caida.org/asns/31229) (60%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 67 | 0.94 | [AS8400](https://asrank.caida.org/asns/8400) (97%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 10 | 1.00 | [AS31229](https://asrank.caida.org/asns/31229) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 21 | 1.00 | [AS31229](https://asrank.caida.org/asns/31229) (100%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 108 | 0.91 | [AS9119](https://asrank.caida.org/asns/9119) (95%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 105 | 0.94 | [AS21215](https://asrank.caida.org/asns/21215) (97%) |


### December 2025

Chokepoint coverage: **48.4%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.269$, top operator AS5391 carries 38.6% of tests (11 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.269$, top operator AS5391 carries 38.6% of tests (11 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.269$, top operator AS5391 carries 38.6% of tests (11 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 12,044 | 48.4% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 7,058 | 28.4% |
| 3 | [AS31229](https://asrank.caida.org/asns/31229) | Beyond.pl | PL | 4,566 | 18.4% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 3,470 | 14.0% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,325 | 9.4% |
| 6 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 1,245 | 5.0% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 404 | 1.6% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 375 | 1.5% |
| 9 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 239 | 1.0% |
| 10 | [AS5603](https://asrank.caida.org/asns/5603) | Telekom Slovenije | SI | 123 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS6805](https://asrank.caida.org/asns/6805) (Telefonica Germany GmbH .) | 8 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (62%) |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 10,314 | 0.34 | [AS5391](https://asrank.caida.org/asns/5391) (44%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 41 | 0.82 | [AS5391](https://asrank.caida.org/asns/5391) (90%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,064 | 0.48 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 357 | 0.50 | [AS8400](https://asrank.caida.org/asns/8400) (64%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 8,092 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 27 | 0.70 | [AS31229](https://asrank.caida.org/asns/31229) (81%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 14 | 0.50 | [AS31229](https://asrank.caida.org/asns/31229) (50%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 31 | 0.94 | [AS8400](https://asrank.caida.org/asns/8400) (97%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 3,453 | 0.58 | [AS5391](https://asrank.caida.org/asns/5391) (70%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 99 | 0.53 | [AS31229](https://asrank.caida.org/asns/31229) (63%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 155 | 0.52 | [AS9002](https://asrank.caida.org/asns/9002) (61%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 20 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 10 | 0.82 | [AS31229](https://asrank.caida.org/asns/31229) (90%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 50 | 0.53 | [AS31229](https://asrank.caida.org/asns/31229) (62%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 110 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 17 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### January 2026

Chokepoint coverage: **44.9%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.223$, top operator AS5391 carries 36.3% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.223$, top operator AS5391 carries 36.3% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.223$, top operator AS5391 carries 36.3% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 7,978 | 44.9% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 4,547 | 25.6% |
| 3 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,392 | 13.5% |
| 4 | [AS20804](https://asrank.caida.org/asns/20804) | EXATEL SA | PL | 1,627 | 9.2% |
| 5 | [AS51265](https://asrank.caida.org/asns/51265) | Mass Response / spusu | AT | 1,253 | 7.0% |
| 6 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 1,184 | 6.7% |
| 7 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,183 | 6.7% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 742 | 4.2% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 320 | 1.8% |
| 10 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 313 | 1.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 7,426 | 0.23 | [AS5391](https://asrank.caida.org/asns/5391) (36%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 23 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,083 | 0.53 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 331 | 0.81 | [AS8400](https://asrank.caida.org/asns/8400) (90%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 5,005 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 19 | 0.53 | [AS20804](https://asrank.caida.org/asns/20804) (63%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 30 | 0.39 | [AS20804](https://asrank.caida.org/asns/20804) (57%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 10 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,347 | 0.58 | [AS5391](https://asrank.caida.org/asns/5391) (71%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 65 | 0.94 | [AS9002](https://asrank.caida.org/asns/9002) (97%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 189 | 0.91 | [AS9002](https://asrank.caida.org/asns/9002) (95%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 53 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 96 | 0.38 | [AS2614](https://asrank.caida.org/asns/2614) (45%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 58 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 45 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### February 2026

Chokepoint coverage: **45.0%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.237$, top operator AS5391 carries 36.9% of tests (22 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.237$, top operator AS5391 carries 36.9% of tests (22 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.237$, top operator AS5391 carries 36.9% of tests (22 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 11,471 | 45.0% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 7,204 | 28.2% |
| 3 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 3,411 | 13.4% |
| 4 | [AS31543](https://asrank.caida.org/asns/31543) | myNET | AT | 2,325 | 9.1% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,573 | 6.2% |
| 6 | [AS1853](https://asrank.caida.org/asns/1853) | ACOnet | AT | 1,498 | 5.9% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,039 | 4.1% |
| 8 | [AS20804](https://asrank.caida.org/asns/20804) | EXATEL SA | PL | 976 | 3.8% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 509 | 2.0% |
| 10 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 411 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8400](https://asrank.caida.org/asns/8400) (TSSRB - Telekom Srbija) | 21 | 0.00 | direct |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 10,190 | 0.25 | [AS5391](https://asrank.caida.org/asns/5391) (41%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 29 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,665 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (59%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 520 | 0.58 | [AS8400](https://asrank.caida.org/asns/8400) (75%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 7,982 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 70 | 0.53 | [AS31543](https://asrank.caida.org/asns/31543) (70%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 32 | 0.35 | [AS31543](https://asrank.caida.org/asns/31543) (44%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 22 | 0.70 | [AS8400](https://asrank.caida.org/asns/8400) (82%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 3,270 | 0.59 | [AS5391](https://asrank.caida.org/asns/5391) (71%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 81 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 242 | 0.87 | [AS9002](https://asrank.caida.org/asns/9002) (93%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 107 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 60 | 0.40 | [AS31543](https://asrank.caida.org/asns/31543) (53%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 91 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 129 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### March 2026

Chokepoint coverage: **43.0%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.270$, top operator AS5391 carries 35.5% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.270$, top operator AS5391 carries 35.5% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.270$, top operator AS5391 carries 35.5% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 10,679 | 43.0% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 8,378 | 33.7% |
| 3 | [AS47927](https://asrank.caida.org/asns/47927) | Wifiweb srl | IT | 3,905 | 15.7% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,573 | 10.4% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,246 | 5.0% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,000 | 4.0% |
| 7 | [AS12401](https://asrank.caida.org/asns/12401) | internic Datenkommunikations | AT | 895 | 3.6% |
| 8 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 362 | 1.5% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 326 | 1.3% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 104 | 0.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 9,617 | 0.33 | [AS5391](https://asrank.caida.org/asns/5391) (40%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,550 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 514 | 0.67 | [AS8400](https://asrank.caida.org/asns/8400) (80%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 9,227 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 27 | 1.00 | [AS47927](https://asrank.caida.org/asns/47927) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,530 | 0.66 | [AS5391](https://asrank.caida.org/asns/5391) (78%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 8 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 79 | 0.88 | [AS9002](https://asrank.caida.org/asns/9002) (94%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 190 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 51 | 0.60 | [AS47927](https://asrank.caida.org/asns/47927) (73%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 12 | 0.85 | [AS9119](https://asrank.caida.org/asns/9119) (92%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 43 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### April 2026

Chokepoint coverage: **46.0%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.267$, top operator AS5391 carries 37.8% of tests (68 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.267$, top operator AS5391 carries 37.8% of tests (68 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.267$, top operator AS5391 carries 37.8% of tests (68 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 9,785 | 46.0% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 5,495 | 25.8% |
| 3 | [AS12401](https://asrank.caida.org/asns/12401) | internic Datenkommunikations | AT | 4,772 | 22.4% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,504 | 11.8% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,148 | 5.4% |
| 6 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,071 | 5.0% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 464 | 2.2% |
| 8 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 295 | 1.4% |
| 9 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 87 | 0.4% |
| 10 | [AS3212](https://asrank.caida.org/asns/3212) | Telemach Slovenia | SI | 70 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 50 | 0.00 | direct |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 10,217 | 0.39 | [AS12401](https://asrank.caida.org/asns/12401) (46%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 7 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 1,695 | 0.51 | [AS5391](https://asrank.caida.org/asns/5391) (57%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 159 | 0.51 | [AS8400](https://asrank.caida.org/asns/8400) (57%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 6,475 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (83%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 24 | 1.00 | [AS12401](https://asrank.caida.org/asns/12401) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 8 | 1.00 | [AS12401](https://asrank.caida.org/asns/12401) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,495 | 0.61 | [AS5391](https://asrank.caida.org/asns/5391) (73%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 19 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 56 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 5 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 21 | 1.00 | [AS12401](https://asrank.caida.org/asns/12401) (100%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 21 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 10 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### May 2026

Chokepoint coverage: **41.9%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.196$, top operator AS5391 carries 29.6% of tests (59 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.196$, top operator AS5391 carries 29.6% of tests (59 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.196$, top operator AS5391 carries 29.6% of tests (59 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 9,055 | 41.9% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 5,876 | 27.2% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 2,837 | 13.1% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 2,636 | 12.2% |
| 5 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,511 | 11.6% |
| 6 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 2,301 | 10.7% |
| 7 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 1,899 | 8.8% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 940 | 4.4% |
| 9 | [AS12401](https://asrank.caida.org/asns/12401) | internic Datenkommunikations | AT | 462 | 2.1% |
| 10 | [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania | AL | 333 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 50 | 0.00 | direct |
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 8,767 | 0.17 | [AS2614](https://asrank.caida.org/asns/2614) (25%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 29 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,416 | 0.53 | [AS5391](https://asrank.caida.org/asns/5391) (62%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 191 | 0.40 | [AS8400](https://asrank.caida.org/asns/8400) (58%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 7,026 | 0.70 | [AS8400](https://asrank.caida.org/asns/8400) (82%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 68 | 0.33 | [AS2614](https://asrank.caida.org/asns/2614) (44%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 18 | 0.44 | [AS2614](https://asrank.caida.org/asns/2614) (61%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 12 | 0.56 | [AS8400](https://asrank.caida.org/asns/8400) (67%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,427 | 0.60 | [AS5391](https://asrank.caida.org/asns/5391) (72%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 67 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 103 | 0.96 | [AS9002](https://asrank.caida.org/asns/9002) (98%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 20 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 39 | 0.56 | [AS2614](https://asrank.caida.org/asns/2614) (67%) |
| [AS209854](https://asrank.caida.org/asns/209854) (Cyberzonehub) | 201 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (96%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 74 | 1.00 | [AS9119](https://asrank.caida.org/asns/9119) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 84 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### June 2026

Chokepoint coverage: **33.0%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.191$, top operator AS8400 carries 25.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.191$, top operator AS8400 carries 25.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.191$, top operator AS8400 carries 25.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 5,805 | 33.0% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 4,560 | 25.9% |
| 3 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 3,426 | 19.5% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3,170 | 18.0% |
| 5 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 2,728 | 15.5% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 1,935 | 11.0% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,143 | 6.5% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 971 | 5.5% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 266 | 1.5% |
| 10 | [AS50973](https://asrank.caida.org/asns/50973) | Vodafone Albania | AL | 217 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 7,971 | 0.31 | [AS2614](https://asrank.caida.org/asns/2614) (42%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 1,655 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (59%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 110 | 0.45 | [AS8400](https://asrank.caida.org/asns/8400) (55%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 5,609 | 0.67 | [AS8400](https://asrank.caida.org/asns/8400) (79%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 6 | 0.56 | [AS8400](https://asrank.caida.org/asns/8400) (67%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 1,888 | 0.63 | [AS5391](https://asrank.caida.org/asns/5391) (75%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 43 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 171 | 0.95 | [AS9002](https://asrank.caida.org/asns/9002) (98%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 43 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 57 | 0.90 | [AS9119](https://asrank.caida.org/asns/9119) (95%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 47 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### July 2026

Chokepoint coverage: **31.2%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.201$, top operator AS8400 carries 26.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.201$, top operator AS8400 carries 26.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.201$, top operator AS8400 carries 26.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 3,025 | 31.2% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 2,602 | 26.9% |
| 3 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 2,431 | 25.1% |
| 4 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 961 | 9.9% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 943 | 9.7% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 937 | 9.7% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 918 | 9.5% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 381 | 3.9% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 365 | 3.8% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 174 | 1.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 4,461 | 0.37 | [AS2614](https://asrank.caida.org/asns/2614) (53%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 7 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 839 | 0.54 | [AS5391](https://asrank.caida.org/asns/5391) (64%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 26 | 0.43 | [AS8400](https://asrank.caida.org/asns/8400) (50%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 3,268 | 0.66 | [AS8400](https://asrank.caida.org/asns/8400) (79%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 52 | 1.00 | [AS2614](https://asrank.caida.org/asns/2614) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 907 | 0.55 | [AS5391](https://asrank.caida.org/asns/5391) (66%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 20 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 35 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 14 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 23 | 1.00 | [AS2614](https://asrank.caida.org/asns/2614) (100%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 30 | 1.00 | [AS21215](https://asrank.caida.org/asns/21215) (100%) |


### August 2026

Chokepoint coverage: **34.8%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.205$, top operator AS8400 carries 26.9% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.205$, top operator AS8400 carries 26.9% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.205$, top operator AS8400 carries 26.9% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 4,301 | 34.8% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 3,317 | 26.9% |
| 3 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 2,994 | 24.2% |
| 4 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 1,206 | 9.8% |
| 5 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,197 | 9.7% |
| 6 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 1,112 | 9.0% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 846 | 6.8% |
| 8 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 546 | 4.4% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 256 | 2.1% |
| 10 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 168 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 5,606 | 0.34 | [AS2614](https://asrank.caida.org/asns/2614) (51%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 14 | 0.87 | [AS5391](https://asrank.caida.org/asns/5391) (93%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 1,125 | 0.55 | [AS5391](https://asrank.caida.org/asns/5391) (66%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 90 | 0.66 | [AS8400](https://asrank.caida.org/asns/8400) (79%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 3,959 | 0.69 | [AS8400](https://asrank.caida.org/asns/8400) (81%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 28 | 0.93 | [AS2614](https://asrank.caida.org/asns/2614) (96%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 47 | 1.00 | [AS2614](https://asrank.caida.org/asns/2614) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 1,128 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (68%) |
| [AS47959](https://asrank.caida.org/asns/47959) (Telinea d.o.o.) | 27 | 0.93 | [AS2614](https://asrank.caida.org/asns/2614) (96%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 85 | 0.93 | [AS9002](https://asrank.caida.org/asns/9002) (96%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 65 | 0.88 | [AS9002](https://asrank.caida.org/asns/9002) (94%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 45 | 0.92 | [AS8400](https://asrank.caida.org/asns/8400) (96%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 8 | 0.78 | [AS2614](https://asrank.caida.org/asns/2614) (88%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 46 | 0.92 | [AS9119](https://asrank.caida.org/asns/9119) (96%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 78 | 0.88 | [AS21215](https://asrank.caida.org/asns/21215) (94%) |


### September 2026

Chokepoint coverage: **36.7%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.158$, top operator AS5391 carries 24.8% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.158$, top operator AS5391 carries 24.8% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.158$, top operator AS5391 carries 24.8% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 7,944 | 36.7% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 4,539 | 21.0% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3,413 | 15.8% |
| 4 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 3,158 | 14.6% |
| 5 | [AS35328](https://asrank.caida.org/asns/35328) | DSI DATA | SK | 2,710 | 12.5% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,555 | 11.8% |
| 7 | [AS2614](https://asrank.caida.org/asns/2614) | RoEduNet | RO | 1,962 | 9.1% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,317 | 6.1% |
| 9 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,238 | 5.7% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 304 | 1.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 10,604 | 0.20 | [AS1273](https://asrank.caida.org/asns/1273) (29%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 19 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,651 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 260 | 0.58 | [AS8400](https://asrank.caida.org/asns/8400) (75%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 5,152 | 0.72 | [AS8400](https://asrank.caida.org/asns/8400) (83%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 42 | 0.43 | [AS35328](https://asrank.caida.org/asns/35328) (55%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 61 | 0.48 | [AS35328](https://asrank.caida.org/asns/35328) (56%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,460 | 0.56 | [AS5391](https://asrank.caida.org/asns/5391) (68%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 76 | 0.83 | [AS9002](https://asrank.caida.org/asns/9002) (91%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 93 | 0.62 | [AS9002](https://asrank.caida.org/asns/9002) (75%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 69 | 0.94 | [AS8400](https://asrank.caida.org/asns/8400) (97%) |
| [AS60588](https://asrank.caida.org/asns/60588) (VOIP TELECOM SAS) | 7 | 1.00 | [AS9002](https://asrank.caida.org/asns/9002) (100%) |
| [AS202632](https://asrank.caida.org/asns/202632) (TXTV d.o.o. Tuzla) | 5 | 0.44 | [AS2614](https://asrank.caida.org/asns/2614) (60%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 64 | 0.94 | [AS9119](https://asrank.caida.org/asns/9119) (97%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 96 | 0.94 | [AS21215](https://asrank.caida.org/asns/21215) (97%) |


### October 2026

Chokepoint coverage: **33.6%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.186$, top operator AS8447 carries 23.3% of tests (8 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.186$, top operator AS8447 carries 23.3% of tests (10 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.186$, top operator AS8447 carries 23.3% of tests (8 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 7,421 | 33.6% |
| 2 | [AS8447](https://asrank.caida.org/asns/8447) | A1 Telekom Austria AG | AT | 5,150 | 23.3% |
| 3 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 4,947 | 22.4% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3,680 | 16.6% |
| 5 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 3,337 | 15.1% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,585 | 11.7% |
| 7 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,160 | 5.2% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,017 | 4.6% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 298 | 1.3% |
| 10 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 210 | 0.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 10,456 | 0.34 | [AS8447](https://asrank.caida.org/asns/8447) (48%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 29 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,738 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (62%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 308 | 0.51 | [AS8400](https://asrank.caida.org/asns/8400) (65%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 5,587 | 0.73 | [AS8400](https://asrank.caida.org/asns/8400) (84%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 38 | 1.00 | [AS8447](https://asrank.caida.org/asns/8447) (100%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 45 | 0.84 | [AS8447](https://asrank.caida.org/asns/8447) (91%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 10 | 1.00 | [AS8400](https://asrank.caida.org/asns/8400) (100%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,435 | 0.54 | [AS5391](https://asrank.caida.org/asns/5391) (65%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 93 | 0.88 | [AS9002](https://asrank.caida.org/asns/9002) (94%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 149 | 0.85 | [AS5511](https://asrank.caida.org/asns/5511) (92%) |
| [AS59847](https://asrank.caida.org/asns/59847) (WIRAC.NET d.o.o.) | 35 | 0.89 | [AS8400](https://asrank.caida.org/asns/8400) (94%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 35 | 0.89 | [AS9119](https://asrank.caida.org/asns/9119) (94%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 150 | 0.95 | [AS21215](https://asrank.caida.org/asns/21215) (97%) |


### November 2026

Chokepoint coverage: **33.3%** of international tests traverse the single most-used transit AS (AS5391), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.185$, top operator AS5391 carries 23.1% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.185$, top operator AS5391 carries 23.1% of tests (4 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.185$, top operator AS5391 carries 23.1% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS5391](https://asrank.caida.org/asns/5391) | Croatian Telecom | HR | 7,053 | 33.3% |
| 2 | [AS8400](https://asrank.caida.org/asns/8400) | TSSRB - Telekom Srbija | RS | 4,862 | 23.0% |
| 3 | [AS8447](https://asrank.caida.org/asns/8447) | A1 Telekom Austria AG | AT | 4,850 | 22.9% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 3,210 | 15.2% |
| 5 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 3,034 | 14.3% |
| 6 | [AS21215](https://asrank.caida.org/asns/21215) | UGNI | RS | 2,580 | 12.2% |
| 7 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,200 | 5.7% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 890 | 4.2% |
| 9 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 471 | 2.2% |
| 10 | [AS25144](https://asrank.caida.org/asns/25144) | "Telekomunikacije Republike S. | BA | 258 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) (BH Telecom d.d. Sarajevo) | 9,682 | 0.34 | [AS8447](https://asrank.caida.org/asns/8447) (48%) |
| [AS16178](https://asrank.caida.org/asns/16178) (Logosoft , information e.) | 22 | 1.00 | [AS5391](https://asrank.caida.org/asns/5391) (100%) |
| [AS20875](https://asrank.caida.org/asns/20875) (HT d.o.o. Mostar) | 2,717 | 0.52 | [AS5391](https://asrank.caida.org/asns/5391) (61%) |
| [AS21107](https://asrank.caida.org/asns/21107) (Blicnet d.o.o.) | 302 | 0.51 | [AS8400](https://asrank.caida.org/asns/8400) (63%) |
| [AS25144](https://asrank.caida.org/asns/25144) ("Telekomunikacije Republ.) | 5,393 | 0.76 | [AS8400](https://asrank.caida.org/asns/8400) (86%) |
| [AS35107](https://asrank.caida.org/asns/35107) (MEDIA SKY d.o.o. za proi.) | 39 | 0.95 | [AS8447](https://asrank.caida.org/asns/8447) (97%) |
| [AS35567](https://asrank.caida.org/asns/35567) (DASTO semtel d.o.o.) | 52 | 0.93 | [AS8447](https://asrank.caida.org/asns/8447) (96%) |
| [AS39826](https://asrank.caida.org/asns/39826) (Terc Trade Company d.o.o.) | 40 | 0.95 | [AS8400](https://asrank.caida.org/asns/8400) (98%) |
| [AS42560](https://asrank.caida.org/asns/42560) (Telemach d.o.o. Sarajevo) | 2,378 | 0.54 | [AS5391](https://asrank.caida.org/asns/5391) (64%) |
| [AS57869](https://asrank.caida.org/asns/57869) (MISS.NET d.o.o.) | 83 | 0.93 | [AS9002](https://asrank.caida.org/asns/9002) (96%) |
| [AS57888](https://asrank.caida.org/asns/57888) (Telesat d.o.o.) | 194 | 0.88 | [AS5511](https://asrank.caida.org/asns/5511) (94%) |
| [AS212572](https://asrank.caida.org/asns/212572) (NEON Solucije d.o.o. Kal.) | 47 | 0.96 | [AS9119](https://asrank.caida.org/asns/9119) (98%) |
| [AS216200](https://asrank.caida.org/asns/216200) (Dinnet d.o.o. Gracanica) | 203 | 0.94 | [AS21215](https://asrank.caida.org/asns/21215) (97%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0636), and lowest for **5 AS hops** (mean loss 0.0280). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,468 | 0.0501 | 0.0636 | [0.0140, 0.1012] |
| 3 | 8,731 | 0.0326 | 0.0489 | [0.0004, 0.0824] |
| 4 | 959 | 0.0464 | 0.0502 | [0.0129, 0.0747] |
| 5 | 500 | 0.0076 | 0.0280 | [0.0000, 0.0438] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0511), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,637 | 160 | 0.0223 | 0.0354 |
| 200–1,000 km | 14,670 | 330 | 0.0378 | 0.0511 |
| 1,000–5,000 km | 3,685 | 1,452 | 0.0331 | 0.0506 |

### February 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0730), and lowest for **6 AS hops** (mean loss 0.0192). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7,557 | 0.0594 | 0.0730 | [0.0168, 0.1104] |
| 3 | 35,954 | 0.0218 | 0.0435 | [0.0000, 0.0751] |
| 4 | 4,807 | 0.0522 | 0.0564 | [0.0188, 0.0806] |
| 5 | 2,794 | 0.0035 | 0.0340 | [0.0000, 0.0452] |
| 6 | 13 | 0.0122 | 0.0192 | [0.0005, 0.0393] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0503), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 6,899 | 159 | 0.0111 | 0.0307 |
| 200–1,000 km | 65,511 | 313 | 0.0336 | 0.0503 |
| 1,000–5,000 km | 16,912 | 1,246 | 0.0298 | 0.0503 |

### March 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0716), and lowest for **5 AS hops** (mean loss 0.0208). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 10,474 | 0.0558 | 0.0716 | [0.0153, 0.1116] |
| 3 | 61,604 | 0.0155 | 0.0411 | [0.0000, 0.0706] |
| 4 | 6,840 | 0.0537 | 0.0569 | [0.0262, 0.0794] |
| 5 | 5,733 | 0.0019 | 0.0208 | [0.0000, 0.0284] |
| 6 | 47 | 0.0494 | 0.0534 | [0.0477, 0.0604] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0476), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 11,430 | 161 | 0.0148 | 0.0331 |
| 200–1,000 km | 110,748 | 323 | 0.0296 | 0.0476 |
| 1,000–5,000 km | 21,907 | 1,395 | 0.0144 | 0.0434 |

### April 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0629), and lowest for **5 AS hops** (mean loss 0.0196). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7,244 | 0.0388 | 0.0629 | [0.0112, 0.0971] |
| 3 | 34,172 | 0.0158 | 0.0404 | [0.0000, 0.0712] |
| 4 | 4,102 | 0.0522 | 0.0568 | [0.0258, 0.0789] |
| 5 | 3,122 | 0.0020 | 0.0196 | [0.0000, 0.0195] |
| 6 | 20 | 0.0503 | 0.0433 | [0.0248, 0.0549] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0463), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 6,865 | 160 | 0.0178 | 0.0339 |
| 200–1,000 km | 62,016 | 317 | 0.0270 | 0.0463 |
| 1,000–5,000 km | 16,110 | 1,449 | 0.0293 | 0.0437 |

### May 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1068), and lowest for **5 AS hops** (mean loss 0.0300). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 6,986 | 0.0460 | 0.0715 | [0.0124, 0.1130] |
| 3 | 36,472 | 0.0153 | 0.0404 | [0.0000, 0.0726] |
| 4 | 4,116 | 0.0480 | 0.0534 | [0.0139, 0.0791] |
| 5 | 4,529 | 0.0055 | 0.0300 | [0.0000, 0.0365] |
| 6 | 29 | 0.0862 | 0.1068 | [0.0748, 0.1310] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1046), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 86 | 23 | 0.0030 | 0.0521 |
| 50–200 km | 6,611 | 163 | 0.0125 | 0.0353 |
| 200–1,000 km | 60,514 | 320 | 0.0271 | 0.0475 |
| 1,000–5,000 km | 19,180 | 1,463 | 0.0259 | 0.0448 |
| $>5{,}000$ km | 93 | 19,226 | 0.0902 | 0.1046 |

### June 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0711), and lowest for **5 AS hops** (mean loss 0.0281). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7,398 | 0.0456 | 0.0711 | [0.0134, 0.1097] |
| 3 | 35,072 | 0.0143 | 0.0376 | [0.0000, 0.0690] |
| 4 | 4,522 | 0.0476 | 0.0499 | [0.0197, 0.0663] |
| 5 | 3,405 | 0.0034 | 0.0281 | [0.0000, 0.0367] |
| 6 | 22 | 0.0542 | 0.0554 | [0.0456, 0.0621] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1032), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 436 | 34 | 0.0215 | 0.0780 |
| 50–200 km | 6,749 | 195 | 0.0152 | 0.0337 |
| 200–1,000 km | 65,201 | 385 | 0.0253 | 0.0442 |
| 1,000–5,000 km | 10,557 | 1,593 | 0.0343 | 0.0462 |
| $>5{,}000$ km | 337 | 16,559 | 0.0662 | 0.1032 |

### July 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0778), and lowest for **6 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,675 | 0.0714 | 0.0778 | [0.0144, 0.1361] |
| 3 | 13,675 | 0.0134 | 0.0347 | [0.0000, 0.0671] |
| 4 | 1,961 | 0.0401 | 0.0433 | [0.0051, 0.0659] |
| 5 | 1,299 | 0.0084 | 0.0374 | [0.0000, 0.0391] |
| 6 | 4 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0451), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,782 | 190 | 0.0216 | 0.0368 |
| 200–1,000 km | 24,202 | 342 | 0.0232 | 0.0428 |
| 1,000–5,000 km | 7,012 | 1,350 | 0.0320 | 0.0451 |

### August 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1395), and lowest for **3 AS hops** (mean loss 0.0366). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,542 | 0.0461 | 0.0707 | [0.0160, 0.1200] |
| 3 | 6,477 | 0.0143 | 0.0366 | [0.0000, 0.0663] |
| 4 | 1,072 | 0.0525 | 0.0509 | [0.0054, 0.0740] |
| 5 | 577 | 0.0050 | 0.0385 | [0.0000, 0.0383] |
| 6 | 26 | 0.1398 | 0.1395 | [0.1224, 0.1597] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0536), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 600 | 142 | 0.0386 | 0.0418 |
| 200–1,000 km | 13,540 | 388 | 0.0257 | 0.0430 |
| 1,000–5,000 km | 2,092 | 1,561 | 0.0357 | 0.0536 |

### September 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1426), and lowest for **5 AS hops** (mean loss 0.0234). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,209 | 0.0535 | 0.0769 | [0.0193, 0.1265] |
| 3 | 10,786 | 0.0166 | 0.0405 | [0.0000, 0.0735] |
| 4 | 1,708 | 0.0517 | 0.0531 | [0.0323, 0.0693] |
| 5 | 1,221 | 0.0042 | 0.0234 | [0.0000, 0.0297] |
| 6 | 71 | 0.1378 | 0.1426 | [0.1059, 0.1751] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0539), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,285 | 149 | 0.0234 | 0.0383 |
| 200–1,000 km | 19,365 | 362 | 0.0249 | 0.0441 |
| 1,000–5,000 km | 6,681 | 1,190 | 0.0452 | 0.0539 |

### October 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0810), and lowest for **5 AS hops** (mean loss 0.0242). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,214 | 0.0603 | 0.0810 | [0.0239, 0.1304] |
| 3 | 12,262 | 0.0182 | 0.0420 | [0.0000, 0.0738] |
| 4 | 2,168 | 0.0479 | 0.0504 | [0.0152, 0.0704] |
| 5 | 1,390 | 0.0033 | 0.0242 | [0.0000, 0.0314] |
| 6 | 71 | 0.0434 | 0.0496 | [0.0333, 0.0571] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0528), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,470 | 142 | 0.0166 | 0.0362 |
| 200–1,000 km | 21,331 | 395 | 0.0275 | 0.0455 |
| 1,000–5,000 km | 6,112 | 1,212 | 0.0392 | 0.0528 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1507), and lowest for **5 AS hops** (mean loss 0.0286). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.1507 | 0.1507 | [0.1507, 0.1507] |
| 3 | 10,505 | 0.0247 | 0.0480 | [0.0000, 0.0821] |
| 4 | 2,042 | 0.0516 | 0.0554 | [0.0270, 0.0746] |
| 5 | 1,093 | 0.0052 | 0.0286 | [0.0000, 0.0358] |
| 6 | 83 | 0.0547 | 0.0659 | [0.0332, 0.0836] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0810), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 718 | 143 | 0.0064 | 0.0325 |
| 200–1,000 km | 16,300 | 374 | 0.0295 | 0.0474 |
| 1,000–5,000 km | 6,128 | 1,225 | 0.0432 | 0.0535 |
| $>5{,}000$ km | 8 | 5,218 | 0.0699 | 0.0810 |

### December 2025

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0923), and lowest for **2 AS hops** (mean loss 0.0007). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 5 | 0.0000 | 0.0007 | [0.0000, 0.0000] |
| 3 | 11,009 | 0.0287 | 0.0511 | [0.0002, 0.0863] |
| 4 | 2,765 | 0.0509 | 0.0549 | [0.0245, 0.0741] |
| 5 | 711 | 0.0036 | 0.0236 | [0.0000, 0.0318] |
| 6 | 69 | 0.0841 | 0.0923 | [0.0539, 0.1145] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0694), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 4 | 26 | 0.0000 | 0.0023 |
| 50–200 km | 875 | 144 | 0.0139 | 0.0381 |
| 200–1,000 km | 14,439 | 337 | 0.0320 | 0.0499 |
| 1,000–5,000 km | 9,528 | 1,043 | 0.0457 | 0.0552 |
| $>5{,}000$ km | 19 | 5,218 | 0.0608 | 0.0694 |

### January 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0551), and lowest for **4 AS hops** (mean loss 0.0416). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 8,386 | 0.0268 | 0.0494 | [0.0001, 0.0871] |
| 4 | 2,659 | 0.0304 | 0.0416 | [0.0036, 0.0646] |
| 5 | 33 | 0.0520 | 0.0551 | [0.0000, 0.0943] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0486), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 628 | 144 | 0.0157 | 0.0394 |
| 200–1,000 km | 12,760 | 356 | 0.0305 | 0.0486 |
| 1,000–5,000 km | 4,392 | 1,181 | 0.0303 | 0.0456 |

### February 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0744), and lowest for **2 AS hops** (mean loss 0.0038). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 21 | 0.0000 | 0.0038 | [0.0000, 0.0001] |
| 3 | 11,793 | 0.0325 | 0.0534 | [0.0005, 0.0928] |
| 4 | 3,883 | 0.0379 | 0.0443 | [0.0046, 0.0662] |
| 5 | 21 | 0.0657 | 0.0744 | [0.0516, 0.1079] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0523), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 21 | 44 | 0.0000 | 0.0038 |
| 50–200 km | 1,047 | 144 | 0.0233 | 0.0431 |
| 200–1,000 km | 20,156 | 381 | 0.0367 | 0.0523 |
| 1,000–5,000 km | 4,287 | 1,177 | 0.0375 | 0.0475 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0549), and lowest for **4 AS hops** (mean loss 0.0417). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 12,214 | 0.0341 | 0.0549 | [0.0004, 0.0945] |
| 4 | 3,264 | 0.0346 | 0.0417 | [0.0035, 0.0616] |
| 5 | 142 | 0.0491 | 0.0503 | [0.0309, 0.0686] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0520), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,046 | 144 | 0.0222 | 0.0438 |
| 200–1,000 km | 20,368 | 381 | 0.0347 | 0.0520 |
| 1,000–5,000 km | 3,438 | 1,103 | 0.0390 | 0.0483 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0597), and lowest for **2 AS hops** (mean loss 0.0003). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 50 | 0.0001 | 0.0003 | [0.0000, 0.0004] |
| 3 | 9,586 | 0.0390 | 0.0597 | [0.0012, 0.1004] |
| 4 | 2,834 | 0.0393 | 0.0448 | [0.0076, 0.0647] |
| 5 | 368 | 0.0476 | 0.0521 | [0.0196, 0.0756] |
| 6 | 1 | 0.0254 | 0.0254 | [0.0254, 0.0254] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0564), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 617 | 144 | 0.0075 | 0.0368 |
| 200–1,000 km | 16,597 | 391 | 0.0382 | 0.0564 |
| 1,000–5,000 km | 4,011 | 1,201 | 0.0431 | 0.0501 |
| $>5{,}000$ km | 40 | 5,542 | 0.0001 | 0.0015 |

### May 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0573), and lowest for **2 AS hops** (mean loss 0.0002). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 58 | 0.0000 | 0.0002 | [0.0000, 0.0001] |
| 3 | 9,223 | 0.0278 | 0.0512 | [0.0000, 0.0889] |
| 4 | 3,322 | 0.0404 | 0.0522 | [0.0068, 0.0773] |
| 5 | 533 | 0.0443 | 0.0573 | [0.0176, 0.0884] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0695), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 653 | 144 | 0.0216 | 0.0419 |
| 200–1,000 km | 13,666 | 381 | 0.0330 | 0.0503 |
| 1,000–5,000 km | 7,150 | 1,261 | 0.0465 | 0.0612 |
| $>5{,}000$ km | 123 | 20,469 | 0.0459 | 0.0695 |

### June 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0697), and lowest for **3 AS hops** (mean loss 0.0494). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 7,248 | 0.0293 | 0.0494 | [0.0002, 0.0859] |
| 4 | 3,426 | 0.0405 | 0.0535 | [0.0128, 0.0778] |
| 5 | 265 | 0.0696 | 0.0697 | [0.0343, 0.1020] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0669), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 427 | 144 | 0.0156 | 0.0386 |
| 200–1,000 km | 11,021 | 381 | 0.0300 | 0.0469 |
| 1,000–5,000 km | 5,833 | 2,089 | 0.0541 | 0.0669 |
| $>5{,}000$ km | 321 | 18,995 | 0.0304 | 0.0533 |

### July 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0535), and lowest for **3 AS hops** (mean loss 0.0471). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 4,441 | 0.0258 | 0.0471 | [0.0000, 0.0796] |
| 4 | 1,766 | 0.0352 | 0.0512 | [0.0093, 0.0787] |
| 5 | 180 | 0.0463 | 0.0535 | [0.0265, 0.0768] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0588), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 117 | 144 | 0.0610 | 0.0491 |
| 200–1,000 km | 6,666 | 400 | 0.0249 | 0.0419 |
| 1,000–5,000 km | 2,755 | 1,366 | 0.0419 | 0.0570 |
| $>5{,}000$ km | 144 | 18,995 | 0.0380 | 0.0588 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0637), and lowest for **3 AS hops** (mean loss 0.0443). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 8,050 | 0.0248 | 0.0443 | [0.0005, 0.0714] |
| 4 | 3,161 | 0.0359 | 0.0530 | [0.0095, 0.0819] |
| 5 | 189 | 0.0595 | 0.0637 | [0.0306, 0.0891] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0553), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 242 | 189 | 0.0043 | 0.0335 |
| 200–1,000 km | 6,946 | 455 | 0.0233 | 0.0420 |
| 1,000–5,000 km | 5,115 | 1,125 | 0.0359 | 0.0553 |
| $>5{,}000$ km | 50 | 5,512 | 0.0469 | 0.0549 |

### September 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1490), and lowest for **3 AS hops** (mean loss 0.0534). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 10,181 | 0.0337 | 0.0534 | [0.0013, 0.0866] |
| 4 | 6,141 | 0.0426 | 0.0564 | [0.0109, 0.0841] |
| 5 | 183 | 0.0550 | 0.0633 | [0.0301, 0.0875] |
| 6 | 8 | 0.1024 | 0.1490 | [0.0967, 0.1876] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0992), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 696 | 179 | 0.0021 | 0.0298 |
| 200–1,000 km | 12,781 | 454 | 0.0307 | 0.0484 |
| 1,000–5,000 km | 8,179 | 1,248 | 0.0497 | 0.0644 |
| $>5{,}000$ km | 5 | 5,005 | 0.0438 | 0.0992 |

### October 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0902), and lowest for **3 AS hops** (mean loss 0.0541). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 3 | 8,390 | 0.0356 | 0.0541 | [0.0016, 0.0898] |
| 4 | 4,966 | 0.0464 | 0.0593 | [0.0126, 0.0951] |
| 5 | 106 | 0.0866 | 0.0877 | [0.0412, 0.1331] |
| 6 | 3 | 0.1325 | 0.0902 | [0.0663, 0.1353] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0645), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1,160 | 153 | 0.0028 | 0.0301 |
| 200–1,000 km | 14,381 | 312 | 0.0350 | 0.0508 |
| 1,000–5,000 km | 6,486 | 2,517 | 0.0522 | 0.0645 |
| $>5{,}000$ km | 86 | 6,824 | 0.0495 | 0.0601 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0697), and lowest for **2 AS hops** (mean loss 0.0083). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1 | 0.0083 | 0.0083 | [0.0083, 0.0083] |
| 3 | 12,278 | 0.0308 | 0.0493 | [0.0011, 0.0783] |
| 4 | 6,804 | 0.0478 | 0.0594 | [0.0150, 0.0926] |
| 5 | 178 | 0.0680 | 0.0697 | [0.0306, 0.1003] |
| 6 | 2 | 0.0633 | 0.0633 | [0.0564, 0.0702] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0638), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 693 | 177 | 0.0057 | 0.0368 |
| 200–1,000 km | 14,181 | 365 | 0.0319 | 0.0492 |
| 1,000–5,000 km | 6,138 | 1,738 | 0.0512 | 0.0638 |
| $>5{,}000$ km | 146 | 7,399 | 0.0408 | 0.0461 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 5.8% of schools (77 of 1,339) are underserved (RTT $\geq 27.7$ ms and loss $\geq 0.0721$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,339**
- Underserved (top quartile RTT + loss): **77** (5.8%)
- Thresholds: RTT $\geq 27.7$ ms, loss $\geq 0.0721$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 822 | 12.3 | 47.4 | 0.0262 | 8 |
| [AS9146](https://asrank.caida.org/asns/9146) | 386 | 28.9 | 38.9 | 0.0371 | 57 |
| [AS20875](https://asrank.caida.org/asns/20875) | 50 | 28.7 | 24.2 | 0.0000 | 1 |
| [AS42560](https://asrank.caida.org/asns/42560) | 41 | 25.5 | 92.5 | 0.0479 | 1 |
| [AS57888](https://asrank.caida.org/asns/57888) | 10 | 25.2 | 17.6 | 0.0454 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 7 | 11.5 | 32.4 | 0.0213 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 6 | 28.7 | 11.3 | 0.0910 | 4 |
| [AS42571](https://asrank.caida.org/asns/42571) | 5 | 4.2 | 54.0 | 0.0096 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 4 | 35.8 | 6.4 | 0.0191 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 3 | 28.7 | 42.8 | 0.0974 | 3 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 38.2 | 39.8 | 0.0554 | 1 |
| [AS57869](https://asrank.caida.org/asns/57869) | 1 | 19.1 | 118.9 | 0.1106 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.3 | 54.1 | 0.0853 | 0 |
| [AS60588](https://asrank.caida.org/asns/60588) | 1 | 56.4 | 6.7 | 0.0855 | 1 |

### February 2025

Only 5.4% of schools (298 of 5,476) are underserved (RTT $\geq 28.8$ ms and loss $\geq 0.0718$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5,476**
- Underserved (top quartile RTT + loss): **298** (5.4%)
- Thresholds: RTT $\geq 28.8$ ms, loss $\geq 0.0718$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 3,037 | 11.6 | 45.8 | 0.0191 | 14 |
| [AS9146](https://asrank.caida.org/asns/9146) | 1,930 | 30.0 | 36.5 | 0.0450 | 265 |
| [AS20875](https://asrank.caida.org/asns/20875) | 327 | 28.0 | 24.6 | 0.0000 | 4 |
| [AS42560](https://asrank.caida.org/asns/42560) | 68 | 26.0 | 92.2 | 0.0431 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 26 | 17.8 | 58.9 | 0.0931 | 5 |
| [AS57888](https://asrank.caida.org/asns/57888) | 19 | 22.3 | 18.3 | 0.0478 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 16 | 11.5 | 24.6 | 0.0011 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 15 | 26.3 | 50.2 | 0.0226 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 9 | 4.6 | 40.4 | 0.0164 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 9 | 32.9 | 8.2 | 0.0235 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 6 | 29.0 | 12.6 | 0.1031 | 4 |
| [AS212572](https://asrank.caida.org/asns/212572) | 4 | 41.0 | 23.3 | 0.0874 | 3 |
| [AS202632](https://asrank.caida.org/asns/202632) | 3 | 26.3 | 56.2 | 0.0829 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 20.1 | 76.4 | 0.0122 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 2 | 10.7 | 27.9 | 0.0885 | 0 |
| [AS60588](https://asrank.caida.org/asns/60588) | 2 | 57.5 | 6.5 | 0.0863 | 2 |

### March 2025

Only 5.6% of schools (460 of 8,184) are underserved (RTT $\geq 30.0$ ms and loss $\geq 0.0661$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **8,184**
- Underserved (top quartile RTT + loss): **460** (5.6%)
- Thresholds: RTT $\geq 30.0$ ms, loss $\geq 0.0661$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 4,284 | 12.0 | 46.6 | 0.0183 | 30 |
| [AS9146](https://asrank.caida.org/asns/9146) | 2,720 | 30.6 | 33.9 | 0.0404 | 419 |
| [AS20875](https://asrank.caida.org/asns/20875) | 968 | 28.4 | 24.6 | 0.0000 | 5 |
| [AS42560](https://asrank.caida.org/asns/42560) | 83 | 26.1 | 91.4 | 0.0470 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 32 | 17.4 | 60.2 | 0.0932 | 1 |
| [AS59847](https://asrank.caida.org/asns/59847) | 24 | 26.0 | 91.1 | 0.0056 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 19 | 10.3 | 37.6 | 0.0005 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 19 | 24.3 | 18.3 | 0.0632 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 8 | 35.5 | 4.9 | 0.0111 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 8 | 5.3 | 32.3 | 0.0222 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 6 | 28.9 | 12.5 | 0.0992 | 2 |
| [AS57869](https://asrank.caida.org/asns/57869) | 5 | 22.9 | 64.4 | 0.0524 | 1 |
| [AS212572](https://asrank.caida.org/asns/212572) | 3 | 30.3 | 23.7 | 0.0851 | 1 |
| [AS202632](https://asrank.caida.org/asns/202632) | 2 | 26.1 | 58.0 | 0.1111 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 27.2 | 42.3 | 0.0811 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 12.5 | 28.3 | 0.1340 | 0 |
| [AS60588](https://asrank.caida.org/asns/60588) | 1 | 53.3 | 7.0 | 0.1230 | 1 |

### April 2025

Only 5.8% of schools (305 of 5,258) are underserved (RTT $\geq 30.9$ ms and loss $\geq 0.0627$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5,258**
- Underserved (top quartile RTT + loss): **305** (5.8%)
- Thresholds: RTT $\geq 30.9$ ms, loss $\geq 0.0627$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 2,476 | 10.5 | 48.3 | 0.0164 | 12 |
| [AS9146](https://asrank.caida.org/asns/9146) | 2,054 | 30.4 | 37.3 | 0.0351 | 278 |
| [AS20875](https://asrank.caida.org/asns/20875) | 568 | 30.8 | 29.4 | 0.0003 | 11 |
| [AS42560](https://asrank.caida.org/asns/42560) | 72 | 25.8 | 92.4 | 0.0473 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 21 | 17.7 | 57.5 | 0.0945 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 18 | 8.2 | 49.8 | 0.0049 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 14 | 25.2 | 18.0 | 0.0518 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 9 | 37.2 | 4.3 | 0.0296 | 2 |
| [AS42571](https://asrank.caida.org/asns/42571) | 7 | 4.7 | 38.0 | 0.0118 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 6 | 28.7 | 12.4 | 0.0867 | 2 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 25.9 | 93.3 | 0.0503 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 3 | 5.2 | 46.1 | 0.0008 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 3 | 30.5 | 17.7 | 0.0612 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 2 | 25.5 | 56.0 | 0.1104 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 7.8 | 44.1 | 0.1099 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 27.3 | 45.5 | 0.0811 | 0 |

### May 2025

Only 6.2% of schools (324 of 5,239) are underserved (RTT $\geq 30.9$ ms and loss $\geq 0.0667$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5,239**
- Underserved (top quartile RTT + loss): **324** (6.2%)
- Thresholds: RTT $\geq 30.9$ ms, loss $\geq 0.0667$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 2,487 | 10.1 | 46.9 | 0.0155 | 11 |
| [AS9146](https://asrank.caida.org/asns/9146) | 1,887 | 30.3 | 37.5 | 0.0379 | 297 |
| [AS20875](https://asrank.caida.org/asns/20875) | 702 | 31.7 | 32.2 | 0.0004 | 14 |
| [AS42560](https://asrank.caida.org/asns/42560) | 76 | 25.3 | 91.6 | 0.0394 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 23 | 17.3 | 59.4 | 0.0957 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 19 | 9.1 | 42.2 | 0.0311 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 9 | 15.7 | 19.4 | 0.0159 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 9 | 5.4 | 36.5 | 0.0290 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 7 | 38.7 | 6.3 | 0.0241 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 6 | 28.2 | 13.9 | 0.1013 | 1 |
| [AS212572](https://asrank.caida.org/asns/212572) | 3 | 30.3 | 22.4 | 0.0691 | 1 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 26.5 | 93.2 | 0.0791 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 2 | 26.9 | 40.5 | 0.0675 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 2 | 5.1 | 39.5 | 0.0269 | 0 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 2.6 | 0.8 | 0.0016 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 27.5 | 42.2 | 0.0802 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 5.8 | 19.7 | 0.0928 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 1 | 0.4 | 66.1 | 0.0421 | 0 |

### June 2025

Only 5.5% of schools (280 of 5,106) are underserved (RTT $\geq 30.7$ ms and loss $\geq 0.0644$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **5,106**
- Underserved (top quartile RTT + loss): **280** (5.5%)
- Thresholds: RTT $\geq 30.7$ ms, loss $\geq 0.0644$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 2,600 | 9.5 | 49.3 | 0.0146 | 8 |
| [AS9146](https://asrank.caida.org/asns/9146) | 1,811 | 30.8 | 37.8 | 0.0351 | 251 |
| [AS20875](https://asrank.caida.org/asns/20875) | 537 | 30.3 | 42.8 | 0.0003 | 18 |
| [AS42560](https://asrank.caida.org/asns/42560) | 77 | 25.9 | 92.4 | 0.0407 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 21 | 17.1 | 65.8 | 0.0694 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 16 | 11.8 | 37.6 | 0.0147 | 1 |
| [AS57888](https://asrank.caida.org/asns/57888) | 12 | 13.4 | 18.1 | 0.0206 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 7 | 37.2 | 4.9 | 0.0111 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 5 | 5.2 | 25.3 | 0.0399 | 1 |
| [AS57869](https://asrank.caida.org/asns/57869) | 4 | 26.0 | 81.2 | 0.0644 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 4 | 22.9 | 9.5 | 0.0878 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 3 | 29.6 | 28.9 | 0.0759 | 1 |
| [AS212238](https://asrank.caida.org/asns/212238) | 2 | 1.0 | 60.4 | 0.0508 | 0 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1 | 18.2 | 20.2 | 0.0000 | 0 |
| [AS14061](https://asrank.caida.org/asns/14061) | 1 | 2.1 | 0.8 | 0.0026 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 27.8 | 44.7 | 0.0838 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 5.6 | 67.3 | 0.0492 | 0 |
| [AS43940](https://asrank.caida.org/asns/43940) | 1 | 15.9 | 6.4 | 0.1471 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 1 | 3.0 | 55.5 | 0.0259 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 25.8 | 53.9 | 0.1024 | 0 |

### July 2025

Only 5.9% of schools (118 of 1,999) are underserved (RTT $\geq 31.4$ ms and loss $\geq 0.0658$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,999**
- Underserved (top quartile RTT + loss): **118** (5.9%)
- Thresholds: RTT $\geq 31.4$ ms, loss $\geq 0.0658$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 928 | 8.9 | 51.4 | 0.0199 | 3 |
| [AS9146](https://asrank.caida.org/asns/9146) | 762 | 31.4 | 38.6 | 0.0284 | 111 |
| [AS20875](https://asrank.caida.org/asns/20875) | 211 | 31.0 | 48.6 | 0.0000 | 2 |
| [AS42560](https://asrank.caida.org/asns/42560) | 52 | 25.7 | 89.1 | 0.0286 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 12 | 15.8 | 50.1 | 0.0049 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 9 | 18.2 | 67.8 | 0.0648 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 7 | 13.2 | 20.5 | 0.0888 | 0 |
| [AS5391](https://asrank.caida.org/asns/5391) | 5 | 13.4 | 29.6 | 0.0000 | 0 |
| [AS8400](https://asrank.caida.org/asns/8400) | 3 | 39.6 | 8.9 | 0.1218 | 2 |
| [AS35567](https://asrank.caida.org/asns/35567) | 3 | 37.1 | 7.0 | 0.0102 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 23.0 | 9.1 | 0.0817 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 26.0 | 80.9 | 0.0381 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 1 | 4.9 | 64.2 | 0.0570 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 1 | 23.4 | 35.5 | 0.0436 | 0 |

### August 2025

Only 5.1% of schools (26 of 513) are underserved (RTT $\geq 29.7$ ms and loss $\geq 0.0631$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **513**
- Underserved (top quartile RTT + loss): **26** (5.1%)
- Thresholds: RTT $\geq 29.7$ ms, loss $\geq 0.0631$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 187 | 9.4 | 50.4 | 0.0169 | 0 |
| [AS9146](https://asrank.caida.org/asns/9146) | 170 | 28.5 | 43.7 | 0.0380 | 18 |
| [AS20875](https://asrank.caida.org/asns/20875) | 58 | 32.9 | 48.6 | 0.0000 | 1 |
| [AS42560](https://asrank.caida.org/asns/42560) | 56 | 25.4 | 93.3 | 0.0347 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 11 | 11.8 | 37.9 | 0.0037 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 7 | 39.3 | 19.9 | 0.1127 | 5 |
| [AS59847](https://asrank.caida.org/asns/59847) | 7 | 6.0 | 52.1 | 0.0198 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 4 | 17.8 | 67.9 | 0.0546 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 25.8 | 9.8 | 0.0736 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 25.5 | 123.2 | 0.0796 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 2 | 7.5 | 39.2 | 0.0336 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 28.9 | 92.3 | 0.0016 | 0 |
| [AS12810](https://asrank.caida.org/asns/12810) | 1 | 40.0 | 1.9 | 0.0062 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 5.4 | 235.3 | 0.0472 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 38.7 | 7.6 | 0.0813 | 1 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.3 | 47.3 | 0.0774 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 1 | 22.4 | 60.3 | 0.0675 | 0 |

### September 2025

Only 6.6% of schools (53 of 809) are underserved (RTT $\geq 30.8$ ms and loss $\geq 0.0659$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **809**
- Underserved (top quartile RTT + loss): **53** (6.6%)
- Thresholds: RTT $\geq 30.8$ ms, loss $\geq 0.0659$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 348 | 9.7 | 51.0 | 0.0140 | 3 |
| [AS9146](https://asrank.caida.org/asns/9146) | 241 | 30.2 | 35.8 | 0.0452 | 42 |
| [AS20875](https://asrank.caida.org/asns/20875) | 107 | 33.9 | 46.2 | 0.0008 | 3 |
| [AS42560](https://asrank.caida.org/asns/42560) | 65 | 25.8 | 92.6 | 0.0345 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 14 | 10.2 | 49.1 | 0.0273 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 9 | 6.0 | 52.1 | 0.0230 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 44.6 | 17.4 | 0.1128 | 4 |
| [AS16178](https://asrank.caida.org/asns/16178) | 4 | 17.8 | 57.0 | 0.1025 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 25.6 | 18.2 | 0.0974 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 29.7 | 39.6 | 0.0712 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 25.7 | 111.7 | 0.0939 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 2 | 12.8 | 91.1 | 0.0697 | 0 |
| [AS42571](https://asrank.caida.org/asns/42571) | 2 | 6.0 | 37.1 | 0.0129 | 0 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1 | 17.7 | 19.2 | 0.0000 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 26.7 | 91.5 | 0.0000 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 37.4 | 9.6 | 0.0195 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.9 | 52.4 | 0.0824 | 0 |

### October 2025

Only 4.4% of schools (37 of 836) are underserved (RTT $\geq 30.4$ ms and loss $\geq 0.0681$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **836**
- Underserved (top quartile RTT + loss): **37** (4.4%)
- Thresholds: RTT $\geq 30.4$ ms, loss $\geq 0.0681$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 326 | 10.3 | 48.6 | 0.0161 | 0 |
| [AS9146](https://asrank.caida.org/asns/9146) | 279 | 28.2 | 43.7 | 0.0445 | 31 |
| [AS20875](https://asrank.caida.org/asns/20875) | 107 | 34.3 | 43.1 | 0.0030 | 2 |
| [AS42560](https://asrank.caida.org/asns/42560) | 63 | 25.9 | 93.2 | 0.0322 | 2 |
| [AS21107](https://asrank.caida.org/asns/21107) | 21 | 9.4 | 49.1 | 0.0231 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 11 | 5.9 | 52.1 | 0.0200 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 8 | 42.1 | 17.8 | 0.0459 | 2 |
| [AS216200](https://asrank.caida.org/asns/216200) | 5 | 23.4 | 19.8 | 0.0966 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 4 | 29.5 | 42.8 | 0.0982 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 3 | 32.9 | 9.2 | 0.0332 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 2 | 8.9 | 106.0 | 0.0505 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 2 | 27.1 | 59.0 | 0.0064 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 26.3 | 101.9 | 0.1001 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.7 | 53.1 | 0.0873 | 0 |
| [AS204957](https://asrank.caida.org/asns/204957) | 1 | 6.7 | 20.3 | 0.0014 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 1 | 22.6 | 56.4 | 0.0870 | 0 |

### November 2025

Only 5.3% of schools (35 of 658) are underserved (RTT $\geq 31.1$ ms and loss $\geq 0.0726$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **658**
- Underserved (top quartile RTT + loss): **35** (5.3%)
- Thresholds: RTT $\geq 31.1$ ms, loss $\geq 0.0726$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 225 | 29.4 | 36.9 | 0.0388 | 27 |
| [AS25144](https://asrank.caida.org/asns/25144) | 219 | 9.6 | 44.2 | 0.0174 | 1 |
| [AS20875](https://asrank.caida.org/asns/20875) | 94 | 34.3 | 43.6 | 0.0012 | 3 |
| [AS42560](https://asrank.caida.org/asns/42560) | 66 | 25.7 | 93.4 | 0.0412 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 24 | 10.3 | 32.6 | 0.0181 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 45.5 | 23.0 | 0.0468 | 1 |
| [AS59847](https://asrank.caida.org/asns/59847) | 5 | 5.5 | 62.1 | 0.0200 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 4 | 25.7 | 14.4 | 0.1017 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 3 | 29.8 | 42.9 | 0.0965 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 26.0 | 112.9 | 0.0882 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 2 | 35.4 | 3.4 | 0.0200 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 2 | 8.5 | 58.0 | 0.0637 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 30.1 | 36.8 | 0.0769 | 1 |
| [AS202632](https://asrank.caida.org/asns/202632) | 2 | 26.1 | 48.5 | 0.1317 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 26.3 | 90.1 | 0.0000 | 0 |
| [AS60588](https://asrank.caida.org/asns/60588) | 1 | 54.5 | 4.8 | 0.1705 | 1 |

### December 2025

Only 6.3% of schools (39 of 618) are underserved (RTT $\geq 31.1$ ms and loss $\geq 0.0715$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **618**
- Underserved (top quartile RTT + loss): **39** (6.3%)
- Thresholds: RTT $\geq 31.1$ ms, loss $\geq 0.0715$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 235 | 10.8 | 38.4 | 0.0112 | 2 |
| [AS9146](https://asrank.caida.org/asns/9146) | 214 | 29.9 | 32.2 | 0.0374 | 30 |
| [AS20875](https://asrank.caida.org/asns/20875) | 66 | 34.5 | 43.2 | 0.0007 | 3 |
| [AS42560](https://asrank.caida.org/asns/42560) | 65 | 25.5 | 103.2 | 0.0391 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 18 | 12.7 | 33.6 | 0.0219 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 43.2 | 23.2 | 0.0415 | 2 |
| [AS39826](https://asrank.caida.org/asns/39826) | 2 | 9.4 | 80.8 | 0.0466 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 24.8 | 103.0 | 0.0979 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 29.1 | 38.0 | 0.0722 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 2 | 25.6 | 16.9 | 0.0907 | 0 |
| [AS16178](https://asrank.caida.org/asns/16178) | 1 | 30.3 | 42.7 | 0.0956 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 27.2 | 90.0 | 0.0000 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 36.3 | 9.7 | 0.0225 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 1 | 5.2 | 58.3 | 0.0188 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.2 | 52.8 | 0.1660 | 0 |
| [AS60588](https://asrank.caida.org/asns/60588) | 1 | 63.7 | 4.8 | 0.1627 | 1 |

### January 2026

Only 4.7% of schools (23 of 490) are underserved (RTT $\geq 30.9$ ms and loss $\geq 0.0705$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **490**
- Underserved (top quartile RTT + loss): **23** (4.7%)
- Thresholds: RTT $\geq 30.9$ ms, loss $\geq 0.0705$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 213 | 29.5 | 46.9 | 0.0330 | 19 |
| [AS25144](https://asrank.caida.org/asns/25144) | 110 | 10.6 | 46.8 | 0.0189 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 76 | 29.2 | 45.8 | 0.0011 | 2 |
| [AS42560](https://asrank.caida.org/asns/42560) | 60 | 25.7 | 123.5 | 0.0318 | 2 |
| [AS21107](https://asrank.caida.org/asns/21107) | 12 | 8.4 | 42.9 | 0.0072 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 39.8 | 28.2 | 0.0365 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 4 | 6.2 | 59.3 | 0.0213 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 19.8 | 131.4 | 0.0870 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 29.4 | 39.0 | 0.0684 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 27.4 | 91.8 | 0.0000 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 38.0 | 9.4 | 0.0235 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 17.1 | 12.8 | 0.0806 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.4 | 63.1 | 0.0828 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 1 | 22.5 | 20.1 | 0.0505 | 0 |

### February 2026

Only 7.0% of schools (46 of 655) are underserved (RTT $\geq 30.5$ ms and loss $\geq 0.0730$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **655**
- Underserved (top quartile RTT + loss): **46** (7.0%)
- Thresholds: RTT $\geq 30.5$ ms, loss $\geq 0.0730$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 252 | 30.0 | 32.7 | 0.0490 | 42 |
| [AS25144](https://asrank.caida.org/asns/25144) | 205 | 10.0 | 44.1 | 0.0164 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 83 | 29.8 | 47.7 | 0.0020 | 2 |
| [AS42560](https://asrank.caida.org/asns/42560) | 63 | 25.5 | 93.6 | 0.0344 | 2 |
| [AS21107](https://asrank.caida.org/asns/21107) | 20 | 10.7 | 52.1 | 0.0430 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 12 | 6.0 | 59.2 | 0.0182 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 40.0 | 26.3 | 0.0285 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 4 | 22.9 | 18.9 | 0.0845 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 29.0 | 37.8 | 0.0788 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 2 | 29.1 | 55.3 | 0.0081 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 20.5 | 117.0 | 0.0999 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 36.8 | 9.7 | 0.0167 | 0 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1 | 18.0 | 49.2 | 0.0000 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 11.8 | 17.1 | 0.0688 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 25.7 | 53.9 | 0.1647 | 0 |

### March 2026

Only 4.2% of schools (29 of 696) are underserved (RTT $\geq 28.4$ ms and loss $\geq 0.0811$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **696**
- Underserved (top quartile RTT + loss): **29** (4.2%)
- Thresholds: RTT $\geq 28.4$ ms, loss $\geq 0.0811$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS25144](https://asrank.caida.org/asns/25144) | 287 | 9.8 | 45.1 | 0.0220 | 1 |
| [AS9146](https://asrank.caida.org/asns/9146) | 205 | 28.3 | 38.5 | 0.0470 | 23 |
| [AS20875](https://asrank.caida.org/asns/20875) | 95 | 29.3 | 46.3 | 0.0018 | 4 |
| [AS42560](https://asrank.caida.org/asns/42560) | 56 | 25.3 | 93.4 | 0.0367 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 21 | 5.6 | 58.5 | 0.0172 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 18 | 10.1 | 49.6 | 0.0656 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 5 | 40.2 | 31.5 | 0.0313 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 4 | 23.4 | 18.8 | 0.0525 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 2 | 42.5 | 6.9 | 0.0102 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 28.8 | 42.8 | 0.0839 | 1 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 25.0 | 61.9 | 0.1468 | 0 |

### April 2026

Only 4.8% of schools (23 of 482) are underserved (RTT $\geq 29.7$ ms and loss $\geq 0.0954$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **482**
- Underserved (top quartile RTT + loss): **23** (4.8%)
- Thresholds: RTT $\geq 29.7$ ms, loss $\geq 0.0954$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 206 | 27.8 | 48.6 | 0.0469 | 21 |
| [AS25144](https://asrank.caida.org/asns/25144) | 138 | 12.7 | 44.3 | 0.0425 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 58 | 30.3 | 40.0 | 0.0006 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 53 | 25.7 | 93.5 | 0.0421 | 1 |
| [AS21107](https://asrank.caida.org/asns/21107) | 12 | 16.2 | 49.9 | 0.0864 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 40.2 | 24.6 | 0.0356 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 24.8 | 115.2 | 0.1028 | 1 |
| [AS35107](https://asrank.caida.org/asns/35107) | 2 | 27.6 | 54.8 | 0.0067 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 1 | 11.6 | 37.7 | 0.0001 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 37.5 | 9.5 | 0.0183 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 25.0 | 48.8 | 0.1683 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 1 | 22.5 | 52.5 | 0.1056 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 1 | 23.0 | 20.0 | 0.0469 | 0 |

### May 2026

Only 7.1% of schools (38 of 536) are underserved (RTT $\geq 33.1$ ms and loss $\geq 0.0877$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **536**
- Underserved (top quartile RTT + loss): **38** (7.1%)
- Thresholds: RTT $\geq 33.1$ ms, loss $\geq 0.0877$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 183 | 32.6 | 47.4 | 0.0617 | 37 |
| [AS25144](https://asrank.caida.org/asns/25144) | 173 | 14.5 | 45.4 | 0.0356 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 86 | 29.5 | 43.7 | 0.0023 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 58 | 25.4 | 92.4 | 0.0387 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 12 | 14.1 | 50.8 | 0.0881 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 7 | 40.0 | 27.9 | 0.0261 | 0 |
| [AS209854](https://asrank.caida.org/asns/209854) | 3 | 11.7 | 75.3 | 0.0000 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 23.1 | 10.3 | 0.0574 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 28.3 | 37.2 | 0.0901 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 33.5 | 124.2 | 0.1004 | 1 |
| [AS35107](https://asrank.caida.org/asns/35107) | 2 | 28.6 | 51.3 | 0.0056 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 1 | 11.6 | 89.6 | 0.0000 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 15.7 | 14.7 | 0.0552 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 1 | 37.2 | 9.3 | 0.0152 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 1 | 5.7 | 59.6 | 0.0772 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 26.8 | 60.1 | 0.1540 | 0 |

### June 2026

Only 9.9% of schools (34 of 345) are underserved (RTT $\geq 41.1$ ms and loss $\geq 0.0866$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **345**
- Underserved (top quartile RTT + loss): **34** (9.9%)
- Thresholds: RTT $\geq 41.1$ ms, loss $\geq 0.0866$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 136 | 41.2 | 43.7 | 0.0761 | 32 |
| [AS25144](https://asrank.caida.org/asns/25144) | 85 | 14.1 | 45.9 | 0.0015 | 1 |
| [AS20875](https://asrank.caida.org/asns/20875) | 52 | 30.2 | 43.9 | 0.0000 | 1 |
| [AS42560](https://asrank.caida.org/asns/42560) | 47 | 25.3 | 93.6 | 0.0373 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 7 | 16.1 | 48.1 | 0.1030 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 6 | 41.4 | 28.6 | 0.0268 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 6 | 5.5 | 55.7 | 0.0848 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 2 | 33.6 | 113.1 | 0.0959 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 28.4 | 38.4 | 0.0875 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 2 | 23.2 | 14.6 | 0.0583 | 0 |

### July 2026

Only 6.8% of schools (19 of 280) are underserved (RTT $\geq 35.8$ ms and loss $\geq 0.0713$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **280**
- Underserved (top quartile RTT + loss): **19** (6.8%)
- Thresholds: RTT $\geq 35.8$ ms, loss $\geq 0.0713$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 145 | 32.8 | 48.2 | 0.0436 | 19 |
| [AS25144](https://asrank.caida.org/asns/25144) | 71 | 11.7 | 88.2 | 0.0147 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 31 | 25.7 | 91.9 | 0.0327 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 25 | 28.7 | 38.8 | 0.0000 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 2 | 15.8 | 34.7 | 0.1059 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 28.8 | 46.6 | 0.0128 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 1 | 33.8 | 74.5 | 0.0939 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 1 | 41.8 | 25.0 | 0.0486 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 1 | 5.2 | 58.8 | 0.0623 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 31.9 | 16.9 | 0.0056 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 1 | 23.2 | 19.7 | 0.0497 | 0 |

### August 2026

Only 4.2% of schools (13 of 313) are underserved (RTT $\geq 39.6$ ms and loss $\geq 0.0665$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **313**
- Underserved (top quartile RTT + loss): **13** (4.2%)
- Thresholds: RTT $\geq 39.6$ ms, loss $\geq 0.0665$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 139 | 34.4 | 49.0 | 0.0368 | 13 |
| [AS25144](https://asrank.caida.org/asns/25144) | 67 | 15.1 | 49.6 | 0.0201 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 44 | 28.6 | 48.1 | 0.0000 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 40 | 25.7 | 92.4 | 0.0340 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 6 | 14.2 | 42.0 | 0.0556 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 30.7 | 10.1 | 0.0471 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 33.6 | 92.7 | 0.0790 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 3 | 40.9 | 25.3 | 0.0287 | 0 |
| [AS47959](https://asrank.caida.org/asns/47959) | 2 | 35.4 | 19.7 | 0.0984 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 29.5 | 35.2 | 0.0527 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 2 | 39.8 | 6.0 | 0.0068 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 28.8 | 46.3 | 0.0053 | 0 |
| [AS202632](https://asrank.caida.org/asns/202632) | 1 | 32.0 | 10.4 | 0.0005 | 0 |

### September 2026

Only 5.2% of schools (31 of 592) are underserved (RTT $\geq 34.1$ ms and loss $\geq 0.0775$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **592**
- Underserved (top quartile RTT + loss): **31** (5.2%)
- Thresholds: RTT $\geq 34.1$ ms, loss $\geq 0.0775$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 255 | 32.4 | 42.1 | 0.0486 | 26 |
| [AS25144](https://asrank.caida.org/asns/25144) | 143 | 14.1 | 45.6 | 0.0148 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 93 | 30.0 | 36.7 | 0.0023 | 3 |
| [AS42560](https://asrank.caida.org/asns/42560) | 59 | 25.0 | 93.1 | 0.0383 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 20 | 16.1 | 46.0 | 0.0805 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 6 | 11.8 | 27.2 | 0.0546 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 5 | 46.5 | 23.2 | 0.0035 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 31.8 | 17.4 | 0.0744 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 34.0 | 92.8 | 0.0913 | 1 |
| [AS35567](https://asrank.caida.org/asns/35567) | 2 | 46.8 | 5.8 | 0.0139 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 29.7 | 34.0 | 0.0087 | 0 |
| [AS60588](https://asrank.caida.org/asns/60588) | 1 | 50.6 | 4.7 | 0.1000 | 1 |
| [AS212572](https://asrank.caida.org/asns/212572) | 1 | 22.7 | 56.8 | 0.0783 | 0 |

### October 2026

Only 5.9% of schools (36 of 610) are underserved (RTT $\geq 35.4$ ms and loss $\geq 0.0784$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **610**
- Underserved (top quartile RTT + loss): **36** (5.9%)
- Thresholds: RTT $\geq 35.4$ ms, loss $\geq 0.0784$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 262 | 32.6 | 41.4 | 0.0485 | 35 |
| [AS25144](https://asrank.caida.org/asns/25144) | 168 | 14.6 | 42.7 | 0.0323 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 87 | 29.4 | 37.6 | 0.0000 | 0 |
| [AS42560](https://asrank.caida.org/asns/42560) | 56 | 25.1 | 102.0 | 0.0380 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 17 | 18.5 | 46.2 | 0.0753 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 5 | 53.6 | 27.1 | 0.0135 | 1 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 32.7 | 17.1 | 0.0906 | 0 |
| [AS59847](https://asrank.caida.org/asns/59847) | 3 | 4.9 | 57.8 | 0.0692 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 33.6 | 92.7 | 0.0907 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 30.0 | 33.4 | 0.0509 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 2 | 43.3 | 6.8 | 0.0086 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 29.1 | 26.8 | 0.0081 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 1 | 13.0 | 16.3 | 0.0855 | 0 |

### November 2026

Only 6.9% of schools (39 of 568) are underserved (RTT $\geq 33.7$ ms and loss $\geq 0.0808$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **568**
- Underserved (top quartile RTT + loss): **39** (6.9%)
- Thresholds: RTT $\geq 33.7$ ms, loss $\geq 0.0808$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 244 | 32.2 | 45.2 | 0.0523 | 38 |
| [AS25144](https://asrank.caida.org/asns/25144) | 151 | 14.5 | 46.3 | 0.0230 | 0 |
| [AS20875](https://asrank.caida.org/asns/20875) | 84 | 27.9 | 46.0 | 0.0005 | 1 |
| [AS42560](https://asrank.caida.org/asns/42560) | 53 | 25.2 | 92.6 | 0.0427 | 0 |
| [AS21107](https://asrank.caida.org/asns/21107) | 16 | 17.4 | 44.1 | 0.0835 | 0 |
| [AS57888](https://asrank.caida.org/asns/57888) | 5 | 56.6 | 36.2 | 0.0223 | 0 |
| [AS35567](https://asrank.caida.org/asns/35567) | 4 | 43.4 | 3.3 | 0.0134 | 0 |
| [AS57869](https://asrank.caida.org/asns/57869) | 3 | 20.0 | 93.5 | 0.0774 | 0 |
| [AS216200](https://asrank.caida.org/asns/216200) | 3 | 32.9 | 17.4 | 0.0721 | 0 |
| [AS39826](https://asrank.caida.org/asns/39826) | 2 | 14.8 | 18.0 | 0.0354 | 0 |
| [AS212572](https://asrank.caida.org/asns/212572) | 2 | 29.4 | 32.6 | 0.0584 | 0 |
| [AS35107](https://asrank.caida.org/asns/35107) | 1 | 28.3 | 32.1 | 0.0117 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 20,522 of 21,159 traceroutes (97.0%) were attributed to a school, covering 550 of 559 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 6603 client IPs carry 550 schools: counting IPs overstates the school count by $12.01\times$. 157 IPs (2.4%) serve more than one school (up to 4), and 426 schools (77.5%) appear on more than one IP (up to 69). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 500 schools with at least 5 attributed tests, median RTT across schools is 28 ms and 40 (8.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 55.5% of their tests on average, and take a median of 2 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 55% of the variance in school median RTT (log scale; 9 ISPs, 495 schools), leaving 45% unexplained. Most of the gap between schools is therefore explained by *which* ISP they are on, making procurement the lever rather than routing. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.36$ | $<10^{-4}$ | 500 | yes |
| AS path length vs median RTT | $+0.30$ | $<10^{-4}$ | 500 | yes |
| Transit countries vs median RTT | $+0.49$ | $<10^{-4}$ | 500 | yes |
| Path churn vs median loss | $-0.02$ | $0.695$ | 500 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 3 distinct IXPs; 10,471 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 10,470 | 51.0% | 423 | BH Telecom d.d. Sarajevo ([AS9146](https://asrank.caida.org/asns/9146)), "Telekomunikacije Republike Srpske" akcionarsko drustvo Banja Luka ([AS25144](https://asrank.caida.org/asns/25144)) |
| [VIX](https://www.peeringdb.com/search?q=VIX) | 4,535 | 22.1% | 187 | BH Telecom d.d. Sarajevo ([AS9146](https://asrank.caida.org/asns/9146)), Blicnet d.o.o. ([AS21107](https://asrank.caida.org/asns/21107)) |
| [Equinix Palo Alto](https://www.peeringdb.com/search?q=Equinix%20Palo%20Alto) | 1 | 0.0% | 1 | "Telekomunikacije Republike Srpske" akcionarsko drustvo Banja Luka ([AS25144](https://asrank.caida.org/asns/25144)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `e4742d55` | BH Telecom d.d. Sarajevo ([AS9146](https://asrank.caida.org/asns/9146)) | Tuzla-Herzegovina-Neretva-BA | 36 | 342 | 1.6 | 0.046 | 94% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 3 |  |
| `4aae5727` | "Telekomunikacije Republike Srpske" akcionarsko drustvo Banja Luka ([AS25144](https://asrank.caida.org/asns/25144)) | Banja Luka-Banja Luka-BA | 21 | 120 | 0.1 | 0.000 | 95% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 2 |  |
| `89b8b8c9` | HT d.o.o. Mostar ([AS20875](https://asrank.caida.org/asns/20875)) | Mostar-Herzegovina-Neretva-BA | 58 | 63 | 18.3 | 0.000 | 0% | — | 3 |  |
| `402d1a2c` | HT d.o.o. Mostar ([AS20875](https://asrank.caida.org/asns/20875)) | Mostar-Herzegovina-Neretva-BA | 41 | 60 | 23.6 | 0.000 | 0% | — | 3 |  |
| `5a7c453d` | "Telekomunikacije Republike Srpske" akcionarsko drustvo Banja Luka ([AS25144](https://asrank.caida.org/asns/25144)) | Tuzla-Herzegovina-Neretva-BA | 10 | 60 | 6.2 | 0.023 | 80% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 3 |  |
| `da078a24` | Telesat d.o.o. ([AS57888](https://asrank.caida.org/asns/57888)) | Tuzla-Herzegovina-Neretva-BA | 42 | 58 | 30.3 | 0.054 | 7% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 4 |  |
| `bf179224` | Telesat d.o.o. ([AS57888](https://asrank.caida.org/asns/57888)) | Tuzla-Herzegovina-Neretva-BA | 10 | 57 | 36.1 | 0.011 | 0% | — | 4 |  |
| `479933af` | HT d.o.o. Mostar ([AS20875](https://asrank.caida.org/asns/20875)) | Mostar-Herzegovina-Neretva-BA | 22 | 56 | 2.0 | 0.000 | 0% | — | 3 |  |
| `9195e4ed` | "Telekomunikacije Republike Srpske" akcionarsko drustvo Banja Luka ([AS25144](https://asrank.caida.org/asns/25144)) | Prijedor-Banja Luka-BA | 32 | 56 | 0.5 | 0.002 | 100% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 3 |  |
| `f1d8e332` | DASTO semtel d.o.o. ([AS35567](https://asrank.caida.org/asns/35567)) | Tuzla-Herzegovina-Neretva-BA | 18 | 55 | 4.4 | 0.002 | 94% | [SOX Serbia](https://www.peeringdb.com/search?q=SOX%20Serbia) | 4 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| BH Telecom d.d. Sarajevo | [AS9146](https://asrank.caida.org/asns/9146) | 204 | 36 | 11 | 50% ± 44% | 39 |
| "Telekomunikacije Republike Srpske" akcionarsko drustvo Banja Luka | [AS25144](https://asrank.caida.org/asns/25144) | 159 | 15 | 9 | 86% ± 26% | 0 |
| HT d.o.o. Mostar | [AS20875](https://asrank.caida.org/asns/20875) | 64 | 28 | 7 | 0% ± 1% | 0 |
| Telemach d.o.o. Sarajevo | [AS42560](https://asrank.caida.org/asns/42560) | 44 | 25 | 4 | 43% ± 43% | 1 |
| Blicnet d.o.o. | [AS21107](https://asrank.caida.org/asns/21107) | 9 | 13 | 11 | 96% ± 3% | 0 |
| Telesat d.o.o. | [AS57888](https://asrank.caida.org/asns/57888) | 5 | 54 | 2 | 1% ± 3% | 0 |
| Dinnet d.o.o. Gracanica | [AS216200](https://asrank.caida.org/asns/216200) | 4 | 33 | 3 | 95% ± 6% | 0 |
| DASTO semtel d.o.o. | [AS35567](https://asrank.caida.org/asns/35567) | 3 | 41 | 8 | 96% ± 3% | 0 |
| MISS.NET d.o.o. | [AS57869](https://asrank.caida.org/asns/57869) | 3 | 20 | 1 | 0% ± 0% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 2,368 of 20,522 attributed tests (11.5%) reported a Wi-Fi link, across 90 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **3% of Wi-Fi tests (78, across 15 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.95 km from the school GIGA has registered, but 21 km at the 90th percentile and 95 km at worst, with 686 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 76 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 63 | 83% |
| Generation | 802.11ac | 10 | 13% |
| Generation | 802.11g | 2 | 3% |
| Generation | 802.11ax | 1 | 1% |
| Band | 2.4 GHz | 64 | 85% |
| Band | 5 GHz | 11 | 15% |
| Security | WPA2 | 73 | 96% |
| Security | WPA3 | 2 | 3% |
| Security | Open | 1 | 1% |

1 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 130 Mb/s against a median measured 23.8 Mb/s — a ratio of 0.17. Only 10.3% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

32 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.17$ | $0.133$ | 76 | no |
| Signal strength vs RTT | $-0.24$ | $0.039$ | 76 | yes |
| Signal strength vs loss | $+0.13$ | $0.251$ | 76 | no |
| Radio rate vs throughput | $+0.37$ | $0.001$ | 76 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 13% (2 groups, 75 schools); Wi-Fi generation explains 10% (2 groups, 73 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 64 | 16.7 | 104 | -52 | 31 |
| 5 GHz | 11 | 68.5 | 585 | -50 | 26 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 63 | 17.3 | 117 | 30 |
| 802.11ac | 10 | 50.9 | 618 | 27 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **43.8 ms** between the best hour (03:00, 9.2 ms) and the worst (22:00, 53.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,631 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (9.2 ms), worst at 22:00 (53.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,567 | 23.9 | 49.9 | 0.0400 |
| Tuesday | 3,975 | 21.6 | 45.1 | 0.0328 |
| Wednesday | 4,050 | 20.6 | 48.2 | 0.0350 |
| Thursday | 4,089 | 21.6 | 43.3 | 0.0353 |
| Friday | 3,434 | 19.9 | 45.8 | 0.0330 |
| Saturday | 424 | 18.8 | 57.2 | 0.0427 |
| Sunday | 453 | 21.8 | 71.6 | 0.0441 |

- Tests/day: mean=1,333, min=24, max=3,138
- IPs/day: mean=279

### February 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **20.1 ms** between the best hour (22:00, 10.3 ms) and the worst (04:00, 30.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (15,469 tests); quietest: 23:00 (38)
- Median RTT: best at 22:00 (10.3 ms), worst at 04:00 (30.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 21,175 | 23.8 | 43.9 | 0.0327 |
| Tuesday | 15,633 | 23.4 | 45.2 | 0.0308 |
| Wednesday | 16,901 | 23.5 | 44.6 | 0.0340 |
| Thursday | 16,497 | 23.6 | 43.3 | 0.0290 |
| Friday | 14,011 | 23.7 | 45.5 | 0.0296 |
| Saturday | 2,577 | 21.7 | 51.1 | 0.0276 |
| Sunday | 2,528 | 20.9 | 52.2 | 0.0278 |

- Tests/day: mean=2,481, min=26, max=5,761
- IPs/day: mean=404

### March 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (17.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (25,906 tests); quietest: 23:00 (71)
- Median RTT: best at 01:00 (16.5 ms), worst at 23:00 (33.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 29,462 | 23.8 | 44.1 | 0.0263 |
| Tuesday | 29,334 | 23.8 | 43.2 | 0.0263 |
| Wednesday | 25,923 | 23.8 | 43.7 | 0.0268 |
| Thursday | 24,137 | 23.6 | 44.7 | 0.0266 |
| Friday | 26,071 | 24.0 | 46.3 | 0.0276 |
| Saturday | 4,778 | 23.4 | 49.2 | 0.0250 |
| Sunday | 4,380 | 23.4 | 43.1 | 0.0229 |

- Tests/day: mean=3,694, min=4, max=9,387
- IPs/day: mean=460

### April 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (12.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (17,783 tests); quietest: 02:00 (31)
- Median RTT: best at 03:00 (18.5 ms), worst at 21:00 (31.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 13,334 | 24.9 | 48.2 | 0.0289 |
| Tuesday | 17,858 | 23.7 | 46.9 | 0.0258 |
| Wednesday | 19,939 | 23.6 | 48.3 | 0.0260 |
| Thursday | 16,191 | 23.6 | 49.1 | 0.0262 |
| Friday | 14,248 | 24.0 | 49.0 | 0.0273 |
| Saturday | 1,882 | 23.0 | 52.5 | 0.0164 |
| Sunday | 1,539 | 22.2 | 53.0 | 0.0115 |

- Tests/day: mean=2,237, min=24, max=6,428
- IPs/day: mean=333

### May 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (19.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (18,248 tests); quietest: 02:00 (48)
- Median RTT: best at 03:00 (10.3 ms), worst at 04:00 (29.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 19,102 | 23.9 | 48.1 | 0.0277 |
| Tuesday | 20,076 | 24.0 | 48.1 | 0.0262 |
| Wednesday | 16,892 | 23.9 | 47.8 | 0.0282 |
| Thursday | 14,926 | 23.6 | 47.6 | 0.0245 |
| Friday | 12,002 | 24.2 | 47.6 | 0.0233 |
| Saturday | 1,697 | 23.6 | 57.2 | 0.0154 |
| Sunday | 1,815 | 23.2 | 49.5 | 0.0201 |

- Tests/day: mean=2,218, min=2, max=7,143
- IPs/day: mean=312

### June 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **27.0 ms** between the best hour (21:00, 2.0 ms) and the worst (04:00, 29.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (18,974 tests); quietest: 01:00 (77)
- Median RTT: best at 21:00 (2.0 ms), worst at 04:00 (29.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 17,964 | 23.8 | 49.9 | 0.0275 |
| Tuesday | 17,296 | 23.8 | 50.0 | 0.0257 |
| Wednesday | 17,254 | 23.8 | 48.8 | 0.0262 |
| Thursday | 14,718 | 23.7 | 50.1 | 0.0251 |
| Friday | 12,264 | 23.6 | 50.7 | 0.0268 |
| Saturday | 1,820 | 23.1 | 70.1 | 0.0223 |
| Sunday | 2,077 | 23.1 | 64.4 | 0.0213 |

- Tests/day: mean=2,195, min=13, max=5,625
- IPs/day: mean=290

### July 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (18.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (7,593 tests); quietest: 05:00 (18)
- Median RTT: best at 06:00 (12.4 ms), worst at 03:00 (30.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 6,459 | 23.5 | 57.6 | 0.0274 |
| Tuesday | 7,526 | 23.9 | 52.3 | 0.0244 |
| Wednesday | 6,119 | 23.7 | 52.4 | 0.0261 |
| Thursday | 5,881 | 24.0 | 51.5 | 0.0218 |
| Friday | 4,692 | 23.4 | 62.8 | 0.0241 |
| Saturday | 1,250 | 23.0 | 90.4 | 0.0299 |
| Sunday | 1,069 | 23.0 | 89.2 | 0.0288 |

- Tests/day: mean=846, min=2, max=2,971
- IPs/day: mean=136

### August 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **27.0 ms** between the best hour (06:00, 12.0 ms) and the worst (21:00, 39.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,820 tests); quietest: 05:00 (7)
- Median RTT: best at 06:00 (12.0 ms), worst at 21:00 (39.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,814 | 23.4 | 53.0 | 0.0280 |
| Tuesday | 2,875 | 23.8 | 52.3 | 0.0275 |
| Wednesday | 2,930 | 23.4 | 56.6 | 0.0282 |
| Thursday | 2,908 | 23.1 | 53.5 | 0.0275 |
| Friday | 3,328 | 23.3 | 52.5 | 0.0267 |
| Saturday | 728 | 22.3 | 86.1 | 0.0265 |
| Sunday | 649 | 22.8 | 86.4 | 0.0244 |

- Tests/day: mean=416, min=29, max=935
- IPs/day: mean=186

### September 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (13.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,520 tests); quietest: 04:00 (13)
- Median RTT: best at 03:00 (15.7 ms), worst at 02:00 (29.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,923 | 24.0 | 50.0 | 0.0313 |
| Tuesday | 6,281 | 24.0 | 49.4 | 0.0294 |
| Wednesday | 5,095 | 23.8 | 50.1 | 0.0312 |
| Thursday | 5,082 | 23.8 | 49.8 | 0.0291 |
| Friday | 4,781 | 24.0 | 50.8 | 0.0306 |
| Saturday | 561 | 23.3 | 63.2 | 0.0294 |
| Sunday | 608 | 22.7 | 53.0 | 0.0270 |

- Tests/day: mean=882, min=26, max=1,391
- IPs/day: mean=398

### October 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (15.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,967 tests); quietest: 22:00 (15)
- Median RTT: best at 23:00 (13.8 ms), worst at 03:00 (28.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,683 | 23.6 | 48.8 | 0.0294 |
| Tuesday | 4,945 | 24.0 | 48.6 | 0.0301 |
| Wednesday | 6,337 | 23.8 | 48.9 | 0.0301 |
| Thursday | 6,192 | 24.0 | 49.6 | 0.0294 |
| Friday | 5,606 | 23.7 | 49.6 | 0.0301 |
| Saturday | 595 | 22.5 | 56.8 | 0.0244 |
| Sunday | 555 | 22.5 | 52.3 | 0.0233 |

- Tests/day: mean=904, min=26, max=1,347
- IPs/day: mean=406

### November 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (17.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,096 tests); quietest: 03:00 (10)
- Median RTT: best at 01:00 (12.7 ms), worst at 23:00 (29.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,766 | 23.9 | 47.9 | 0.0344 |
| Tuesday | 3,972 | 23.3 | 48.5 | 0.0285 |
| Wednesday | 4,640 | 24.0 | 48.8 | 0.0327 |
| Thursday | 4,593 | 24.2 | 49.0 | 0.0331 |
| Friday | 4,054 | 24.8 | 50.1 | 0.0352 |
| Saturday | 517 | 23.6 | 63.0 | 0.0337 |
| Sunday | 612 | 23.8 | 45.2 | 0.0372 |

- Tests/day: mean=747, min=17, max=1,287
- IPs/day: mean=346

### December 2025

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (19.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,355 tests); quietest: 23:00 (8)
- Median RTT: best at 01:00 (15.0 ms), worst at 05:00 (34.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,621 | 24.6 | 49.2 | 0.0376 |
| Tuesday | 5,340 | 24.6 | 49.8 | 0.0364 |
| Wednesday | 4,613 | 24.5 | 51.3 | 0.0391 |
| Thursday | 4,289 | 24.7 | 49.1 | 0.0364 |
| Friday | 4,094 | 24.6 | 50.6 | 0.0382 |
| Saturday | 467 | 23.9 | 48.0 | 0.0303 |
| Sunday | 441 | 24.3 | 48.3 | 0.0293 |

- Tests/day: mean=654, min=1, max=1,256
- IPs/day: mean=308

### January 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **37.5 ms** between the best hour (06:00, 19.4 ms) and the worst (02:00, 56.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,701 tests); quietest: 05:00 (6)
- Median RTT: best at 06:00 (19.4 ms), worst at 02:00 (56.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,424 | 25.3 | 48.8 | 0.0291 |
| Tuesday | 2,972 | 25.5 | 49.4 | 0.0301 |
| Wednesday | 3,049 | 25.5 | 49.1 | 0.0305 |
| Thursday | 3,605 | 25.3 | 49.1 | 0.0312 |
| Friday | 3,449 | 25.3 | 49.4 | 0.0315 |
| Saturday | 703 | 25.8 | 64.8 | 0.0268 |
| Sunday | 578 | 25.5 | 63.3 | 0.0236 |

- Tests/day: mean=456, min=1, max=1,190
- IPs/day: mean=219

### February 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (13.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (5,072 tests); quietest: 23:00 (9)
- Median RTT: best at 03:00 (20.8 ms), worst at 23:00 (34.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,692 | 24.8 | 48.9 | 0.0383 |
| Tuesday | 4,975 | 24.4 | 49.1 | 0.0343 |
| Wednesday | 4,992 | 24.1 | 49.6 | 0.0372 |
| Thursday | 4,896 | 24.5 | 48.8 | 0.0372 |
| Friday | 4,654 | 24.2 | 49.3 | 0.0355 |
| Saturday | 708 | 24.2 | 50.3 | 0.0257 |
| Sunday | 594 | 25.9 | 57.3 | 0.0288 |

- Tests/day: mean=750, min=2, max=1,302
- IPs/day: mean=345

### March 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (16.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,864 tests); quietest: 23:00 (7)
- Median RTT: best at 19:00 (22.6 ms), worst at 22:00 (38.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,532 | 23.2 | 46.9 | 0.0352 |
| Tuesday | 5,946 | 24.3 | 48.1 | 0.0337 |
| Wednesday | 4,385 | 24.2 | 49.1 | 0.0367 |
| Thursday | 4,137 | 24.3 | 48.6 | 0.0369 |
| Friday | 3,511 | 23.4 | 49.3 | 0.0327 |
| Saturday | 640 | 22.5 | 64.9 | 0.0237 |
| Sunday | 701 | 22.8 | 64.9 | 0.0299 |

- Tests/day: mean=637, min=2, max=1,651
- IPs/day: mean=295

### April 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **32.9 ms** between the best hour (03:00, 21.1 ms) and the worst (05:00, 54.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,284 tests); quietest: 23:00 (7)
- Median RTT: best at 03:00 (21.1 ms), worst at 05:00 (54.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,491 | 24.8 | 46.9 | 0.0396 |
| Tuesday | 3,902 | 24.6 | 50.9 | 0.0401 |
| Wednesday | 4,943 | 24.6 | 49.2 | 0.0384 |
| Thursday | 4,773 | 24.6 | 51.1 | 0.0412 |
| Friday | 3,088 | 25.0 | 52.7 | 0.0392 |
| Saturday | 554 | 24.3 | 89.3 | 0.0243 |
| Sunday | 514 | 23.7 | 91.0 | 0.0245 |

- Tests/day: mean=686, min=29, max=1,145
- IPs/day: mean=321

### May 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (14.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,287 tests); quietest: 02:00 (13)
- Median RTT: best at 05:00 (16.3 ms), worst at 22:00 (30.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,469 | 25.4 | 48.4 | 0.0407 |
| Tuesday | 4,355 | 25.7 | 48.3 | 0.0389 |
| Wednesday | 3,715 | 25.7 | 49.0 | 0.0369 |
| Thursday | 3,699 | 25.6 | 50.3 | 0.0384 |
| Friday | 4,037 | 25.9 | 49.4 | 0.0381 |
| Saturday | 704 | 23.9 | 86.7 | 0.0236 |
| Sunday | 613 | 23.7 | 86.9 | 0.0240 |

- Tests/day: mean=554, min=2, max=1,158
- IPs/day: mean=261

### June 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (18.2 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,204 tests); quietest: 02:00 (6)
- Median RTT: best at 20:00 (17.9 ms), worst at 01:00 (36.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,203 | 28.1 | 49.7 | 0.0410 |
| Tuesday | 3,848 | 27.4 | 49.1 | 0.0374 |
| Wednesday | 3,367 | 27.6 | 49.8 | 0.0392 |
| Thursday | 2,456 | 27.6 | 49.1 | 0.0369 |
| Friday | 2,988 | 27.1 | 51.3 | 0.0396 |
| Saturday | 369 | 26.5 | 79.7 | 0.0382 |
| Sunday | 371 | 26.0 | 83.2 | 0.0304 |

- Tests/day: mean=503, min=1, max=1,019
- IPs/day: mean=256

### July 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **27.4 ms** between the best hour (01:00, 13.9 ms) and the worst (04:00, 41.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,315 tests); quietest: 04:00 (2)
- Median RTT: best at 01:00 (13.9 ms), worst at 04:00 (41.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,677 | 27.1 | 50.1 | 0.0273 |
| Tuesday | 1,704 | 27.1 | 49.9 | 0.0287 |
| Wednesday | 2,117 | 27.2 | 49.9 | 0.0313 |
| Thursday | 1,855 | 26.2 | 52.7 | 0.0283 |
| Friday | 1,732 | 26.7 | 52.6 | 0.0309 |
| Saturday | 310 | 27.2 | 49.1 | 0.0254 |
| Sunday | 287 | 27.1 | 64.4 | 0.0308 |

- Tests/day: mean=248, min=5, max=700
- IPs/day: mean=121

### August 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **22.1 ms** between the best hour (03:00, 9.5 ms) and the worst (04:00, 31.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (3,103 tests); quietest: 02:00 (6)
- Median RTT: best at 03:00 (9.5 ms), worst at 04:00 (31.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,966 | 27.2 | 49.7 | 0.0318 |
| Tuesday | 2,058 | 26.9 | 49.3 | 0.0263 |
| Wednesday | 2,089 | 27.4 | 49.1 | 0.0307 |
| Thursday | 2,137 | 27.0 | 49.9 | 0.0302 |
| Friday | 2,101 | 27.3 | 49.9 | 0.0307 |
| Saturday | 507 | 26.9 | 48.6 | 0.0229 |
| Sunday | 495 | 26.8 | 48.7 | 0.0216 |

- Tests/day: mean=317, min=4, max=802
- IPs/day: mean=166

### September 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

There is a pronounced diurnal RTT swing of **20.9 ms** between the best hour (23:00, 11.1 ms) and the worst (01:00, 32.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,373 tests); quietest: 05:00 (12)
- Median RTT: best at 23:00 (11.1 ms), worst at 01:00 (32.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,887 | 28.7 | 46.7 | 0.0388 |
| Tuesday | 4,755 | 28.6 | 46.0 | 0.0386 |
| Wednesday | 4,983 | 28.8 | 45.4 | 0.0407 |
| Thursday | 3,667 | 28.4 | 46.8 | 0.0355 |
| Friday | 3,459 | 28.5 | 46.7 | 0.0365 |
| Saturday | 469 | 28.7 | 42.4 | 0.0287 |
| Sunday | 441 | 28.6 | 42.1 | 0.0352 |

- Tests/day: mean=619, min=1, max=1,059
- IPs/day: mean=294

### October 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (12.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,277 tests); quietest: 23:00 (6)
- Median RTT: best at 20:00 (18.4 ms), worst at 01:00 (31.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,507 | 27.9 | 44.9 | 0.0392 |
| Tuesday | 4,071 | 28.5 | 42.0 | 0.0407 |
| Wednesday | 4,077 | 28.2 | 45.9 | 0.0409 |
| Thursday | 4,845 | 28.1 | 44.9 | 0.0406 |
| Friday | 4,612 | 28.3 | 45.5 | 0.0398 |
| Saturday | 549 | 29.3 | 46.6 | 0.0369 |
| Sunday | 454 | 28.4 | 41.9 | 0.0366 |

- Tests/day: mean=567, min=3, max=1,200
- IPs/day: mean=259

### November 2026

_Day-of-week and hour-of-day are in local time (Europe/Sarajevo)._

RTT variation across the day is modest (11.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (4,002 tests); quietest: 23:00 (13)
- Median RTT: best at 01:00 (19.4 ms), worst at 04:00 (31.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,875 | 28.5 | 45.1 | 0.0416 |
| Tuesday | 4,003 | 28.1 | 45.1 | 0.0398 |
| Wednesday | 3,294 | 27.2 | 42.7 | 0.0365 |
| Thursday | 3,986 | 28.1 | 43.9 | 0.0368 |
| Friday | 3,800 | 28.1 | 44.7 | 0.0372 |
| Saturday | 534 | 26.9 | 42.4 | 0.0354 |
| Sunday | 667 | 26.7 | 38.9 | 0.0340 |

- Tests/day: mean=622, min=1, max=1,091
- IPs/day: mean=285

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 58.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 64.1% | 13,139 |
| lju01 | 18.1% | 1,130 |
| tgd01 | 52.9% | 5,723 |

The median detour ratio $\rho = 2.17$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.53$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.53, median=2.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.30 | 1.30 | 13,139 |
| lju01 | 6.44 | 8.06 | 1,130 |
| tgd01 | 5.79 | 4.86 | 5,723 |

Path stability is high: 90.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,290
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 8,063 / 19,992 measurements have a reverse traceroute (40.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.0

### February 2025

Reachability is low at 57.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 57.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 59.6% | 58,955 |
| lju01 | 17.2% | 1,468 |
| tgd01 | 54.5% | 28,899 |

The median detour ratio $\rho = 2.18$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.53$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.53, median=2.18
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.40 | 1.29 | 58,955 |
| lju01 | 5.81 | 7.43 | 1,468 |
| tgd01 | 5.73 | 4.86 | 28,899 |

Path stability is high: 91.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7,948
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 91.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 26,511 / 89,322 measurements have a reverse traceroute (29.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.0

### March 2025

Reachability is low at 58.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 58.5% | 96,770 |
| tgd01 | 59.3% | 47,315 |

The median detour ratio $\rho = 2.17$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.46$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.46, median=2.17
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.47 | 1.26 | 96,770 |
| tgd01 | 5.49 | 4.86 | 47,315 |

Path stability is high: 92.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 10,861
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 92.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 31,693 / 144,085 measurements have a reverse traceroute (22.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.0

### April 2025

Reachability is low at 57.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 57.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 57.9% | 54,534 |
| tgd01 | 56.1% | 30,457 |

The median detour ratio $\rho = 2.42$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.75$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.75, median=2.42
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.57 | 1.21 | 54,534 |
| tgd01 | 5.88 | 4.86 | 30,457 |

Path stability is high: 92.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 8,036
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17,479 / 84,991 measurements have a reverse traceroute (20.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.8

### May 2025

Reachability is low at 60.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 142 |
| ams11 | 100.0% | 35 |
| ams54825 | 0.0% | 145 |
| beg01 | 61.4% | 55,912 |
| lhr04 | 0.0% | 29 |
| lhr07 | 0.0% | 33 |
| tgd01 | 58.4% | 30,214 |

The median detour ratio $\rho = 2.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.23$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.23, median=2.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 10.91 | 11.32 | 142 |
| ams11 | 3.46 | 3.00 | 35 |
| ams54825 | 1260.27 | 1475.40 | 145 |
| beg01 | 2.98 | 1.28 | 55,912 |
| lhr04 | 1.00 | 1.00 | 29 |
| lhr07 | 2.51 | 3.77 | 33 |
| tgd01 | 6.21 | 4.86 | 30,214 |

Path stability is high: 88.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7,815
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 88.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 13,153 / 86,510 measurements have a reverse traceroute (15.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.0

### June 2025

Reachability is low at 60.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 610 |
| ams11 | 100.0% | 106 |
| ams54825 | 40.9% | 651 |
| beg01 | 62.2% | 52,701 |
| lhr04 | 0.0% | 6 |
| lhr07 | 0.0% | 12 |
| tgd01 | 57.1% | 29,307 |

The median detour ratio $\rho = 2.64$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 10.33$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=10.33, median=2.64
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 3.95 | 3.00 | 610 |
| ams11 | 9.09 | 1.23 | 106 |
| ams54825 | 873.69 | 260.59 | 651 |
| beg01 | 2.78 | 1.45 | 52,701 |
| lhr04 | 1.00 | 1.00 | 6 |
| lhr07 | 1.00 | 1.00 | 12 |
| tgd01 | 4.88 | 4.33 | 29,307 |

Path stability is high: 92.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 7,394
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 17,696 / 83,393 measurements have a reverse traceroute (21.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 2.9

### July 2025

Reachability is low at 59.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 60.4% | 21,313 |
| sof01 | 100.0% | 9 |
| sof02 | 100.0% | 26 |
| tgd01 | 57.5% | 11,648 |

The median detour ratio $\rho = 2.53$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.72, median=2.53
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.79 | 1.44 | 21,313 |
| sof01 | 4.33 | 4.23 | 9 |
| sof02 | 4.31 | 4.16 | 26 |
| tgd01 | 5.43 | 5.15 | 11,648 |

Path stability is high: 95.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,091
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 7,340 / 32,996 measurements have a reverse traceroute (22.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.9

### August 2025

Reachability is low at 59.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 59.7% | 10,531 |
| mil06 | 0.0% | 1 |
| tgd01 | 59.8% | 5,700 |

The median detour ratio $\rho = 2.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.45, median=2.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.79 | 1.59 | 10,531 |
| mil06 | 1.03 | 1.03 | 1 |
| tgd01 | 4.69 | 4.31 | 5,700 |

Path stability is high: 90.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,685
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3,642 / 16,232 measurements have a reverse traceroute (22.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.9

### September 2025

Reachability is low at 58.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 59.1% | 16,727 |
| tgd01 | 57.6% | 10,604 |

The median detour ratio $\rho = 2.44$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 3.87$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.87, median=2.44
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.71 | 1.58 | 16,727 |
| tgd01 | 5.71 | 5.12 | 10,604 |

Path stability is high: 90.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,949
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 90.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,917 / 27,331 measurements have a reverse traceroute (21.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.0

### October 2025

Reachability is low at 59.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 59.3% | 17,280 |
| iad02 | 100.0% | 23 |
| iad03 | 100.0% | 25 |
| iad04 | 100.0% | 14 |
| lga04 | 100.0% | 22 |
| lga05 | 100.0% | 18 |
| lga06 | 100.0% | 12 |
| lga08 | 100.0% | 18 |
| tgd01 | 58.4% | 11,501 |

The median detour ratio $\rho = 2.79$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.79, median=2.79
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.76 | 1.49 | 17,280 |
| iad02 | 1.54 | 1.53 | 23 |
| iad03 | 1.30 | 1.31 | 25 |
| iad04 | 1.43 | 1.43 | 14 |
| lga04 | 10.03 | 10.03 | 22 |
| lga05 | 45.58 | 45.77 | 18 |
| lga06 | 7.79 | 7.79 | 12 |
| lga08 | 10.09 | 10.09 | 18 |
| tgd01 | 5.25 | 4.58 | 11,501 |

Path stability is high: 85.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,116
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 85.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,736 / 28,913 measurements have a reverse traceroute (19.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 3.1

### November 2025

Reachability is low at 59.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 59.7% | 14,176 |
| tgd01 | 58.6% | 8,978 |

The median detour ratio $\rho = 3.61$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.93, median=3.61
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.91 | 1.52 | 14,176 |
| tgd01 | 5.55 | 5.45 | 8,978 |

Path stability is high: 89.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,386
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 89.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,997 / 23,154 measurements have a reverse traceroute (21.6%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.1

### December 2025

Reachability is low at 58.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 60.8% | 15,257 |
| fra04 | 100.0% | 4 |
| fra174 | 100.0% | 2 |
| fra396982 | 100.0% | 1 |
| tgd01 | 54.9% | 9,597 |
| zrh02 | 100.0% | 4 |

The median detour ratio $\rho = 2.78$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.77, median=2.78
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.62 | 1.48 | 15,257 |
| fra04 | 2.06 | 1.93 | 4 |
| fra174 | 13.73 | 13.73 | 2 |
| fra396982 | 3.02 | 3.02 | 1 |
| tgd01 | 5.58 | 5.63 | 9,597 |
| zrh02 | 32.88 | 2.96 | 4 |

Path stability is high: 86.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,503
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 86.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 5,176 / 24,865 measurements have a reverse traceroute (20.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 3.0

### January 2026

Reachability is low at 62.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 63.6% | 11,331 |
| tgd01 | 60.0% | 6,449 |

The median detour ratio $\rho = 2.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.40, median=2.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.47 | 1.46 | 11,331 |
| tgd01 | 5.03 | 4.85 | 6,449 |

Path stability is high: 87.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,789
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 87.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,712 / 17,780 measurements have a reverse traceroute (15.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 3.0

### February 2026

Reachability is low at 61.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 61.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 63.7% | 16,095 |
| tgd01 | 58.1% | 9,416 |

The median detour ratio $\rho = 2.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.27, median=2.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.41 | 1.50 | 16,095 |
| tgd01 | 4.73 | 4.57 | 9,416 |

Path stability is high: 86.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,585
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 86.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 25,511 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 62.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 64.3% | 16,037 |
| tgd01 | 60.3% | 8,815 |

The median detour ratio $\rho = 2.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.14, median=2.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.23 | 1.43 | 16,037 |
| tgd01 | 4.78 | 4.57 | 8,815 |

Path stability is high: 88.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,776
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 88.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 746 / 24,852 measurements have a reverse traceroute (3.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.0

### April 2026

Reachability is low at 60.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 63.2% | 13,209 |
| ber02 | 100.0% | 48 |
| ham02 | 100.0% | 2 |
| tgd01 | 55.5% | 8,006 |

The median detour ratio $\rho = 2.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 4.20$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.20, median=2.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.54 | 1.46 | 13,209 |
| ber02 | 312.40 | 303.84 | 48 |
| ham02 | 25.89 | 25.89 | 2 |
| tgd01 | 5.09 | 5.04 | 8,006 |

Path stability is high: 87.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,265
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 87.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,488 / 21,265 measurements have a reverse traceroute (21.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 3.1

### May 2026

Reachability is low at 60.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 61.3% | 13,058 |
| ber02 | 100.0% | 239 |
| ham02 | 100.0% | 12 |
| tgd01 | 58.9% | 8,283 |

The median detour ratio $\rho = 4.24$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.19$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.19, median=4.24
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 4.38 | 1.56 | 13,058 |
| ber02 | 157.05 | 127.45 | 239 |
| ham02 | 14.38 | 8.62 | 12 |
| tgd01 | 7.29 | 5.78 | 8,283 |

Path stability is high: 86.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,228
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 86.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,317 / 21,592 measurements have a reverse traceroute (20.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.7

### June 2026

Reachability is low at 62.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 66.0% | 10,674 |
| tgd01 | 56.3% | 6,928 |

The median detour ratio $\rho = 4.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 7.04$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.04, median=4.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 5.87 | 1.55 | 10,674 |
| tgd01 | 8.85 | 5.99 | 6,928 |

Path stability is high: 89.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,665
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 89.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4,827 / 17,602 measurements have a reverse traceroute (27.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.6

### July 2026

Reachability is low at 66.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 66.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 67.7% | 6,676 |
| fog202870 | 76.5% | 17 |
| tgd01 | 62.1% | 2,989 |

The median detour ratio $\rho = 4.19$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 6.32$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.32, median=4.19
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 5.63 | 1.55 | 6,676 |
| fog202870 | 13.49 | 5.15 | 17 |
| tgd01 | 7.82 | 5.71 | 2,989 |

Path stability is high: 92.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,047
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 92.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,938 / 9,682 measurements have a reverse traceroute (30.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.9, reverse: 3.2

### August 2026

Reachability stands at 92.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 94.5% | 8,181 |
| fog202870 | 47.9% | 71 |
| tgd01 | 88.6% | 4,101 |

The median detour ratio $\rho = 4.52$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.20, median=4.52
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 4.17 | 3.41 | 8,181 |
| fog202870 | 4.86 | 4.26 | 71 |
| tgd01 | 7.26 | 4.88 | 4,101 |

Path stability is high: 95.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,311
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6,315 / 12,353 measurements have a reverse traceroute (51.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.2

### September 2026

Reachability stands at 76.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 76.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 78.6% | 12,978 |
| fog202870 | 49.3% | 146 |
| tgd01 | 73.0% | 8,536 |
| uln10076 | 100.0% | 1 |

The median detour ratio $\rho = 4.35$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.63, median=4.35
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 3.51 | 2.27 | 12,978 |
| fog202870 | 4.53 | 4.23 | 146 |
| tgd01 | 8.87 | 5.87 | 8,536 |
| uln10076 | 2.04 | 2.04 | 1 |

Path stability is high: 85.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,283
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 85.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 10,156 / 21,661 measurements have a reverse traceroute (46.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.1

### October 2026

Reachability is low at 60.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 62.4% | 13,486 |
| dfw08 | 40.0% | 5 |
| dfw15830 | 100.0% | 1 |
| fog202870 | 38.3% | 141 |
| mia02 | 100.0% | 1 |
| mia04 | 100.0% | 2 |
| mia05 | 100.0% | 4 |
| sin396982 | 0.0% | 1 |
| tgd01 | 58.9% | 8,474 |

The median detour ratio $\rho = 2.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.09$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.09, median=2.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 2.65 | 1.29 | 13,486 |
| dfw08 | 1.12 | 1.12 | 5 |
| dfw15830 | 3.36 | 3.36 | 1 |
| fog202870 | 4.52 | 4.23 | 141 |
| mia02 | 1.14 | 1.14 | 1 |
| mia04 | 1.14 | 1.14 | 2 |
| mia05 | 1.25 | 1.25 | 4 |
| sin396982 | 1251.25 | 1251.25 | 1 |
| tgd01 | 8.85 | 5.70 | 8,474 |

Path stability is high: 87.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,289
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 87.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 10,506 / 22,115 measurements have a reverse traceroute (47.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.1

### November 2026

Reachability stands at 91.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 91.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| beg01 | 92.8% | 13,110 |
| dfw02 | 33.3% | 3 |
| dfw03 | 100.0% | 2 |
| dfw08 | 75.0% | 4 |
| dfw13 | 0.0% | 1 |
| dfw15830 | 0.0% | 1 |
| dfw396982 | 100.0% | 3 |
| fog202870 | 35.7% | 112 |
| mia04 | 100.0% | 1 |
| mia05 | 100.0% | 1 |
| nuq03 | 0.0% | 2 |
| nuq08 | 0.0% | 1 |
| oma03 | 0.0% | 1 |
| slc396982 | 100.0% | 1 |
| sof01 | 100.0% | 1 |
| tgd01 | 89.0% | 7,915 |

The median detour ratio $\rho = 2.75$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.7$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 5.38$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.38, median=2.75
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| beg01 | 3.08 | 1.51 | 13,110 |
| dfw02 | 1.03 | 1.02 | 3 |
| dfw03 | 1.03 | 1.03 | 2 |
| dfw08 | 1.09 | 1.09 | 4 |
| dfw13 | 1.00 | 1.00 | 1 |
| dfw15830 | 1.11 | 1.11 | 1 |
| dfw396982 | 1.13 | 1.15 | 3 |
| fog202870 | 4.41 | 3.61 | 112 |
| mia04 | 1.14 | 1.14 | 1 |
| mia05 | 1.16 | 1.16 | 1 |
| nuq03 | 1.15 | 1.15 | 2 |
| nuq08 | 1.04 | 1.04 | 1 |
| oma03 | 1.00 | 1.00 | 1 |
| slc396982 | 1.01 | 1.01 | 1 |
| sof01 | 1.10 | 1.10 | 1 |
| tgd01 | 9.20 | 6.05 | 7,915 |

Path stability is high: 94.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,256
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 10,342 / 21,159 measurements have a reverse traceroute (48.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.3, reverse: 3.2

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS13004**, adding a mean of **6.3 ms** per traceroute (30.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 6.3 | 0.6 | 30.7% | 13,139 |
| [AS8400](https://asrank.caida.org/asns/8400) | 7.1 | 7.1 | 69.5% | 8,681 |
| [AS25144](https://asrank.caida.org/asns/25144) | 22.9 | 1.9 | 178.1% | 7,319 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.4 | 14.9 | 54.9% | 7,084 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.5 | 5.8 | 26.3% | 5,723 |
| [AS9146](https://asrank.caida.org/asns/9146) | 12.2 | 1.5 | 42.3% | 2,319 |
| [AS31042](https://asrank.caida.org/asns/31042) | 7.5 | 2.2 | 37.0% | 2,206 |
| [AS6939](https://asrank.caida.org/asns/6939) | 6.0 | 6.0 | 16.1% | 1,204 |
| [AS198644](https://asrank.caida.org/asns/198644) | 5.8 | 1.1 | 22.3% | 1,130 |
| [AS42560](https://asrank.caida.org/asns/42560) | 12.1 | 7.7 | 62.1% | 1,003 |

By country, **RS** contributes the most to RTT with a mean of 5.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| RS | 5.0 | 1.2 | 34,150 |
| HR | 3.6 | 1.3 | 29,212 |
| BA | 8.5 | 0.4 | 26,188 |
| ME | 3.3 | 2.8 | 11,446 |
| SI | 4.5 | 0.4 | 5,334 |
| CH | 5.2 | 0.6 | 2,154 |
| CZ | 3.2 | 4.3 | 2,002 |
| AT | 2.8 | 0.5 | 825 |

### February 2025

The single largest RTT contributor is **AS13004**, adding a mean of **6.8 ms** per traceroute (31.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 6.8 | 0.6 | 31.5% | 58,882 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.7 | 16.0 | 55.1% | 35,396 |
| [AS8400](https://asrank.caida.org/asns/8400) | 6.4 | 6.9 | 64.4% | 34,442 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.5 | 5.8 | 25.7% | 28,868 |
| [AS25144](https://asrank.caida.org/asns/25144) | 25.9 | 1.8 | 236.0% | 27,931 |
| [AS9146](https://asrank.caida.org/asns/9146) | 5.1 | 1.2 | 17.0% | 12,247 |
| [AS31042](https://asrank.caida.org/asns/31042) | 6.9 | 2.7 | 38.0% | 11,427 |
| [AS25248](https://asrank.caida.org/asns/25248) | 16.2 | 15.7 | 44.2% | 6,566 |
| [AS6939](https://asrank.caida.org/asns/6939) | 6.2 | 6.0 | 16.7% | 6,563 |
| [AS20875](https://asrank.caida.org/asns/20875) | 8.9 | 0.0 | 30.5% | 5,538 |

By country, **HR** contributes the most to RTT with a mean of 3.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.6 | 1.2 | 147,792 |
| RS | 5.3 | 1.1 | 146,940 |
| BA | 8.4 | 0.3 | 114,982 |
| ME | 3.2 | 2.9 | 57,738 |
| CZ | 3.3 | 4.6 | 10,855 |
| SI | 4.8 | 0.5 | 7,021 |
| CH | 4.9 | 0.6 | 2,387 |
| AT | 2.3 | 0.0 | 1,267 |

### March 2025

The single largest RTT contributor is **AS13004**, adding a mean of **6.9 ms** per traceroute (29.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 6.9 | 0.6 | 29.5% | 96,568 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.3 | 14.7 | 52.7% | 59,466 |
| [AS8400](https://asrank.caida.org/asns/8400) | 6.7 | 7.0 | 65.8% | 55,405 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.6 | 5.9 | 25.9% | 47,291 |
| [AS25144](https://asrank.caida.org/asns/25144) | 11.1 | 1.8 | 99.0% | 45,468 |
| [AS9146](https://asrank.caida.org/asns/9146) | 4.4 | 1.0 | 14.0% | 17,020 |
| [AS31042](https://asrank.caida.org/asns/31042) | 8.7 | 6.4 | 41.3% | 15,917 |
| [AS20875](https://asrank.caida.org/asns/20875) | 9.0 | 0.0 | 32.3% | 14,680 |
| [AS6939](https://asrank.caida.org/asns/6939) | 5.9 | 6.0 | 16.1% | 12,199 |
| [AS42656](https://asrank.caida.org/asns/42656) | 16.2 | 15.7 | 44.4% | 10,491 |

By country, **HR** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.4 | 1.1 | 253,141 |
| RS | 5.6 | 1.0 | 238,916 |
| BA | 4.8 | 0.0 | 184,236 |
| ME | 3.3 | 3.0 | 94,586 |
| CZ | 3.1 | 4.4 | 20,396 |
| RO | 1.1 | 0.0 | 384 |
| AT | 6.1 | 5.8 | 333 |
| HU | 4.4 | 4.6 | 192 |

### April 2025

The single largest RTT contributor is **AS13004**, adding a mean of **7.6 ms** per traceroute (31.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 7.6 | 0.6 | 31.5% | 54,380 |
| [AS5391](https://asrank.caida.org/asns/5391) | 13.9 | 15.1 | 52.7% | 37,158 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.5 | 5.9 | 26.1% | 30,425 |
| [AS8400](https://asrank.caida.org/asns/8400) | 7.0 | 5.1 | 111.1% | 28,470 |
| [AS25144](https://asrank.caida.org/asns/25144) | 11.4 | 2.1 | 134.5% | 24,282 |
| [AS9146](https://asrank.caida.org/asns/9146) | 6.5 | 1.2 | 20.7% | 12,190 |
| [AS31042](https://asrank.caida.org/asns/31042) | 8.2 | 5.0 | 37.8% | 9,321 |
| [AS20875](https://asrank.caida.org/asns/20875) | 10.1 | 0.0 | 36.1% | 7,687 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.1 | 7.6 | 17.9% | 7,205 |
| [AS42560](https://asrank.caida.org/asns/42560) | 10.4 | 6.5 | 48.9% | 4,173 |

By country, **HR** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.4 | 1.2 | 155,902 |
| RS | 6.0 | 1.3 | 132,308 |
| BA | 5.2 | 0.0 | 96,239 |
| ME | 3.3 | 3.0 | 60,859 |
| CZ | 3.0 | 2.2 | 12,883 |
| AT | 4.0 | 3.7 | 3,578 |
| BG | 3.6 | 3.5 | 855 |
| HU | 4.4 | 4.2 | 178 |

### May 2025

The single largest RTT contributor is **AS13004**, adding a mean of **7.5 ms** per traceroute (33.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 7.5 | 0.6 | 33.9% | 55,772 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.2 | 15.1 | 53.8% | 37,237 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.4 | 5.8 | 25.4% | 30,178 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.3 | 4.8 | 64.2% | 29,669 |
| [AS25144](https://asrank.caida.org/asns/25144) | 10.0 | 2.1 | 111.4% | 25,267 |
| [AS9146](https://asrank.caida.org/asns/9146) | 5.2 | 1.4 | 16.9% | 12,242 |
| [AS20875](https://asrank.caida.org/asns/20875) | 9.3 | 0.0 | 33.7% | 9,662 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.4 | 7.7 | 19.2% | 7,620 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.6 | 2.8 | 35.0% | 5,613 |
| [AS31042](https://asrank.caida.org/asns/31042) | 7.6 | 5.8 | 38.0% | 4,389 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 1.3 | 156,269 |
| RS | 5.4 | 1.2 | 143,931 |
| BA | 5.0 | 0.0 | 92,357 |
| ME | 3.2 | 2.8 | 60,356 |
| CZ | 4.0 | 2.3 | 14,244 |
| AT | 863.1 | 2.3 | 8,447 |
| BG | 3.7 | 3.2 | 2,476 |
| NL | 0.3 | 0.0 | 933 |

### June 2025

The single largest RTT contributor is **AS13004**, adding a mean of **7.6 ms** per traceroute (33.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 7.6 | 0.5 | 33.1% | 52,637 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.1 | 15.1 | 54.0% | 35,344 |
| [AS8400](https://asrank.caida.org/asns/8400) | 4.8 | 4.6 | 60.0% | 29,400 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.3 | 5.8 | 25.1% | 29,288 |
| [AS25144](https://asrank.caida.org/asns/25144) | 6.1 | 2.1 | 46.8% | 25,903 |
| [AS9146](https://asrank.caida.org/asns/9146) | 7.3 | 0.2 | 21.0% | 11,039 |
| [AS21215](https://asrank.caida.org/asns/21215) | 4.8 | 3.1 | 28.2% | 8,654 |
| [AS20875](https://asrank.caida.org/asns/20875) | 11.9 | 0.0 | 43.4% | 7,785 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.6 | 7.7 | 19.7% | 6,593 |
| [AS42560](https://asrank.caida.org/asns/42560) | 9.7 | 0.5 | 54.4% | 4,610 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 1.5 | 149,007 |
| RS | 5.1 | 1.2 | 135,871 |
| BA | 4.1 | 0.0 | 95,299 |
| ME | 3.1 | 2.8 | 58,580 |
| CZ | 5.8 | 1.8 | 11,426 |
| NL | 4.3 | 0.0 | 3,529 |
| AT | 11441.8 | 5.7 | 1,354 |
| SI | 4.8 | 5.9 | 624 |

### July 2025

The single largest RTT contributor is **AS13004**, adding a mean of **7.9 ms** per traceroute (34.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 7.9 | 0.6 | 34.0% | 21,281 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.1 | 14.9 | 54.7% | 14,598 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.4 | 5.8 | 26.3% | 11,624 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.3 | 4.8 | 68.9% | 10,381 |
| [AS25144](https://asrank.caida.org/asns/25144) | 3.1 | 1.8 | 26.7% | 10,308 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.2 | 3.2 | 30.9% | 4,228 |
| [AS9146](https://asrank.caida.org/asns/9146) | 3.5 | 1.0 | 11.2% | 4,205 |
| [AS60064](https://asrank.caida.org/asns/60064) | 16.6 | 15.9 | 47.1% | 3,605 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.4 | 7.7 | 20.4% | 3,388 |
| [AS20875](https://asrank.caida.org/asns/20875) | 13.2 | 0.0 | 48.0% | 2,876 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 1.5 | 62,012 |
| RS | 5.6 | 1.5 | 53,996 |
| BA | 3.2 | 0.0 | 38,356 |
| ME | 3.2 | 2.9 | 23,248 |
| CZ | 24.5 | 1.6 | 5,773 |
| AT | 9013.6 | 5.9 | 888 |
| SI | 4.8 | 6.1 | 289 |
| HU | 1.5 | 1.1 | 179 |

### August 2025

The single largest RTT contributor is **AS13004**, adding a mean of **8.1 ms** per traceroute (35.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 8.1 | 0.6 | 35.0% | 10,493 |
| [AS5391](https://asrank.caida.org/asns/5391) | 13.9 | 14.4 | 53.6% | 7,317 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.1 | 5.5 | 24.9% | 5,696 |
| [AS8400](https://asrank.caida.org/asns/8400) | 4.8 | 4.6 | 62.8% | 4,882 |
| [AS25144](https://asrank.caida.org/asns/25144) | 3.6 | 2.6 | 32.0% | 4,707 |
| [AS9146](https://asrank.caida.org/asns/9146) | 4.7 | 0.8 | 15.7% | 2,407 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.6 | 7.0 | 33.3% | 2,322 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.1 | 7.6 | 19.6% | 1,629 |
| [AS8447](https://asrank.caida.org/asns/8447) | 16.9 | 16.0 | 46.1% | 1,377 |
| [AS20875](https://asrank.caida.org/asns/20875) | 8.7 | 0.0 | 31.2% | 1,365 |

By country, **HR** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.4 | 1.5 | 31,444 |
| RS | 5.8 | 1.5 | 25,534 |
| BA | 2.7 | 0.0 | 19,841 |
| ME | 3.1 | 2.5 | 11,395 |
| CZ | 3.1 | 4.0 | 2,441 |
| AT | 5.0 | 5.1 | 420 |
| DE | 1.9 | 1.4 | 191 |
| SI | 4.4 | 5.8 | 135 |

### September 2025

The single largest RTT contributor is **AS13004**, adding a mean of **7.4 ms** per traceroute (31.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 7.4 | 0.5 | 31.9% | 16,695 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.0 | 14.7 | 52.8% | 13,067 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.5 | 5.7 | 25.6% | 10,595 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.1 | 5.0 | 61.0% | 8,669 |
| [AS25144](https://asrank.caida.org/asns/25144) | 3.9 | 1.8 | 31.4% | 7,436 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.2 | 3.1 | 28.9% | 3,815 |
| [AS9146](https://asrank.caida.org/asns/9146) | 16.0 | 0.8 | 32.4% | 3,633 |
| [AS20875](https://asrank.caida.org/asns/20875) | 14.2 | 0.0 | 50.8% | 2,782 |
| [AS8447](https://asrank.caida.org/asns/8447) | 17.3 | 16.1 | 45.3% | 2,550 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.0 | 7.6 | 18.8% | 2,485 |

By country, **HR** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.4 | 1.4 | 55,488 |
| RS | 5.4 | 1.4 | 42,293 |
| BA | 4.7 | 0.0 | 31,834 |
| ME | 3.2 | 2.6 | 21,284 |
| CZ | 3.1 | 3.5 | 3,490 |
| SI | 8.8 | 6.9 | 290 |
| AT | 5.9 | 5.8 | 287 |
| NL | 1.1 | 0.3 | 262 |

### October 2025

The single largest RTT contributor is **AS13004**, adding a mean of **5.1 ms** per traceroute (24.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 5.1 | 0.5 | 24.7% | 17,233 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.0 | 15.2 | 52.9% | 14,166 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.3 | 5.7 | 24.9% | 11,497 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.4 | 4.8 | 71.6% | 8,951 |
| [AS25144](https://asrank.caida.org/asns/25144) | 7.4 | 2.1 | 64.3% | 7,935 |
| [AS8447](https://asrank.caida.org/asns/8447) | 19.5 | 19.4 | 56.3% | 4,050 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.0 | 2.9 | 27.2% | 4,036 |
| [AS9146](https://asrank.caida.org/asns/9146) | 10.5 | 0.1 | 24.3% | 3,679 |
| [AS20875](https://asrank.caida.org/asns/20875) | 11.7 | 0.0 | 41.6% | 3,226 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.2 | 7.6 | 19.6% | 2,745 |

By country, **HR** contributes the most to RTT with a mean of 3.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.4 | 1.5 | 60,625 |
| RS | 5.3 | 1.0 | 44,654 |
| BA | 4.7 | 0.0 | 34,941 |
| ME | 3.2 | 2.8 | 22,997 |
| CZ | 3.2 | 3.5 | 3,869 |
| US | 1.6 | 0.1 | 1,043 |
| AT | 6.5 | 6.1 | 458 |
| DE | 1.9 | 0.5 | 321 |

### November 2025

The single largest RTT contributor is **AS13004**, adding a mean of **1.5 ms** per traceroute (13.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 1.5 | 0.5 | 13.0% | 14,123 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.0 | 14.6 | 52.2% | 11,435 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.4 | 5.7 | 25.2% | 8,971 |
| [AS8400](https://asrank.caida.org/asns/8400) | 4.8 | 4.8 | 57.4% | 6,948 |
| [AS25144](https://asrank.caida.org/asns/25144) | 9.5 | 2.9 | 60.8% | 5,999 |
| [AS31229](https://asrank.caida.org/asns/31229) | 21.2 | 22.6 | 64.5% | 5,692 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.0 | 2.9 | 27.9% | 3,347 |
| [AS9146](https://asrank.caida.org/asns/9146) | 11.4 | 0.9 | 24.1% | 3,283 |
| [AS20875](https://asrank.caida.org/asns/20875) | 10.5 | 0.0 | 38.0% | 2,527 |
| [AS6939](https://asrank.caida.org/asns/6939) | 7.9 | 7.7 | 22.4% | 2,506 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 1.5 | 48,455 |
| RS | 4.9 | 1.0 | 39,521 |
| BA | 5.1 | 0.0 | 27,364 |
| ME | 3.2 | 3.3 | 17,934 |
| CZ | 3.1 | 3.6 | 2,682 |
| SI | 6.9 | 6.1 | 456 |
| AT | 4.8 | 3.1 | 372 |
| SK | 8.6 | 8.1 | 296 |

### December 2025

The single largest RTT contributor is **AS13004**, adding a mean of **1.7 ms** per traceroute (12.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 1.7 | 0.5 | 12.5% | 15,209 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.5 | 16.7 | 54.6% | 12,026 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.3 | 5.7 | 24.6% | 9,591 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.5 | 5.7 | 60.8% | 7,032 |
| [AS25144](https://asrank.caida.org/asns/25144) | 4.4 | 2.3 | 36.7% | 5,936 |
| [AS31229](https://asrank.caida.org/asns/31229) | 22.0 | 22.8 | 67.0% | 4,560 |
| [AS9146](https://asrank.caida.org/asns/9146) | 7.8 | 1.3 | 21.1% | 4,449 |
| [AS21215](https://asrank.caida.org/asns/21215) | 4.4 | 2.5 | 27.2% | 3,468 |
| [AS6939](https://asrank.caida.org/asns/6939) | 10.0 | 7.8 | 30.8% | 2,312 |
| [AS20875](https://asrank.caida.org/asns/20875) | 14.0 | 0.0 | 46.8% | 2,024 |

By country, **HR** contributes the most to RTT with a mean of 4.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 4.1 | 2.1 | 42,410 |
| RS | 5.4 | 1.0 | 39,790 |
| BA | 3.8 | 0.0 | 28,568 |
| ME | 3.2 | 3.8 | 19,123 |
| AL | 1.5 | 0.9 | 7,270 |
| CZ | 3.9 | 5.5 | 1,405 |
| SK | 8.7 | 8.1 | 751 |
| AT | 6.2 | 5.8 | 713 |

### January 2026

The single largest RTT contributor is **AS13004**, adding a mean of **2.6 ms** per traceroute (14.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 2.6 | 0.5 | 14.2% | 11,286 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.1 | 15.7 | 53.4% | 7,963 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.3 | 5.7 | 24.6% | 6,445 |
| [AS8400](https://asrank.caida.org/asns/8400) | 4.9 | 5.1 | 60.0% | 4,522 |
| [AS25144](https://asrank.caida.org/asns/25144) | 4.7 | 2.1 | 39.3% | 3,919 |
| [AS9146](https://asrank.caida.org/asns/9146) | 7.2 | 1.5 | 22.1% | 3,879 |
| [AS21215](https://asrank.caida.org/asns/21215) | 4.9 | 2.9 | 28.8% | 2,392 |
| [AS20875](https://asrank.caida.org/asns/20875) | 12.6 | 0.0 | 45.4% | 2,065 |
| [AS20804](https://asrank.caida.org/asns/20804) | 24.5 | 24.0 | 78.7% | 1,621 |
| [AS51265](https://asrank.caida.org/asns/51265) | 24.6 | 24.0 | 75.7% | 1,253 |

By country, **HR** contributes the most to RTT with a mean of 3.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.6 | 1.3 | 32,180 |
| RS | 5.9 | 1.3 | 28,618 |
| BA | 4.3 | 0.0 | 20,268 |
| ME | 3.2 | 3.5 | 12,871 |
| AT | 6.7 | 5.8 | 1,478 |
| AL | 1.6 | 0.9 | 1,312 |
| SK | 8.6 | 8.1 | 637 |
| DE | 0.6 | 0.0 | 388 |

### February 2026

The single largest RTT contributor is **AS13004**, adding a mean of **2.6 ms** per traceroute (15.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 2.6 | 0.5 | 15.8% | 16,028 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.4 | 16.2 | 55.2% | 11,442 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.1 | 5.5 | 24.2% | 9,405 |
| [AS8400](https://asrank.caida.org/asns/8400) | 4.7 | 4.5 | 59.3% | 7,189 |
| [AS25144](https://asrank.caida.org/asns/25144) | 7.2 | 2.0 | 69.1% | 6,099 |
| [AS9146](https://asrank.caida.org/asns/9146) | 10.4 | 1.9 | 30.7% | 5,021 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.2 | 3.4 | 29.6% | 3,410 |
| [AS20875](https://asrank.caida.org/asns/20875) | 13.3 | 0.0 | 46.2% | 2,637 |
| [AS31543](https://asrank.caida.org/asns/31543) | 23.8 | 23.7 | 75.7% | 2,317 |
| [AS42560](https://asrank.caida.org/asns/42560) | 12.5 | 0.0 | 62.1% | 1,804 |

By country, **HR** contributes the most to RTT with a mean of 3.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.6 | 1.2 | 48,920 |
| RS | 5.4 | 1.3 | 41,257 |
| BA | 5.4 | 0.0 | 29,457 |
| ME | 3.1 | 3.3 | 18,785 |
| AT | 6.7 | 5.8 | 2,012 |
| SK | 8.6 | 8.1 | 750 |
| DE | 0.7 | 0.0 | 510 |
| SI | 5.2 | 5.8 | 313 |

### March 2026

The single largest RTT contributor is **AS13004**, adding a mean of **2.2 ms** per traceroute (15.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 2.2 | 0.5 | 15.2% | 15,990 |
| [AS5391](https://asrank.caida.org/asns/5391) | 14.0 | 15.5 | 53.9% | 10,665 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.2 | 5.5 | 24.8% | 8,808 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.2 | 5.0 | 62.6% | 8,347 |
| [AS25144](https://asrank.caida.org/asns/25144) | 13.1 | 1.8 | 148.0% | 7,135 |
| [AS9146](https://asrank.caida.org/asns/9146) | 12.3 | 1.8 | 28.2% | 4,625 |
| [AS47927](https://asrank.caida.org/asns/47927) | 23.7 | 23.3 | 75.7% | 3,898 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.6 | 6.9 | 28.3% | 2,572 |
| [AS20875](https://asrank.caida.org/asns/20875) | 12.9 | 0.0 | 46.3% | 2,516 |
| [AS42560](https://asrank.caida.org/asns/42560) | 7.6 | 0.0 | 41.5% | 1,382 |

By country, **HR** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.5 | 1.2 | 44,117 |
| RS | 5.1 | 1.1 | 41,974 |
| BA | 6.6 | 0.0 | 29,996 |
| ME | 3.1 | 3.5 | 17,594 |
| AT | 6.4 | 5.9 | 1,463 |
| SK | 8.8 | 8.1 | 585 |
| SI | 4.2 | 5.8 | 278 |
| IT | 0.6 | 0.0 | 205 |

### April 2026

The single largest RTT contributor is **AS13004**, adding a mean of **2.0 ms** per traceroute (11.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 2.0 | 0.5 | 11.2% | 13,169 |
| [AS5391](https://asrank.caida.org/asns/5391) | 13.9 | 15.4 | 53.5% | 9,758 |
| [AS8585](https://asrank.caida.org/asns/8585) | 6.2 | 5.4 | 24.7% | 7,990 |
| [AS8400](https://asrank.caida.org/asns/8400) | 7.0 | 5.9 | 66.4% | 5,475 |
| [AS9146](https://asrank.caida.org/asns/9146) | 11.3 | 1.6 | 26.9% | 4,803 |
| [AS12401](https://asrank.caida.org/asns/12401) | 24.2 | 23.6 | 77.5% | 4,764 |
| [AS25144](https://asrank.caida.org/asns/25144) | 8.5 | 2.5 | 78.0% | 4,736 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.1 | 7.4 | 32.3% | 2,503 |
| [AS20875](https://asrank.caida.org/asns/20875) | 8.1 | 0.0 | 27.6% | 1,678 |
| [AS42560](https://asrank.caida.org/asns/42560) | 7.7 | 0.0 | 43.1% | 1,439 |

By country, **HR** contributes the most to RTT with a mean of 3.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.7 | 1.3 | 40,101 |
| RS | 6.1 | 1.2 | 34,643 |
| BA | 5.3 | 0.0 | 22,723 |
| ME | 3.1 | 3.2 | 15,963 |
| SK | 4.2 | 3.5 | 1,341 |
| AT | 6.7 | 6.3 | 1,239 |
| IT | 1.0 | 0.0 | 584 |
| DE | 63.1 | 0.0 | 513 |

### May 2026

The single largest RTT contributor is **AS13004**, adding a mean of **3.3 ms** per traceroute (15.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 3.3 | 0.5 | 15.7% | 13,011 |
| [AS5391](https://asrank.caida.org/asns/5391) | 12.0 | 11.7 | 45.4% | 9,035 |
| [AS8585](https://asrank.caida.org/asns/8585) | 10.1 | 5.4 | 31.3% | 8,274 |
| [AS8400](https://asrank.caida.org/asns/8400) | 7.9 | 6.9 | 69.7% | 5,846 |
| [AS25144](https://asrank.caida.org/asns/25144) | 5.9 | 2.4 | 38.4% | 5,145 |
| [AS9146](https://asrank.caida.org/asns/9146) | 13.4 | 1.4 | 32.4% | 3,902 |
| [AS1299](https://asrank.caida.org/asns/1299) | 17.1 | 15.4 | 47.4% | 2,841 |
| [AS9002](https://asrank.caida.org/asns/9002) | 20.7 | 20.8 | 67.2% | 2,632 |
| [AS21215](https://asrank.caida.org/asns/21215) | 6.3 | 7.5 | 33.4% | 2,509 |
| [AS20875](https://asrank.caida.org/asns/20875) | 5.1 | 0.0 | 17.9% | 2,381 |

By country, **HR** contributes the most to RTT with a mean of 3.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 3.9 | 1.0 | 43,896 |
| RS | 5.6 | 1.3 | 33,186 |
| BA | 4.4 | 0.0 | 24,988 |
| ME | 5.0 | 3.1 | 16,531 |
| AT | 5.3 | 5.6 | 5,319 |
| IT | 2.2 | 1.0 | 5,084 |
| DE | 31.0 | 0.2 | 4,570 |
| HU | 2.2 | 0.0 | 2,073 |

### June 2026

The single largest RTT contributor is **AS13004**, adding a mean of **2.3 ms** per traceroute (11.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 2.3 | 0.5 | 11.8% | 10,640 |
| [AS8585](https://asrank.caida.org/asns/8585) | 12.7 | 5.4 | 35.3% | 6,924 |
| [AS5391](https://asrank.caida.org/asns/5391) | 13.7 | 11.4 | 47.8% | 5,790 |
| [AS8400](https://asrank.caida.org/asns/8400) | 8.2 | 6.7 | 78.5% | 4,543 |
| [AS9146](https://asrank.caida.org/asns/9146) | 19.0 | 1.7 | 35.4% | 4,045 |
| [AS25144](https://asrank.caida.org/asns/25144) | 4.2 | 2.7 | 27.6% | 4,021 |
| [AS2614](https://asrank.caida.org/asns/2614) | 27.2 | 24.9 | 78.5% | 3,420 |
| [AS1299](https://asrank.caida.org/asns/1299) | 27.9 | 17.3 | 65.3% | 3,169 |
| [AS1273](https://asrank.caida.org/asns/1273) | 6.8 | 6.4 | 15.7% | 2,728 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.6 | 7.2 | 29.8% | 1,935 |

By country, **HR** contributes the most to RTT with a mean of 4.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 4.7 | 1.1 | 29,633 |
| RS | 8.4 | 1.3 | 27,752 |
| BA | 5.6 | 0.0 | 19,339 |
| ME | 6.4 | 3.2 | 13,829 |
| IT | 4.1 | 2.5 | 7,930 |
| AT | 3.5 | 1.7 | 5,274 |
| DE | 3.7 | 0.6 | 3,223 |
| HU | 2.8 | 0.0 | 2,254 |

### July 2026

The single largest RTT contributor is **AS13004**, adding a mean of **1.8 ms** per traceroute (10.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 1.8 | 0.5 | 10.1% | 6,648 |
| [AS5391](https://asrank.caida.org/asns/5391) | 13.5 | 10.4 | 44.2% | 3,019 |
| [AS8585](https://asrank.caida.org/asns/8585) | 11.6 | 5.3 | 33.9% | 2,983 |
| [AS8400](https://asrank.caida.org/asns/8400) | 7.8 | 6.2 | 78.2% | 2,589 |
| [AS25144](https://asrank.caida.org/asns/25144) | 3.5 | 1.9 | 25.4% | 2,571 |
| [AS9146](https://asrank.caida.org/asns/9146) | 21.5 | 1.8 | 41.7% | 2,567 |
| [AS2614](https://asrank.caida.org/asns/2614) | 25.5 | 24.8 | 78.8% | 2,417 |
| [AS1273](https://asrank.caida.org/asns/1273) | 6.2 | 6.2 | 14.4% | 961 |
| [AS1299](https://asrank.caida.org/asns/1299) | 49.4 | 40.8 | 115.2% | 943 |
| [AS21215](https://asrank.caida.org/asns/21215) | 5.6 | 7.0 | 30.3% | 937 |

By country, **RS** contributes the most to RTT with a mean of 7.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| RS | 7.0 | 1.3 | 16,851 |
| HR | 4.4 | 1.2 | 13,661 |
| BA | 6.5 | 0.0 | 10,578 |
| ME | 5.8 | 3.5 | 5,959 |
| IT | 7.1 | 4.1 | 3,340 |
| AT | 3.1 | 1.4 | 2,454 |
| HU | 7.2 | 0.0 | 986 |
| SK | 4.4 | 4.2 | 951 |

### August 2026

The single largest RTT contributor is **AS9146**, adding a mean of **35.3 ms** per traceroute (104.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 35.3 | 23.5 | 104.5% | 5,404 |
| [AS5391](https://asrank.caida.org/asns/5391) | 12.4 | 9.6 | 44.8% | 4,301 |
| [AS8585](https://asrank.caida.org/asns/8585) | 1.1 | 1.0 | 3.7% | 4,101 |
| [AS25144](https://asrank.caida.org/asns/25144) | 11.5 | 11.4 | 94.4% | 3,717 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.8 | 0.6 | 18.9% | 3,317 |
| [AS2614](https://asrank.caida.org/asns/2614) | 0.8 | 0.5 | 2.3% | 2,994 |
| [AS21215](https://asrank.caida.org/asns/21215) | 12.8 | 12.2 | 55.2% | 1,206 |
| [AS20875](https://asrank.caida.org/asns/20875) | 3.8 | 0.7 | 12.8% | 1,201 |
| [AS1299](https://asrank.caida.org/asns/1299) | 38.3 | 42.3 | 90.3% | 1,197 |
| [AS42560](https://asrank.caida.org/asns/42560) | 5.6 | 2.1 | 24.8% | 1,192 |

By country, **BA** contributes the most to RTT with a mean of 9.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BA | 9.8 | 2.4 | 20,170 |
| HR | 3.5 | 3.2 | 18,189 |
| RS | 1.8 | 0.4 | 12,069 |
| AT | 19.4 | 23.4 | 4,647 |
| ME | 1.1 | 1.0 | 4,101 |
| IT | 9.4 | 4.2 | 4,059 |
| HU | 1.2 | 0.0 | 1,833 |
| SK | 6.1 | 7.1 | 906 |

### September 2026

The single largest RTT contributor is **AS8585**, adding a mean of **7.0 ms** per traceroute (19.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS8585](https://asrank.caida.org/asns/8585) | 7.0 | 4.9 | 19.6% | 8,534 |
| [AS5391](https://asrank.caida.org/asns/5391) | 12.7 | 10.3 | 44.1% | 7,937 |
| [AS9146](https://asrank.caida.org/asns/9146) | 34.5 | 4.6 | 98.8% | 7,800 |
| [AS13004](https://asrank.caida.org/asns/13004) | 2.4 | 0.5 | 11.4% | 6,747 |
| [AS8400](https://asrank.caida.org/asns/8400) | 5.0 | 2.8 | 48.3% | 4,527 |
| [AS25144](https://asrank.caida.org/asns/25144) | 8.5 | 6.8 | 68.3% | 4,019 |
| [AS1299](https://asrank.caida.org/asns/1299) | 39.1 | 41.3 | 93.8% | 3,413 |
| [AS1273](https://asrank.caida.org/asns/1273) | 15.5 | 8.1 | 36.4% | 3,157 |
| [AS35328](https://asrank.caida.org/asns/35328) | 21.2 | 24.6 | 64.8% | 2,697 |
| [AS20875](https://asrank.caida.org/asns/20875) | 6.5 | 0.0 | 20.4% | 2,681 |

By country, **HR** contributes the most to RTT with a mean of 4.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 4.0 | 3.4 | 32,492 |
| BA | 10.3 | 1.2 | 30,636 |
| RS | 5.7 | 0.6 | 24,017 |
| ME | 4.3 | 1.1 | 14,097 |
| IT | 9.0 | 4.3 | 10,872 |
| AT | 12.1 | 10.1 | 7,480 |
| HU | 2.0 | 0.0 | 7,089 |
| DE | 11.3 | 10.5 | 1,911 |

### October 2026

The single largest RTT contributor is **AS13004**, adding a mean of **2.4 ms** per traceroute (10.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS13004](https://asrank.caida.org/asns/13004) | 2.4 | 0.5 | 10.9% | 12,826 |
| [AS8585](https://asrank.caida.org/asns/8585) | 13.7 | 5.2 | 36.8% | 8,469 |
| [AS5391](https://asrank.caida.org/asns/5391) | 12.5 | 12.3 | 44.4% | 7,415 |
| [AS9146](https://asrank.caida.org/asns/9146) | 21.7 | 1.7 | 66.3% | 5,499 |
| [AS8447](https://asrank.caida.org/asns/8447) | 23.4 | 23.6 | 72.4% | 5,147 |
| [AS8400](https://asrank.caida.org/asns/8400) | 7.6 | 6.2 | 69.4% | 4,945 |
| [AS1299](https://asrank.caida.org/asns/1299) | 38.5 | 39.8 | 90.7% | 3,680 |
| [AS25144](https://asrank.caida.org/asns/25144) | 9.0 | 2.3 | 60.7% | 3,526 |
| [AS1273](https://asrank.caida.org/asns/1273) | 4.7 | 2.6 | 10.8% | 3,337 |
| [AS20875](https://asrank.caida.org/asns/20875) | 6.4 | 0.0 | 19.2% | 2,726 |

By country, **HR** contributes the most to RTT with a mean of 4.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| HR | 4.5 | 2.6 | 33,565 |
| RS | 6.8 | 1.3 | 31,491 |
| BA | 7.4 | 0.3 | 26,705 |
| ME | 6.0 | 1.1 | 20,234 |
| IT | 6.7 | 2.5 | 9,815 |
| DE | 7.5 | 10.2 | 4,080 |
| AT | 2.8 | 0.0 | 2,941 |
| HU | 0.7 | 0.0 | 2,813 |

### November 2026

The single largest RTT contributor is **AS9146**, adding a mean of **38.2 ms** per traceroute (94.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9146](https://asrank.caida.org/asns/9146) | 38.2 | 23.2 | 94.2% | 9,050 |
| [AS8585](https://asrank.caida.org/asns/8585) | 1.0 | 1.0 | 3.4% | 7,915 |
| [AS5391](https://asrank.caida.org/asns/5391) | 11.6 | 9.3 | 41.6% | 7,053 |
| [AS25144](https://asrank.caida.org/asns/25144) | 15.8 | 11.5 | 121.5% | 4,884 |
| [AS8400](https://asrank.caida.org/asns/8400) | 1.8 | 0.6 | 17.2% | 4,862 |
| [AS8447](https://asrank.caida.org/asns/8447) | 0.8 | 0.5 | 2.5% | 4,850 |
| [AS1299](https://asrank.caida.org/asns/1299) | 40.1 | 41.9 | 95.9% | 3,210 |
| [AS1273](https://asrank.caida.org/asns/1273) | 25.2 | 25.9 | 59.1% | 3,034 |
| [AS20875](https://asrank.caida.org/asns/20875) | 3.1 | 0.7 | 10.0% | 2,779 |
| [AS21215](https://asrank.caida.org/asns/21215) | 14.3 | 14.5 | 60.5% | 2,580 |

By country, **BA** contributes the most to RTT with a mean of 13.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BA | 13.2 | 2.8 | 38,225 |
| HR | 2.9 | 1.0 | 35,218 |
| RS | 2.6 | 0.5 | 20,302 |
| IT | 9.9 | 2.5 | 8,790 |
| ME | 1.0 | 1.0 | 7,915 |
| AT | 10.9 | 10.6 | 2,876 |
| DE | 16.2 | 17.2 | 2,713 |
| HU | 0.4 | 0.0 | 2,392 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| beg01 | 65.7% | 66.0% | +0.3pp |
| lju01 | 5.7% | 1.6% | -4.0pp |
| tgd01 | 28.6% | 32.4% | +3.7pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 7.6 | 7.4 | -0.2 |
| **AS Path Length** (mean) | 2.7 | 2.7 | -0.0 |
| **Geo Distance** (mean) | 635.7 km | 627.8 km | -7.9 km |
| **Countries Traversed** (mean) | 2.2 | 2.2 | -0.1 |

### IXP Crossing

- **January 2025:** 59.7% (11,934 / 19,992)
- **February 2025:** 59.7% (53,281 / 89,322)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| B-IX | 2 | -- | BG |
| BiX | -- | 3 | BA |
| SOX_Serbia | 10,529 | 46,256 | RS |
| VIX | 1,403 | 7,025 | AT, BA |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 19,992 | 89,322 |
| Unique transit ASNs | 16 | 20 |
| HHI | 0.249 | 0.259 |
| Top-1 share | 43.4% | 39.7% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| 50–200 km | 0.0223 | 0.0111 | 1,637 | 6,899 |
| 200–1,000 km | 0.0378 | 0.0336 | 14,670 | 65,511 |
| 1,000–5,000 km | 0.0331 | 0.0298 | 3,685 | 16,912 |
