# Kenya School Traceroute Analysis Results

**Country:** Kenya (KE)  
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
| School measurements | 4,869 | 16,683 | 25,127 | 13,100 | 25,069 | 23,092 | 29,676 | 3,677 | 3,254 | 5,834 | 4,029 | 2,948 | 4,666 | 3,369 | 4,467 | 1,781 | 11,402 | 91 | 42,033 | 35,555 | 53,959 | 66,971 | 31,576 |
| …with a usable traceroute | 4,869 (100.0%) | 16,683 (100.0%) | 25,127 (100.0%) | 13,100 (100.0%) | 25,069 (100.0%) | 23,092 (100.0%) | 29,676 (100.0%) | 3,677 (100.0%) | 3,254 (100.0%) | 5,834 (100.0%) | 4,029 (100.0%) | 2,948 (100.0%) | 4,666 (100.0%) | 3,369 (100.0%) | 4,467 (100.0%) | 1,781 (100.0%) | 11,402 (100.0%) | 91 (100.0%) | 42,033 (100.0%) | 35,555 (100.0%) | 53,959 (100.0%) | 66,971 (100.0%) | 31,576 (100.0%) |
| Total rows | 4,994 | 16,683 | 25,127 | 13,100 | 25,069 | 23,092 | 29,676 | 3,677 | 3,254 | 5,834 | 4,029 | 2,948 | 4,666 | 3,369 | 4,467 | 1,781 | 11,402 | 91 | 42,033 | 35,555 | 53,959 | 66,971 | 31,576 |
| Unique school IPs | 115 | 118 | 139 | 78 | 171 | 169 | 236 | 66 | 135 | 218 | 90 | 96 | 117 | 122 | 172 | 73 | 257 | 20 | 1,071 | 914 | 1,118 | 1,580 | 1,010 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 4 | 2 | 2 | 11 | 58 | 0 | 256 | 170 | 257 | 502 | 158 |
| …from schools geolocated abroad | 180 | 0 | 0 | 0 | 0 | 3 | 4,623 | 1,198 | 1,283 | 791 | 807 | 447 | 1,049 | 0 | 0 | 0 | 7 | 0 | 0 | 1 | 3 | 2 | 1 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 383 | 630 | 0 | 0 | 335 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| …not run by the Giga Meter app | 4,869 | 16,683 | 25,127 | 13,100 | 25,069 | 23,092 | 29,676 | 3,677 | 3,254 | 5,834 | 4,006 | 2,841 | 4,432 | 3,103 | 4,131 | 1,531 | 10,569 | 47 | 37,957 | 33,579 | 49,829 | 61,486 | 29,536 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-04 to 2026-06-29 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

1 school tests (0.0%) in November 2026 are from schools GIGA lists in Kenya that geolocation places elsewhere (NL 1). They are counted here.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | -- | -- | -- | -- | 1,415 | 186 | 90 | 251 | 106 | 36 | 163 | -- | -- | -- | -- | -- | 1 | 2 | 1 | 1 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 4.8% | 5.1% | 2.8% | 4.3% | 2.6% | 1.2% | 3.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | -- | -- | -- | -- | 311 | 85 | 48 | 90 | 5 | 1 | 10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 2.3% | 1.5% | 1.5% | 0.1% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 138 | 101 | 31 | 224 | -- | -- | -- | -- | -- | 1 | 1 | 1 | 1 | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 2.5% | 1.1% | 4.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 95 | 44 | 244 | -- | -- | -- | -- | -- | 1 | 1 | 4 | -- | 8 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 1.5% | 5.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams54825 | -- | -- | -- | -- | -- | -- | 2,148 | 543 | 382 | 35 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.2% | 14.8% | 11.7% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn03 | 9 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn04 | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| arn396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ber02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bog02 | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bog05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 26 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 30 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 30 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 34 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| doh03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 17 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% |
| dub01 | -- | -- | -- | -- | -- | -- | 35 | 15 | 7 | 10 | -- | 5 | 20 | -- | -- | 8 | 17 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.4% | 0.2% | 0.2% | 0.0% | 0.2% | 0.4% | 0.0% | 0.0% | 0.4% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hel02 | 160 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd02 | -- | -- | -- | -- | -- | -- | -- | 306 | 535 | -- | -- | 127 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 8.3% | 16.4% | 0.0% | 0.0% | 4.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd07 | -- | -- | -- | -- | -- | -- | -- | 55 | 78 | -- | -- | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.5% | 2.4% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 105 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hnd63770 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 99 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| icn02 | -- | -- | -- | -- | -- | -- | -- | 15 | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb01 | -- | -- | 14 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 71 | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| kix02 | -- | -- | -- | -- | -- | -- | -- | 7 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax04 | -- | -- | -- | -- | -- | -- | 148 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax06 | -- | -- | -- | -- | -- | -- | 181 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax10 | -- | -- | -- | -- | -- | -- | 11 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr07 | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia02 | -- | -- | -- | -- | -- | -- | -- | -- | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia04 | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mia05 | -- | -- | -- | -- | -- | -- | -- | -- | 13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil05 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mpm02 | 695 | 814 | 1,017 | 4 | 26 | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 3 | 4 | 8 | 1 | 14.3% | 4.9% | 4.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nbo01 | 4,000 | 15,869 | 22,522 | 7,286 | 14,647 | 11,713 | 14,560 | 2,106 | 1,602 | 2,669 | 1,595 | 2,052 | 3,596 | 3,367 | 4,467 | 1,773 | 10,832 | 65 | 39,878 | 33,775 | 51,358 | 63,520 | 29,634 | 82.2% | 95.1% | 89.6% | 55.6% | 58.4% | 50.7% | 49.1% | 57.3% | 49.2% | 45.7% | 39.6% | 69.6% | 77.1% | 99.9% | 100.0% | 99.6% | 95.0% | 71.4% | 94.9% | 95.0% | 95.2% | 94.8% | 93.8% |
| nbo328977 | -- | -- | 1,574 | 5,810 | 10,396 | 11,376 | 10,457 | 356 | 362 | 2,363 | 1,627 | 444 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 6.3% | 44.4% | 41.5% | 49.3% | 35.2% | 9.7% | 11.1% | 40.5% | 40.4% | 15.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq03 | -- | -- | -- | -- | -- | 3 | -- | -- | -- | 36 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 37 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 42 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 38 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sea03 | -- | -- | -- | -- | -- | -- | -- | -- | 42 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sea04 | -- | -- | -- | -- | -- | -- | -- | -- | 35 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sea08 | -- | -- | -- | -- | -- | -- | -- | -- | 32 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof01 | -- | -- | -- | -- | -- | -- | 220 | -- | -- | -- | 63 | -- | 208 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 0.0% | 1.6% | 0.0% | 4.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof02 | -- | -- | -- | -- | -- | -- | 188 | -- | -- | -- | 57 | -- | 200 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.6% | 0.0% | 0.0% | 0.0% | 1.4% | 0.0% | 4.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| svg01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 20 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tlv02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tlv03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tnr01 | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | 1 | -- | -- | 1 | 2 | -- | -- | 546 | 26 | 2,150 | 1,773 | 2,589 | 3,440 | 1,829 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 4.8% | 28.6% | 5.1% | 5.0% | 4.8% | 5.1% | 5.8% |
| waw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 30 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| waw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| zrh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 292 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 7.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | 1,957 | 50 | 3,719 | 20 | 7,833 | 21 | 4,614 | 24 | 6,176 | 38 | 5,454 | 25 | 5,592 | 40 | 90 | 8 | 152 | 6 | 864 | 43 | 199 | 13 | 1,520 | 28 | 1,559 | 21 | 1,640 | 37 | 1,980 | 60 | 652 | 25 | 3,855 | 57 | -- | -- | 20,093 | 168 | 14,755 | 201 | 18,772 | 168 | 37,988 | 329 | 17,206 | 294 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | 1,007 | 22 | 6,373 | 13 | 9,440 | 14 | 5,445 | 15 | 10,701 | 28 | 7,308 | 19 | 6,608 | 22 | 1,625 | 13 | 790 | 13 | 2,276 | 19 | 2,532 | 17 | 370 | 13 | 672 | 12 | 393 | 6 | 1,007 | 14 | 584 | 18 | 4,947 | 50 | -- | -- | 6,159 | 94 | 5,479 | 96 | 15,332 | 195 | 10,740 | 231 | 2,613 | 110 |
| [AS329014](https://asrank.caida.org/asns/329014) | Vilcom Networks Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5,201 | 37 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 963 | 25 | 4,445 | 29 | 2,400 | 10 | 1,503 | 17 | 3,222 | 27 | 3,572 | 24 | 2,867 | 23 | 89 | 2 | 328 | 22 | 1,147 | 38 | 82 | 2 | 197 | 7 | 213 | 13 | 156 | 10 | 295 | 16 | 37 | 4 | 422 | 15 | 20 | 14 | 2,787 | 91 | 1,398 | 79 | 3,357 | 85 | 3,675 | 123 | 2,979 | 101 |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 15 | 7 | 540 | 45 | 778 | 79 | 80 | 10 | 665 | 61 | 856 | 68 | 918 | 72 | 26 | 8 | 159 | 66 | 210 | 90 | 82 | 40 | 49 | 30 | 100 | 35 | 148 | 51 | 103 | 53 | 40 | 10 | 645 | 107 | -- | -- | 3,550 | 556 | 1,869 | 333 | 1,829 | 422 | 1,999 | 671 | 913 | 295 |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | 2,867 | 9 | 862 | 5 | 1,104 | 8 | 558 | 7 | 341 | 4 | 335 | 1 | 98 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | -- | -- | -- | -- | 812 | 1 | -- | -- | -- | -- | 2,071 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 362 | 4 | 149 | 2 | 33 | 1 | 286 | 3 | 84 | 3 |
| [AS328856](https://asrank.caida.org/asns/328856) | VIJIJI CONNECT LIMITED | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1,970 | 3 | 1,413 | 4 | 759 | 2 | 669 | 1 | 550 | 1 |
| [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1,939 | 4 | 1,583 | 5 | 1,695 | 5 | 1,457 | 5 | 520 | 5 |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | -- | -- | -- | -- | 762 | 2 | 318 | 1 | -- | -- | 227 | 1 | 442 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 169 | 5 | 335 | 13 | 29 | 1 | 12 | 1 | 8 | 1 | 129 | 6 | -- | -- | 859 | 32 | 1,244 | 49 | 1,816 | 57 | 888 | 47 | 234 | 22 |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 77 | 1 | 353 | 1 | 556 | 1 | 89 | 2 | 1,200 | 3 | 678 | 3 | 1,476 | 3 | 195 | 1 | -- | -- | 23 | 1 | 80 | 3 | 134 | 5 | -- | -- | 6 | 1 | 14 | 1 | 38 | 3 | 30 | 3 | -- | -- | 309 | 17 | 147 | 20 | 1,378 | 31 | 428 | 12 | 89 | 9 |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | -- | -- | -- | -- | -- | -- | 12 | 7 | 578 | 8 | 1,436 | 16 | 639 | 8 | 43 | 9 | 49 | 6 | 183 | 17 | 144 | 13 | -- | -- | 31 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications Compan. | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 1 | 78 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 61 | 2 | 505 | 8 | 266 | 9 | 61 | 2 | 574 | 10 | -- | -- | 295 | 16 | 1,002 | 17 | 1,373 | 24 | 1,172 | 49 | 851 | 80 |
| [AS329422](https://asrank.caida.org/asns/329422) | SAFHOME FIBRE LIMITED | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 1 | 235 | 1 | 946 | 2 | 1,240 | 2 | 276 | 2 |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 181 | 5 | 739 | 7 | 1,159 | 7 | 325 | 7 | 1,206 | 8 | 794 | 7 | 695 | 9 | 202 | 9 | 203 | 9 | 223 | 9 | 102 | 4 | 57 | 4 | 111 | 5 | 81 | 4 | 117 | 7 | 67 | 4 | 174 | 4 | 2 | 2 | 243 | 7 | 193 | 5 | 86 | 3 | 114 | 3 | 63 | 3 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 23 autonomous systems connected by 37 observed edges, built from 4,037 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 90 location-specific nodes, of which **9** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 37 | 4,037 |
| AS-city | 90 | 134 | 4,049 |
- IXP nodes in AS-city graph: **9**

### February 2025

The AS-level graph for this period contains 15 autonomous systems connected by 24 observed edges, built from 11,986 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 68 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 15 | 24 | 11,986 |
| AS-city | 68 | 109 | 12,495 |
- IXP nodes in AS-city graph: **6**

### March 2025

The AS-level graph for this period contains 19 autonomous systems connected by 36 observed edges, built from 20,566 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 86 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 36 | 20,566 |
| AS-city | 86 | 142 | 21,230 |
- IXP nodes in AS-city graph: **7**

### April 2025

The AS-level graph for this period contains 17 autonomous systems connected by 31 observed edges, built from 9,905 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 59 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 31 | 9,905 |
| AS-city | 59 | 102 | 9,917 |
- IXP nodes in AS-city graph: **4**

### May 2025

The AS-level graph for this period contains 18 autonomous systems connected by 33 observed edges, built from 16,591 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 66 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 33 | 16,591 |
| AS-city | 66 | 117 | 16,610 |
- IXP nodes in AS-city graph: **5**

### June 2025

The AS-level graph for this period contains 23 autonomous systems connected by 44 observed edges, built from 15,072 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 83 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 44 | 15,072 |
| AS-city | 83 | 133 | 15,368 |
- IXP nodes in AS-city graph: **2**

### July 2025

The AS-level graph for this period contains 45 autonomous systems connected by 78 observed edges, built from 18,779 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 156 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 45 | 78 | 18,779 |
| AS-city | 156 | 250 | 19,161 |
- IXP nodes in AS-city graph: **7**

### August 2025

The AS-level graph for this period contains 37 autonomous systems connected by 64 observed edges, built from 3,388 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 119 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 37 | 64 | 3,388 |
| AS-city | 119 | 171 | 3,440 |
- IXP nodes in AS-city graph: **5**

### September 2025

The AS-level graph for this period contains 33 autonomous systems connected by 49 observed edges, built from 2,859 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 114 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 33 | 49 | 2,859 |
| AS-city | 114 | 141 | 2,859 |
- IXP nodes in AS-city graph: **6**

### October 2025

The AS-level graph for this period contains 42 autonomous systems connected by 66 observed edges, built from 4,530 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 122 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 42 | 66 | 4,530 |
| AS-city | 122 | 170 | 4,530 |
- IXP nodes in AS-city graph: **6**

### November 2025

The AS-level graph for this period contains 30 autonomous systems connected by 47 observed edges, built from 3,027 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 126 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 47 | 3,027 |
| AS-city | 126 | 154 | 3,040 |
- IXP nodes in AS-city graph: **4**

### December 2025

The AS-level graph for this period contains 27 autonomous systems connected by 36 observed edges, built from 2,566 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 71 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 36 | 2,566 |
| AS-city | 71 | 99 | 2,588 |
- IXP nodes in AS-city graph: **4**

### January 2026

The AS-level graph for this period contains 30 autonomous systems connected by 37 observed edges, built from 4,150 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 132 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 37 | 4,150 |
| AS-city | 132 | 167 | 4,202 |
- IXP nodes in AS-city graph: **6**

### February 2026

The AS-level graph for this period contains 17 autonomous systems connected by 21 observed edges, built from 3,071 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 96 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 21 | 3,071 |
| AS-city | 96 | 127 | 3,369 |
- IXP nodes in AS-city graph: **2**

### March 2026

The AS-level graph for this period contains 18 autonomous systems connected by 31 observed edges, built from 4,070 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 73 location-specific nodes, of which **1** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 31 | 4,070 |
| AS-city | 73 | 101 | 4,160 |
- IXP nodes in AS-city graph: **1**

### April 2026

The AS-level graph for this period contains 18 autonomous systems connected by 19 observed edges, built from 1,704 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 40 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 19 | 1,704 |
| AS-city | 40 | 47 | 1,704 |
- IXP nodes in AS-city graph: **2**

### May 2026

The AS-level graph for this period contains 34 autonomous systems connected by 71 observed edges, built from 10,452 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 115 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 34 | 71 | 10,452 |
| AS-city | 115 | 221 | 11,390 |
- IXP nodes in AS-city graph: **3**

### June 2026

The AS-level graph for this period contains 11 autonomous systems connected by 11 observed edges, built from 91 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 34 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 11 | 11 | 91 |
| AS-city | 34 | 44 | 91 |
- IXP nodes in AS-city graph: **2**

### July 2026

The AS-level graph for this period contains 45 autonomous systems connected by 102 observed edges, built from 36,634 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 230 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 45 | 102 | 36,634 |
| AS-city | 230 | 477 | 36,638 |
- IXP nodes in AS-city graph: **4**

### August 2026

The AS-level graph for this period contains 56 autonomous systems connected by 117 observed edges, built from 33,694 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 242 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 56 | 117 | 33,694 |
| AS-city | 242 | 428 | 34,136 |
- IXP nodes in AS-city graph: **5**

### September 2026

The AS-level graph for this period contains 63 autonomous systems connected by 120 observed edges, built from 49,966 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 273 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 63 | 120 | 49,966 |
| AS-city | 273 | 492 | 52,549 |
- IXP nodes in AS-city graph: **6**

### October 2026

The AS-level graph for this period contains 62 autonomous systems connected by 136 observed edges, built from 62,106 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 309 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 62 | 136 | 62,106 |
| AS-city | 309 | 580 | 63,670 |
- IXP nodes in AS-city graph: **8**

### November 2026

The AS-level graph for this period contains 65 autonomous systems connected by 158 observed edges, built from 30,844 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 316 location-specific nodes, of which **11** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 65 | 158 | 30,844 |
| AS-city | 316 | 542 | 31,412 |
- IXP nodes in AS-city graph: **11**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **6.4 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 2,667 km (median 446 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.4 / 5.0 | 6.4 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 2667.2 / 446.5 | 2667.2 / 446.5 |
| **Countries Traversed** | 1.7 / 1.0 | 1.7 / 1.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **5.4 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 1,286 km (median 244 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.4 / 5.0 | 5.4 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 1286.4 / 243.5 | 1286.4 / 243.5 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **5.0 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 347 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.0 / 5.0 | 5.0 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 346.8 / 13.0 | 346.8 / 13.0 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **4.4 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 239 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.4 / 5.0 | 4.4 / 5.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 238.9 / 13.0 | 238.9 / 13.0 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **4.4 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 223 km (median 42 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.4 / 5.0 | 4.4 / 5.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 223.1 / 42.3 | 223.1 / 42.3 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **4.4 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 293 km (median 57 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.4 / 5.0 | 4.4 / 5.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 292.9 / 56.7 | 292.9 / 56.7 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 2,723 km (median 277 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 5.0 | 5.3 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 2722.9 / 277.2 | 2722.9 / 277.2 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 2,994 km (median 37 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 5.0 | 5.9 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 2993.5 / 36.6 | 2993.5 / 36.6 |
| **Countries Traversed** | 1.6 / 1.0 | 1.6 / 1.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **6.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 1,947 km (median 30 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.2 / 5.0 | 6.2 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 1947.5 / 29.8 | 1947.5 / 29.8 |
| **Countries Traversed** | 1.6 / 1.0 | 1.6 / 1.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **5.0 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 3,052 km (median 30 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.0 / 5.0 | 5.0 / 5.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 3052.0 / 30.0 | 3052.0 / 30.0 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **4.7 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 3,978 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 4.7 / 5.0 | 4.7 / 5.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 3977.8 / 13.1 | 3977.8 / 13.1 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **5.0 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 535 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.0 / 5.0 | 5.0 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 534.6 / 13.1 | 534.6 / 13.1 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.6 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 924 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.6 / 5.0 | 5.6 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 924.0 / 13.1 | 924.0 / 13.1 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 48 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 5.0 | 5.3 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 47.8 / 13.1 | 47.8 / 13.1 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **5.2 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 40 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.2 / 5.0 | 5.2 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 40.1 / 13.1 | 40.1 / 13.1 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **5.7 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 306 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.7 / 5.0 | 5.7 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 305.8 / 13.1 | 305.8 / 13.1 |
| **Countries Traversed** | 1.0 / 1.0 | 1.0 / 1.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 1,053 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 5.0 | 5.9 / 5.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 1052.9 / 13.1 | 1052.9 / 13.1 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **8.1 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 6,144 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.1 / 5.0 | 8.1 / 5.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 6143.7 / 13.1 | 6143.7 / 13.1 |
| **Countries Traversed** | 2.0 / 1.0 | 2.0 / 1.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 1,325 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 5.0 | 5.9 / 5.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 1325.2 / 13.1 | 1325.2 / 13.1 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 487 km (median 13 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 6.0 | 6.8 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 486.9 / 13.0 | 486.9 / 13.0 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **6.4 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 1,262 km (median 39 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.4 / 6.0 | 6.4 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 1262.5 / 38.9 | 1262.5 / 38.9 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **5.8 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 1,125 km (median 149 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.8 / 5.0 | 5.8 / 5.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 1125.0 / 149.5 | 1125.0 / 149.5 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.2 autonomous systems** on average. The mean geographic path distance is 639 km (median 277 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 6.0 | 6.7 / 6.0 |
| **AS Path Length** | 2.2 / 2.0 | 2.2 / 2.0 |
| **Geographic Distance (km)** | 639.1 / 277.2 | 639.1 / 277.2 |
| **Countries Traversed** | 1.1 / 1.0 | 1.1 / 1.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

With a crossing rate of $f_{\text{IXP}} = 3,196 / 4,869 = 65.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 65.6% of tests cross at least one IXP (3,196 / 4,869)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| arn03 | 0.0% | 0.00 | 9 |
| arn04 | 0.0% | 0.00 | 5 |
| hel02 | 0.0% | 0.00 | 160 |
| mpm02 | 100.0% | 1.00 | 695 |
| nbo01 | 62.5% | 0.63 | 4,000 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **94.2%** | 138 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (88.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.8%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **94.0%** | 1,957 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (77.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (13.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.2%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **90.1%** | 161 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (65.8%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (21.7%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (2.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **89.0%** | 1,007 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (75.5%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (6.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.9%), [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) (0.7%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.2%) |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | 28.1% | 196 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (15.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.7%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (3.6%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 20.0% | 15 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (20.0%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 16.0% | 181 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (14.9%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (1.1%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 10.3% | 963 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (8.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (1.8%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 77 | -- |
| [AS49505](https://asrank.caida.org/asns/49505) | OOO Network of data-centers Select. | 0.0% | 174 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,506 | KE | nbo01 |
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 988 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 288 | ZA | mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 149 | ZA | mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 129 | ZA | mpm02 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 68 | DE | mpm02 |
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 31 | ZA | mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 30 | ZA | mpm02 |
| [KIXP - Mombasa icolo: Main](https://www.peeringdb.com/search?q=KIXP%20-%20Mombasa%20icolo%3A%20Main) | 7 | KE | nbo01 |

### February 2025

With a crossing rate of $f_{\text{IXP}} = 10,793 / 16,683 = 64.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 64.7% of tests cross at least one IXP (10,793 / 16,683)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mpm02 | 100.0% | 1.00 | 814 |
| nbo01 | 62.9% | 0.63 | 15,869 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.9%** | 6,373 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (94.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (5.4%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **99.4%** | 349 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (95.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.7%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **98.8%** | 165 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (92.7%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (4.8%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (1.2%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **98.1%** | 3,719 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (3.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.4%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 6.8% | 353 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (6.8%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 6.1% | 739 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (5.0%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (1.1%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 5.7% | 540 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (5.7%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 3.8% | 4,445 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.0%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.7%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 6,511 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3,468 | KE | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 409 | ZA | mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 235 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 129 | ZA | mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 41 | ZA | mpm02 |

### March 2025

With a crossing rate of $f_{\text{IXP}} = 17,510 / 25,127 = 69.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 69.7% of tests cross at least one IXP (17,510 / 25,127)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 100.0% | 1.00 | 14 |
| mpm02 | 100.0% | 1.00 | 1,017 |
| nbo01 | 73.2% | 0.73 | 22,522 |
| nbo328977 | 0.0% | 0.00 | 1,574 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **94.0%** | 7,833 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (89.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.8%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (1.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **93.1%** | 9,440 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (88.5%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (4.5%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (0.1%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **90.0%** | 509 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (78.8%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (9.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.0%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **76.7%** | 785 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (74.8%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (1.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.4%) |
| [AS328734](https://asrank.caida.org/asns/328734) | Blue Streak Horizons Net Limited | **69.9%** | 93 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (69.9%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 4.7% | 556 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (4.7%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 4.5% | 2,400 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.6%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.5%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.3%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 4.4% | 778 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (4.4%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 4.2% | 1,159 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.9%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.3%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 2.9% | 762 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.2%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.1%) |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | 0.0% | 812 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 9,063 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 7,416 | KE | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 572 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 223 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 205 | ZA | mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 20 | ZA | mpm02 |
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 11 | ZA | jnb01 |

### April 2025

With a crossing rate of $f_{\text{IXP}} = 5,465 / 13,100 = 41.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 41.7% of tests cross at least one IXP (5,465 / 13,100)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mpm02 | 100.0% | 1.00 | 4 |
| nbo01 | 74.3% | 0.74 | 7,286 |
| nbo328977 | 0.9% | 0.01 | 5,810 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **51.0%** | 4,614 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (49.8%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (1.0%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.3%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **50.7%** | 5,445 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (50.7%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.0%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **50.4%** | 238 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (50.4%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | 45.0% | 476 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (45.0%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | 41.7% | 12 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (41.7%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 1.9% | 318 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (1.9%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.1% | 1,503 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.1%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 0.0% | 325 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 80 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 89 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 2,995 | KE | nbo01, nbo328977 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2,421 | KE | nbo01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 47 | ZA | mpm02, nbo328977 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | ZA | mpm02 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 9,832 / 25,069 = 39.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 39.2% of tests cross at least one IXP (9,832 / 25,069)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| mpm02 | 100.0% | 1.00 | 26 |
| nbo01 | 66.9% | 0.67 | 14,647 |
| nbo328977 | 0.0% | 0.00 | 10,396 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **57.3%** | 368 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (42.1%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (15.2%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **54.1%** | 950 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (54.1%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **53.7%** | 6,176 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (53.3%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **51.3%** | 10,701 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (51.3%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.1%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | 48.6% | 578 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (48.6%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.4% | 3,222 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.2%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (0.2%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | 0.0% | 3 | -- |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 0.0% | 1,206 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 665 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 1,200 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 6,176 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3,630 | KE | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 12 | ZA | mpm02 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 8 | DE | mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 6 | ZA | mpm02 |

### June 2025

With a crossing rate of $f_{\text{IXP}} = 8,521 / 23,092 = 36.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 36.9% of tests cross at least one IXP (8,521 / 23,092)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 72.7% | 0.73 | 11,713 |
| nbo328977 | 0.0% | 0.00 | 11,376 |
| nuq03 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **62.7%** | 212 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (62.7%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **60.3%** | 78 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (60.3%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **55.8%** | 403 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (33.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (22.8%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **51.7%** | 1,436 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (48.8%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (2.9%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **50.0%** | 5,454 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (47.0%), [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (3.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 49.7% | 7,308 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (49.7%) |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | 48.9% | 2,071 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (48.9%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 0.0% | 794 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 856 | -- |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.0% | 227 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 678 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 3 | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.0% | 3,572 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 5,165 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3,356 | KE | nbo01 |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 7,357 / 29,676 = 24.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 24.8% of tests cross at least one IXP (7,357 / 29,676)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 1,415 |
| ams11 | 0.0% | 0.00 | 311 |
| ams54825 | 36.5% | 0.36 | 2,148 |
| bog02 | 0.0% | 0.00 | 1 |
| dub01 | 100.0% | 1.00 | 35 |
| lax04 | 0.0% | 0.00 | 148 |
| lax06 | 0.0% | 0.00 | 181 |
| lax10 | 0.0% | 0.00 | 11 |
| mpm02 | 100.0% | 1.00 | 1 |
| nbo01 | 44.9% | 0.45 | 14,560 |
| nbo328977 | 0.0% | 0.00 | 10,457 |
| sof01 | 0.0% | 0.00 | 220 |
| sof02 | 0.0% | 0.00 | 188 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | **70.9%** | 392 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (70.9%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | **52.8%** | 956 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (27.0%), [PITER-IX Moscow](https://www.peeringdb.com/search?q=PITER-IX%20Moscow) (23.4%), [Frys-IX](https://www.peeringdb.com/search?q=Frys-IX) (2.4%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **52.7%** | 148 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (40.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (12.2%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | 49.4% | 5,592 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (37.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (11.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 49.0% | 6,608 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (36.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (12.5%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | 47.1% | 639 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (38.2%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (8.9%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | 34.5% | 458 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (25.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (9.0%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 5.0% | 695 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (5.0%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.1% | 2,867 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (0.1%) |
| [AS329014](https://asrank.caida.org/asns/329014) | Vilcom Networks Limited | 0.0% | 5,201 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.0%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 408 | -- |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | 0.0% | 9 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 918 | -- |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.0% | 442 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 1,476 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 2,867 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 4,930 | KE | nbo01 |
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,606 | KE | nbo01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 536 | NL | ams54825 |
| [PITER-IX Moscow](https://www.peeringdb.com/search?q=PITER-IX%20Moscow) | 224 | NL | ams54825 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 37 | GB | dub01, nbo01 |
| [Frys-IX](https://www.peeringdb.com/search?q=Frys-IX) | 23 | NL | ams54825 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 1 | ZA | mpm02 |

### August 2025

With a crossing rate of $f_{\text{IXP}} = 1,882 / 3,677 = 51.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 51.2% of tests cross at least one IXP (1,882 / 3,677)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 186 |
| ams11 | 0.0% | 0.00 | 85 |
| ams54825 | 43.8% | 0.44 | 543 |
| dub01 | 100.0% | 1.00 | 15 |
| hnd02 | 0.0% | 0.00 | 306 |
| hnd07 | 0.0% | 0.00 | 55 |
| icn02 | 0.0% | 0.00 | 15 |
| kix02 | 0.0% | 0.00 | 7 |
| lhr07 | 0.0% | 0.00 | 1 |
| nbo01 | 77.3% | 0.77 | 2,106 |
| nbo328977 | 0.0% | 0.00 | 356 |
| tnr01 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **100.0%** | 90 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.1%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **100.0%** | 43 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **94.0%** | 117 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **84.7%** | 1,625 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (84.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.1%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | **72.6%** | 197 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (72.6%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | **68.3%** | 139 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (42.4%), [PITER-IX Moscow](https://www.peeringdb.com/search?q=PITER-IX%20Moscow) (25.9%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | 29.2% | 24 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (29.2%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 7.4% | 202 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (7.4%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 2.2% | 89 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.2%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 26 | -- |
| [AS36914](https://asrank.caida.org/asns/36914) | Kenya Education Network | 0.0% | 68 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 195 | -- |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 0.0% | 862 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,627 | KE | nbo01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 202 | NL | ams54825 |
| [PITER-IX Moscow](https://www.peeringdb.com/search?q=PITER-IX%20Moscow) | 36 | NL | ams54825 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 15 | GB | dub01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | ZA | tnr01 |

### September 2025

With a crossing rate of $f_{\text{IXP}} = 1,236 / 3,254 = 38.0\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 38.0% of tests cross at least one IXP (1,236 / 3,254)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 90 |
| ams11 | 0.0% | 0.00 | 48 |
| ams54825 | 48.4% | 0.48 | 382 |
| dub01 | 85.7% | 0.86 | 7 |
| hnd02 | 0.0% | 0.00 | 535 |
| hnd07 | 0.0% | 0.00 | 78 |
| icn02 | 0.0% | 0.00 | 12 |
| kix02 | 0.0% | 0.00 | 4 |
| mia02 | 0.0% | 0.00 | 6 |
| mia04 | 0.0% | 0.00 | 5 |
| mia05 | 0.0% | 0.00 | 13 |
| nbo01 | 64.2% | 0.64 | 1,602 |
| nbo328977 | 4.4% | 0.04 | 362 |
| sea03 | 0.0% | 0.00 | 42 |
| sea04 | 0.0% | 0.00 | 35 |
| sea08 | 0.0% | 0.00 | 32 |
| tnr01 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 33 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **85.7%** | 49 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (85.7%) |
| [AS329437](https://asrank.caida.org/asns/329437) | VENNET SOLUTIONS LIMITED | **82.9%** | 240 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (82.9%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **81.6%** | 152 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (81.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **79.9%** | 790 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (79.9%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 48.6% | 179 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (25.7%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (22.3%), [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (0.6%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 10.3% | 203 | [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) (5.4%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (3.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.0%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 8.9% | 1,104 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (8.9%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.3% | 328 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.3%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 159 | -- |
| [AS36914](https://asrank.caida.org/asns/36914) | Kenya Education Network | 0.0% | 17 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,034 | KE | nbo01, nbo328977 |
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 99 | NL | ams54825 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 46 | NL | ams54825 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 40 | NL | ams54825 |
| [KIXP - Nairobi: Peering LAN](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi%3A%20Peering%20LAN) | 11 | KE | nbo328977 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 6 | GB | dub01 |

### October 2025

With a crossing rate of $f_{\text{IXP}} = 1,902 / 5,834 = 32.6\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 32.6% of tests cross at least one IXP (1,902 / 5,834)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 251 |
| ams11 | 0.0% | 0.00 | 90 |
| ams15830 | 100.0% | 1.00 | 138 |
| ams54825 | 77.1% | 0.77 | 35 |
| dfw02 | 0.0% | 0.00 | 26 |
| dfw03 | 0.0% | 0.00 | 30 |
| dfw08 | 0.0% | 0.00 | 30 |
| dfw12 | 0.0% | 0.00 | 4 |
| dfw15830 | 0.0% | 0.00 | 34 |
| dub01 | 100.0% | 1.00 | 10 |
| nbo01 | 63.4% | 0.63 | 2,669 |
| nbo328977 | 1.4% | 0.01 | 2,363 |
| nuq03 | 0.0% | 0.00 | 36 |
| nuq04 | 0.0% | 0.00 | 37 |
| nuq06 | 0.0% | 0.00 | 42 |
| nuq08 | 0.0% | 0.00 | 38 |
| tnr01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 8 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | **52.4%** | 82 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (52.4%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **50.2%** | 864 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (50.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 49.3% | 2,276 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (49.3%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | 45.9% | 183 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (45.9%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | 38.5% | 13 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (38.5%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | 26.5% | 151 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (26.5%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 18.8% | 223 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (14.3%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (4.5%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 14.7% | 558 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (14.7%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | 13.5% | 96 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (13.5%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 2.4% | 1,147 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.4%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.5% | 210 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.5%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 23 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,726 | KE | nbo01, nbo328977 |
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 82 | NL | ams15830, ams54825 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 43 | NL | ams15830, ams54825 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 40 | NL | ams15830, ams54825 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 10 | GB | dub01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | tnr01 |

### November 2025

With a crossing rate of $f_{\text{IXP}} = 1,546 / 4,029 = 38.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 38.4% of tests cross at least one IXP (1,546 / 4,029)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 106 |
| ams11 | 0.0% | 0.00 | 5 |
| ams15830 | 100.0% | 1.00 | 101 |
| ams396982 | 0.0% | 0.00 | 95 |
| arn396982 | 0.0% | 0.00 | 1 |
| ber02 | 100.0% | 1.00 | 1 |
| dfw02 | 0.0% | 0.00 | 1 |
| dfw03 | 0.0% | 0.00 | 3 |
| dfw08 | 0.0% | 0.00 | 3 |
| dfw15830 | 0.0% | 0.00 | 1 |
| dfw396982 | 0.0% | 0.00 | 4 |
| lhr04 | 0.0% | 0.00 | 1 |
| mil05 | 0.0% | 0.00 | 3 |
| mil06 | 0.0% | 0.00 | 3 |
| mil07 | 0.0% | 0.00 | 5 |
| nbo01 | 88.7% | 0.89 | 1,595 |
| nbo328977 | 0.0% | 0.00 | 1,627 |
| sof01 | 0.0% | 0.00 | 63 |
| sof02 | 0.0% | 0.00 | 57 |
| svg01 | 0.0% | 0.00 | 20 |
| tlv02 | 0.0% | 0.00 | 12 |
| waw02 | 100.0% | 1.00 | 30 |
| zrh02 | 0.0% | 0.00 | 292 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 1 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 49.4% | 2,532 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (49.4%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | 48.2% | 199 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (48.2%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | 45.8% | 144 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (45.8%) |
| [AS43350](https://asrank.caida.org/asns/43350) | NForce Entertainment B.V. | 41.4% | 162 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (41.4%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 19.0% | 163 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (19.0%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 10.0% | 341 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (10.0%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 0.0% | 102 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 82 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 80 | -- |
| [AS208172](https://asrank.caida.org/asns/208172) | Proton AG | 0.0% | 141 | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.0% | 82 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,414 | KE | nbo01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 67 | NL | ams15830 |
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 34 | NL | ams15830 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 31 | DE | ber02, waw02 |

### December 2025

With a crossing rate of $f_{\text{IXP}} = 1,707 / 2,948 = 57.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 57.9% of tests cross at least one IXP (1,707 / 2,948)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 36 |
| ams11 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 31 |
| ams396982 | 0.0% | 0.00 | 44 |
| dub01 | 100.0% | 1.00 | 5 |
| hnd02 | 0.0% | 0.00 | 127 |
| hnd07 | 0.0% | 0.00 | 4 |
| hnd396982 | 0.0% | 0.00 | 105 |
| hnd63770 | 99.0% | 0.99 | 99 |
| nbo01 | 76.7% | 0.77 | 2,052 |
| nbo328977 | 0.0% | 0.00 | 444 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 5 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **84.5%** | 1,520 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (84.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **76.5%** | 370 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (76.5%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 29.3% | 335 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (29.3%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 27.7% | 112 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (27.7%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 8.8% | 57 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (8.8%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 49 | -- |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.0% | 169 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 134 | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.0% | 197 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,573 | KE | nbo01 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 98 | JP | hnd63770 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 31 | NL | ams15830 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 5 | GB | dub01 |

### January 2026

With a crossing rate of $f_{\text{IXP}} = 2,998 / 4,666 = 64.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 64.3% of tests cross at least one IXP (2,998 / 4,666)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 163 |
| ams11 | 0.0% | 0.00 | 10 |
| ams15830 | 100.0% | 1.00 | 224 |
| ams396982 | 0.0% | 0.00 | 244 |
| dub01 | 100.0% | 1.00 | 20 |
| nbo01 | 76.6% | 0.77 | 3,596 |
| sof01 | 0.0% | 0.00 | 208 |
| sof02 | 0.0% | 0.00 | 200 |
| tnr01 | 100.0% | 1.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **100.0%** | 61 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 672 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda Ltd. | **100.0%** | 31 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | **99.6%** | 271 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.6%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.5%** | 1,559 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.5%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **86.9%** | 191 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (86.9%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 36.5% | 543 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (25.6%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (10.9%) |
| [AS212238](https://asrank.caida.org/asns/212238) | Datacamp Limited | 26.5% | 98 | [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) (26.5%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 18.0% | 111 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (18.0%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | 1.4% | 73 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.4%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.5% | 213 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.5%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.3% | 335 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.3%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 408 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 100 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2,753 | KE | nbo01 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 139 | NL | ams15830 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 59 | NL | ams15830 |
| [Equinix Amsterdam: Equinix IX - AM Metro](https://www.peeringdb.com/search?q=Equinix%20Amsterdam%3A%20Equinix%20IX%20-%20AM%20Metro) | 26 | NL | ams15830 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 20 | GB | dub01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1 | ZA | tnr01 |

### February 2026

A crossing rate this high ($f_{\text{IXP}} = 2,835 / 3,369 = 84.1\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 84.1% of tests cross at least one IXP (2,835 / 3,369)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 84.1% | 0.84 | 3,367 |
| tnr01 | 100.0% | 1.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **100.0%** | 505 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 393 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 12 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | **100.0%** | 150 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 73 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.5%** | 1,640 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.1%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | 39.8% | 176 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (39.8%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 0.0% | 81 | -- |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 148 | -- |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.0% | 29 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 6 | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.0% | 156 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2,833 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | ZA | tnr01 |

### March 2026

A crossing rate this high ($f_{\text{IXP}} = 3,813 / 4,467 = 85.4\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 85.4% of tests cross at least one IXP (3,813 / 4,467)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 85.4% | 0.85 | 4,467 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **100.0%** | 266 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **100.0%** | 9 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | **100.0%** | 243 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 75 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.5%** | 1,980 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **98.9%** | 1,007 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.9%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **97.8%** | 134 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (97.8%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **89.1%** | 64 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (89.1%) |
| [AS329101](https://asrank.caida.org/asns/329101) | Icon Fiber Solutions ltd | 43.2% | 148 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (43.2%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 1.9% | 103 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (1.9%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 0.0% | 117 | -- |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.0% | 12 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 14 | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.0% | 295 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 3,813 | KE | nbo01 |

### April 2026

A crossing rate this high ($f_{\text{IXP}} = 1,420 / 1,781 = 79.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 79.7% of tests cross at least one IXP (1,420 / 1,781)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dub01 | 100.0% | 1.00 | 8 |
| nbo01 | 79.6% | 0.80 | 1,773 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 97 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | **100.0%** | 78 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 119 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.7%** | 652 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (99.7%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **98.4%** | 61 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (98.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **69.9%** | 584 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (69.9%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 11.9% | 67 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (11.9%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 0.0% | 40 | -- |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 0.0% | 8 | -- |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 0.0% | 38 | -- |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.0% | 37 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,412 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 8 | GB | dub01 |

### May 2026

A crossing rate this high ($f_{\text{IXP}} = 9,347 / 11,402 = 82.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 82.0% of tests cross at least one IXP (9,347 / 11,402)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bog02 | 0.0% | 0.00 | 3 |
| bog05 | 0.0% | 0.00 | 4 |
| dub01 | 100.0% | 1.00 | 17 |
| nbo01 | 81.6% | 0.82 | 10,832 |
| tnr01 | 89.4% | 0.89 | 546 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **100.0%** | 142 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **99.8%** | 574 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.3%** | 3,855 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **96.0%** | 149 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.3%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **91.8%** | 4,947 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (86.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.2%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 13.8% | 174 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (9.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.0%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 10.2% | 645 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (7.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.3%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 6.7% | 30 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | 5.8% | 328 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.8%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 4.7% | 129 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 0.7% | 422 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.2%) |
| [AS21826](https://asrank.caida.org/asns/21826) | Corporación Telemic C.A. | 0.0% | 7 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 8,841 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 488 | ZA | tnr01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 18 | GB | dub01, nbo01 |

### June 2026

A crossing rate this high ($f_{\text{IXP}} = 74 / 91 = 81.3\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 81.3% of tests cross at least one IXP (74 / 91)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| nbo01 | 100.0% | 1.00 | 65 |
| tnr01 | 34.6% | 0.35 | 26 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | **100.0%** | 25 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | **100.0%** | 2 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 40 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329741](https://asrank.caida.org/asns/329741) | Dot Optimas Communications Limited | **100.0%** | 4 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 15.0% | 20 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (15.0%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 65 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 9 | ZA | tnr01 |

### July 2026

A crossing rate this high ($f_{\text{IXP}} = 32,805 / 42,033 = 78.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 78.0% of tests cross at least one IXP (32,805 / 42,033)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 1 |
| ams15830 | 0.0% | 0.00 | 1 |
| ams396982 | 0.0% | 0.00 | 1 |
| mpm02 | 0.0% | 0.00 | 2 |
| nbo01 | 77.2% | 0.77 | 39,878 |
| tnr01 | 93.3% | 0.94 | 2,150 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | **100.0%** | 362 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.6%) |
| [AS329409](https://asrank.caida.org/asns/329409) | JIJI FIBER LTD | **100.0%** | 84 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.0%) |
| [AS329422](https://asrank.caida.org/asns/329422) | SAFHOME FIBRE LIMITED | **100.0%** | 1 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 272 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.0%) |
| [AS328856](https://asrank.caida.org/asns/328856) | VIJIJI CONNECT LIMITED | **99.9%** | 1,970 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | **99.9%** | 1,939 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.5%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **99.8%** | 587 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.1%) |
| [AS328987](https://asrank.caida.org/asns/328987) | Lime Emerging Solutions Limited | **99.6%** | 470 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.2%** | 20,093 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.8%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **98.3%** | 295 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (91.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.8%) |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | **97.5%** | 161 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **93.7%** | 6,159 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (87.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.2%) |
| [AS329741](https://asrank.caida.org/asns/329741) | Dot Optimas Communications Limited | **65.8%** | 509 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (61.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.3%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | 30.2% | 749 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (15.2%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (9.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.5%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 8.3% | 3,550 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (4.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.6%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 7.0% | 243 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.0%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 6.8% | 309 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.5%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.3%) |
| [AS328835](https://asrank.caida.org/asns/328835) | Easy BroadBand Limited | 4.5% | 156 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.5%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 4.0% | 859 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.0%) |
| [AS329029](https://asrank.caida.org/asns/329029) | Mymanga Networks | 2.9% | 478 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.9%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 1.2% | 2,787 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.1%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (0.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 30,685 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,006 | ZA | tnr01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 114 | GB | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 12 | ZA | tnr01 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 30,899 / 35,555 = 86.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 86.9% of tests cross at least one IXP (30,899 / 35,555)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 2 |
| ams15830 | 0.0% | 0.00 | 1 |
| ams396982 | 0.0% | 0.00 | 1 |
| mpm02 | 100.0% | 1.00 | 3 |
| nbo01 | 86.6% | 0.87 | 33,775 |
| tnr01 | 93.7% | 0.94 | 1,773 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **100.0%** | 1,002 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.6%) |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | **100.0%** | 255 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.3%) |
| [AS15808](https://asrank.caida.org/asns/15808) | ACCESSKENYA GROUP LTD is an ISP se. | **100.0%** | 16 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.2%) |
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **100.0%** | 5 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS328271](https://asrank.caida.org/asns/328271) | Syokinet Solutions Limited | **100.0%** | 1 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | **100.0%** | 149 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS328856](https://asrank.caida.org/asns/328856) | VIJIJI CONNECT LIMITED | **100.0%** | 1,413 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.8%) |
| [AS328987](https://asrank.caida.org/asns/328987) | Lime Emerging Solutions Limited | **100.0%** | 313 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%) |
| [AS329177](https://asrank.caida.org/asns/329177) | Pepea Internet Limited | **100.0%** | 79 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.1%) |
| [AS329192](https://asrank.caida.org/asns/329192) | Optinode Group LLP | **100.0%** | 440 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.9%) |
| [AS329198](https://asrank.caida.org/asns/329198) | CELCOM NETWORKS LIMITED | **100.0%** | 272 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.6%) |
| [AS329341](https://asrank.caida.org/asns/329341) | Tatu Telecom Company SEZ Limited | **100.0%** | 2 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (100.0%) |
| [AS329422](https://asrank.caida.org/asns/329422) | SAFHOME FIBRE LIMITED | **100.0%** | 235 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.0%) |
| [AS329437](https://asrank.caida.org/asns/329437) | VENNET SOLUTIONS LIMITED | **100.0%** | 206 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.9%) |
| [AS329497](https://asrank.caida.org/asns/329497) | Avitech Solutions LTD | **100.0%** | 334 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.6%) |
| [AS329504](https://asrank.caida.org/asns/329504) | Vilcom Networks Limited | **100.0%** | 665 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.3%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **100.0%** | 1,156 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.8%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.9%** | 14,755 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.0%) |
| [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | **99.9%** | 1,583 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.7%** | 5,479 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.4%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **99.0%** | 292 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.8%) |
| [AS329715](https://asrank.caida.org/asns/329715) | BENJILINK LIMITED | **96.8%** | 497 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.2%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | **78.8%** | 1,398 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (78.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.6%) |
| [AS329660](https://asrank.caida.org/asns/329660) | Asatel Technologies LTD | **77.7%** | 278 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (74.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.6%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | 36.9% | 545 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (32.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 9.6% | 1,869 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (6.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.8%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 5.5% | 1,244 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.5%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 5.4% | 147 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%) |
| [AS329029](https://asrank.caida.org/asns/329029) | Mymanga Networks | 4.9% | 143 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.9%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 4.7% | 193 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS329741](https://asrank.caida.org/asns/329741) | Dot Optimas Communications Limited | 4.4% | 249 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.4%) |
| [AS328835](https://asrank.caida.org/asns/328835) | Easy BroadBand Limited | 3.6% | 84 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.2%) |
| [AS36914](https://asrank.caida.org/asns/36914) | Kenya Education Network | 0.0% | 256 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 28,849 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,664 | ZA | mpm02, nbo01, tnr01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 206 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 180 | GB | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1 | ZA | mpm02 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 44,913 / 53,959 = 83.2\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 83.2% of tests cross at least one IXP (44,913 / 53,959)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 1 |
| ams396982 | 0.0% | 0.00 | 4 |
| mpm02 | 100.0% | 1.00 | 4 |
| nbo01 | 82.6% | 0.83 | 51,358 |
| tlv03 | 0.0% | 0.00 | 1 |
| tnr01 | 95.8% | 0.96 | 2,589 |
| waw03 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | **100.0%** | 1,695 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.1%) |
| [AS37027](https://asrank.caida.org/asns/37027) | Simbanet (T) Limited | **100.0%** | 23 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (87.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (13.0%) |
| [AS328475](https://asrank.caida.org/asns/328475) | AFRIQ NETWORK SOLUTIONS LIMITED | **100.0%** | 20 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | **100.0%** | 33 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.1%) |
| [AS328856](https://asrank.caida.org/asns/328856) | VIJIJI CONNECT LIMITED | **100.0%** | 759 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.8%) |
| [AS329198](https://asrank.caida.org/asns/329198) | CELCOM NETWORKS LIMITED | **100.0%** | 38 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.9%) |
| [AS329255](https://asrank.caida.org/asns/329255) | Telcoptics Solutions Ltd | **100.0%** | 553 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.0%) |
| [AS329261](https://asrank.caida.org/asns/329261) | NEXT THING NETWORKS Limited | **100.0%** | 160 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.8%) |
| [AS329422](https://asrank.caida.org/asns/329422) | SAFHOME FIBRE LIMITED | **100.0%** | 946 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.8%) |
| [AS329437](https://asrank.caida.org/asns/329437) | VENNET SOLUTIONS LIMITED | **100.0%** | 13 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS329497](https://asrank.caida.org/asns/329497) | Avitech Solutions LTD | **100.0%** | 363 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **100.0%** | 534 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.3%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 176 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS329715](https://asrank.caida.org/asns/329715) | BENJILINK LIMITED | **100.0%** | 331 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.6%) |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | **99.7%** | 336 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.9%) |
| [AS329192](https://asrank.caida.org/asns/329192) | Optinode Group LLP | **99.7%** | 603 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.1%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.1%** | 18,772 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.0%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **99.1%** | 1,373 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.0%** | 15,332 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.5%) |
| [AS329556](https://asrank.caida.org/asns/329556) | Newworks Limited | **92.3%** | 13 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.3%) |
| [AS328987](https://asrank.caida.org/asns/328987) | Lime Emerging Solutions Limited | **85.5%** | 166 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (80.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%) |
| [AS329630](https://asrank.caida.org/asns/329630) | Tego Networks LTD | **58.7%** | 821 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (58.7%) |
| [AS329504](https://asrank.caida.org/asns/329504) | Vilcom Networks Limited | **57.5%** | 668 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (52.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.6%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 50.0% | 2 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (50.0%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 45.3% | 3,357 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (41.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.7%) |
| [AS329660](https://asrank.caida.org/asns/329660) | Asatel Technologies LTD | 40.4% | 399 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (30.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (9.5%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | 19.7% | 422 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (17.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.6%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 13.3% | 1,829 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (9.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.8%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 4.7% | 86 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 4.3% | 1,378 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.3%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 4.2% | 1,816 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%) |
| [AS328835](https://asrank.caida.org/asns/328835) | Easy BroadBand Limited | 4.0% | 125 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.0%) |
| [AS329741](https://asrank.caida.org/asns/329741) | Dot Optimas Communications Limited | 3.5% | 434 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.5%) |
| [AS329703](https://asrank.caida.org/asns/329703) | WEKKITECH LIMITED | 2.3% | 177 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.3%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | 0.0% | 1 | -- |
| [AS36914](https://asrank.caida.org/asns/36914) | Kenya Education Network | 0.0% | 205 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 42,232 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,483 | ZA | mpm02, tnr01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 123 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 72 | GB | nbo01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 2 | ZA | mpm02 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 1 | NL | ams15830 |

### October 2026

A crossing rate this high ($f_{\text{IXP}} = 54,605 / 66,971 = 81.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 81.5% of tests cross at least one IXP (54,605 / 66,971)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 1 |
| lhr04 | 0.0% | 0.00 | 1 |
| mpm02 | 100.0% | 1.00 | 8 |
| nbo01 | 80.6% | 0.81 | 63,520 |
| tnr01 | 98.5% | 0.99 | 3,440 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **100.0%** | 10 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (100.0%) |
| [AS60171](https://asrank.caida.org/asns/60171) | AFR-IX TELECOM S.L. | **100.0%** | 180 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.0%) |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | **100.0%** | 286 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%) |
| [AS329198](https://asrank.caida.org/asns/329198) | CELCOM NETWORKS LIMITED | **100.0%** | 186 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.5%) |
| [AS329422](https://asrank.caida.org/asns/329422) | SAFHOME FIBRE LIMITED | **100.0%** | 1,240 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.2%) |
| [AS329497](https://asrank.caida.org/asns/329497) | Avitech Solutions LTD | **100.0%** | 297 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%), [LINX Nairobi](https://www.peeringdb.com/search?q=LINX%20Nairobi) (0.7%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **100.0%** | 569 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.0%) |
| [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | **99.9%** | 1,457 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.0%) |
| [AS329715](https://asrank.caida.org/asns/329715) | BENJILINK LIMITED | **99.8%** | 596 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS329192](https://asrank.caida.org/asns/329192) | Optinode Group LLP | **99.6%** | 491 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | **99.3%** | 300 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.0%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **98.8%** | 325 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.8%) |
| [AS328856](https://asrank.caida.org/asns/328856) | VIJIJI CONNECT LIMITED | **96.4%** | 669 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (89.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.9%) |
| [AS328734](https://asrank.caida.org/asns/328734) | Blue Streak Horizons Net Limited | **95.7%** | 70 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (90.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **94.5%** | 37,988 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (89.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.0%) |
| [AS329630](https://asrank.caida.org/asns/329630) | Tego Networks LTD | **93.0%** | 742 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **83.2%** | 10,740 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (77.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.4%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.0%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **83.1%** | 1,172 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (78.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.4%) |
| [AS329437](https://asrank.caida.org/asns/329437) | VENNET SOLUTIONS LIMITED | **82.9%** | 187 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (80.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.7%) |
| [AS329660](https://asrank.caida.org/asns/329660) | Asatel Technologies LTD | **51.5%** | 330 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (46.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.8%) |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 50.0% | 2 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (50.0%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 21.0% | 1,999 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (16.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.3%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | 14.7% | 484 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.4%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (7.2%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | 12.8% | 3,675 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (7.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.1%) |
| [AS328835](https://asrank.caida.org/asns/328835) | Easy BroadBand Limited | 11.5% | 87 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.0%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (2.3%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (1.1%) |
| [AS329504](https://asrank.caida.org/asns/329504) | Vilcom Networks Limited | 9.4% | 700 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (6.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | 7.7% | 13 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.7%) |
| [AS328987](https://asrank.caida.org/asns/328987) | Lime Emerging Solutions Limited | 6.7% | 30 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.3%), [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (3.3%) |
| [AS329741](https://asrank.caida.org/asns/329741) | Dot Optimas Communications Limited | 6.3% | 349 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.3%) |
| [AS329373](https://asrank.caida.org/asns/329373) | TECHNOBIZ BUSINESS SOLUTIONS LIMIT. | 5.7% | 35 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS37129](https://asrank.caida.org/asns/37129) | Rasmilink | 5.6% | 18 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.6%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 4.4% | 428 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.4%) |
| [AS329703](https://asrank.caida.org/asns/329703) | WEKKITECH LIMITED | 3.9% | 308 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.9%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 3.8% | 888 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.8%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 3.5% | 114 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.5%) |
| [AS62651](https://asrank.caida.org/asns/62651) | Strong Technology, LLC. | 0.0% | 5 | -- |
| [AS328475](https://asrank.caida.org/asns/328475) | AFRIQ NETWORK SOLUTIONS LIMITED | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 51,015 | KE | nbo01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3,389 | ZA | tnr01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 154 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 35 | GB | nbo01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 8 | ZA | mpm02 |
| [LINX Nairobi](https://www.peeringdb.com/search?q=LINX%20Nairobi) | 2 | KE | nbo01 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 1 | NL | nbo01 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 1 | NL | ams15830 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 27,348 / 31,576 = 86.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 86.6% of tests cross at least one IXP (27,348 / 31,576)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 1 |
| ams15830 | 100.0% | 1.00 | 1 |
| ams396982 | 0.0% | 0.00 | 8 |
| doh03 | 17.6% | 0.18 | 17 |
| jnb01 | 62.0% | 0.62 | 71 |
| jnb03 | 0.0% | 0.00 | 12 |
| lga06 | 100.0% | 1.00 | 1 |
| mpm02 | 100.0% | 1.00 | 1 |
| nbo01 | 86.1% | 0.86 | 29,634 |
| svg01 | 100.0% | 1.00 | 1 |
| tnr01 | 98.0% | 0.98 | 1,829 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37219](https://asrank.caida.org/asns/37219) | Information and Communications Tec. | **100.0%** | 31 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.5%) |
| [AS60171](https://asrank.caida.org/asns/60171) | AFR-IX TELECOM S.L. | **100.0%** | 35 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS328987](https://asrank.caida.org/asns/328987) | Lime Emerging Solutions Limited | **100.0%** | 7 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (85.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.3%) |
| [AS329198](https://asrank.caida.org/asns/329198) | CELCOM NETWORKS LIMITED | **100.0%** | 273 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.0%) |
| [AS329422](https://asrank.caida.org/asns/329422) | SAFHOME FIBRE LIMITED | **100.0%** | 276 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.9%) |
| [AS329437](https://asrank.caida.org/asns/329437) | VENNET SOLUTIONS LIMITED | **100.0%** | 102 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (96.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.9%) |
| [AS329497](https://asrank.caida.org/asns/329497) | Avitech Solutions LTD | **100.0%** | 215 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.9%) |
| [AS329504](https://asrank.caida.org/asns/329504) | Vilcom Networks Limited | **100.0%** | 239 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (97.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.9%) |
| [AS329535](https://asrank.caida.org/asns/329535) | ONSITE AFRICA LIMITED | **100.0%** | 106 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.7%) |
| [AS329656](https://asrank.caida.org/asns/329656) | Skysurf Limited | **100.0%** | 68 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.9%) |
| [AS328856](https://asrank.caida.org/asns/328856) | VIJIJI CONNECT LIMITED | **99.8%** | 550 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.2%) |
| [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | **99.8%** | 520 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.4%) |
| [AS329715](https://asrank.caida.org/asns/329715) | BENJILINK LIMITED | **99.8%** | 487 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (94.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.9%) |
| [AS329192](https://asrank.caida.org/asns/329192) | Optinode Group LLP | **99.8%** | 422 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (90.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.7%), [NIX1](https://www.peeringdb.com/search?q=NIX1) (0.2%) |
| [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | **99.3%** | 17,206 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (93.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.6%), [Equinix Amsterdam](https://www.peeringdb.com/search?q=Equinix%20Amsterdam) (0.0%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.0%) |
| [AS327972](https://asrank.caida.org/asns/327972) | Mawingu Networks Ltd | **99.2%** | 2,979 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.0%) |
| [AS329660](https://asrank.caida.org/asns/329660) | Asatel Technologies LTD | **97.0%** | 504 | [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) (89.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.5%) |
| [AS15808](https://asrank.caida.org/asns/15808) | ACCESSKENYA GROUP LTD is an ISP se. | **96.7%** | 30 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (83.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (13.3%) |
| [AS15399](https://asrank.caida.org/asns/15399) | Wananchi Group (Kenya) Limited | **96.4%** | 251 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (92.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.6%) |
| [AS329630](https://asrank.caida.org/asns/329630) | Tego Networks LTD | **95.9%** | 589 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (95.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.3%) |
| [AS12455](https://asrank.caida.org/asns/12455) | Kenyan Post & Telecommunications C. | **93.4%** | 851 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (86.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.2%) |
| [AS328490](https://asrank.caida.org/asns/328490) | Unwired Communications Limited | **90.5%** | 84 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (86.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.6%) |
| [AS328734](https://asrank.caida.org/asns/328734) | Blue Streak Horizons Net Limited | **87.8%** | 41 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (80.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.3%) |
| [AS329254](https://asrank.caida.org/asns/329254) | TRUTH WIRELESS LIMITED | **69.8%** | 215 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (64.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.1%) |
| [AS328331](https://asrank.caida.org/asns/328331) | POA INTERNET KENYA LIMITED | **53.8%** | 279 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (40.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.8%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (6.1%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (0.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 44.9% | 2,613 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (37.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.3%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.0%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.0%) |
| [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | 21.2% | 913 | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) (16.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.9%) |
| [AS37061](https://asrank.caida.org/asns/37061) | Safaricom Limited | 10.1% | 89 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.1%) |
| [AS329373](https://asrank.caida.org/asns/329373) | TECHNOBIZ BUSINESS SOLUTIONS LIMIT. | 7.3% | 55 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.3%) |
| [AS329741](https://asrank.caida.org/asns/329741) | Dot Optimas Communications Limited | 6.1% | 380 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.1%) |
| [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | 4.8% | 63 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.8%) |
| [AS329452](https://asrank.caida.org/asns/329452) | Alwen Networks Co. Limited | 4.7% | 729 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.7%) |
| [AS36866](https://asrank.caida.org/asns/36866) | Jamii Telecommunications Limited | 4.3% | 234 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (4.3%) |
| [AS329703](https://asrank.caida.org/asns/329703) | WEKKITECH LIMITED | 3.2% | 31 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (3.2%) |
| [AS36914](https://asrank.caida.org/asns/36914) | Kenya Education Network | 0.0% | 95 | -- |
| [AS37129](https://asrank.caida.org/asns/37129) | Rasmilink | 0.0% | 7 | -- |
| [AS49981](https://asrank.caida.org/asns/49981) | WorldStream B.V. | 0.0% | 1 | -- |
| [AS329341](https://asrank.caida.org/asns/329341) | Tatu Telecom Company SEZ Limited | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 25,044 | KE | nbo01, tnr01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,825 | ZA | jnb01, nbo01, tnr01 |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 451 | KE | nbo01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 17 | GB | nbo01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 8 | ZA | jnb01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 5 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 3 | DE | doh03 |
| [Equinix Amsterdam](https://www.peeringdb.com/search?q=Equinix%20Amsterdam) | 1 | NL | ams15830 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 1 | NL | lga06 |
| [NIX1](https://www.peeringdb.com/search?q=NIX1) | 1 | NO | svg01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1 | ZA | jnb01 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 72.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 72.2% **DOMINANT** | 627 |
| RU | 20.0% | 174 |
| DE | 7.8% | 68 |
| HK | 0.2% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 80.0% **DOMINANT** | 695 |
| MU | 46.6% | 405 |
| US | 31.9% | 277 |
| RU | 20.0% | 174 |
| GB | 19.2% | 167 |
| HK | 6.3% | 55 |

**Local paths crossing foreign countries:** 413 / 4,000 (10.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### February 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 814 |
| GB | 0.7% | 6 |
| FR | 0.5% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 814 |
| MU | 72.9% **DOMINANT** | 593 |
| US | 42.4% | 345 |
| GB | 27.1% | 221 |

**Local paths crossing foreign countries:** 826 / 15,869 (5.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### March 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 98.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.6% **DOMINANT** | 1,017 |
| GB | 0.7% | 7 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.6% **DOMINANT** | 1,017 |
| MU | 83.0% **DOMINANT** | 856 |
| US | 42.1% | 434 |
| GB | 17.0% | 175 |

**Local paths crossing foreign countries:** 42 / 24,096 (0.2%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### April 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 100.0% **DOMINANT** | 4 |
| ZA | 100.0% **DOMINANT** | 4 |
| US | 50.0% | 2 |

**Local paths crossing foreign countries:** 48 / 13,096 (0.4%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### May 2025

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 26 |
| DE | 30.8% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 26 |
| MU | 69.2% **DOMINANT** | 18 |
| US | 23.1% | 6 |

**Local paths crossing foreign countries:** 6 / 25,043 (0.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### June 2025

By IP geolocation, **CZ** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CZ | 100.0% **DOMINANT** | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 3 |

**Local paths crossing foreign countries:** 121 / 23,089 (0.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### July 2025

By IP geolocation, **US** is the most common transit country (25.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 25.5% | 1,190 |
| GB | 22.5% | 1,049 |
| SE | 15.9% | 739 |
| JP | 13.4% | 622 |
| RO | 8.8% | 408 |
| DE | 5.0% | 231 |
| CZ | 4.6% | 216 |
| AT | 2.6% | 121 |
| ZA | 0.8% | 36 |
| NL | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| SE | 33.3% | 1,553 |
| GB | 33.0% | 1,537 |
| EU | 30.4% | 1,415 |
| US | 11.4% | 532 |
| RO | 8.7% | 405 |
| NL | 0.8% | 36 |
| IT | 0.2% | 10 |
| ES | 0.0% | 1 |
| MU | 0.0% | 1 |
| ZA | 0.0% | 1 |

**Local paths crossing foreign countries:** 2,018 / 25,017 (8.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### August 2025

By IP geolocation, **US** is the most common transit country (24.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 24.8% | 301 |
| GB | 23.8% | 289 |
| CZ | 16.5% | 201 |
| JP | 11.9% | 145 |
| SE | 11.3% | 137 |
| DE | 3.0% | 36 |
| FR | 1.2% | 15 |
| ZA | 0.2% | 2 |
| NL | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 47.8% | 581 |
| US | 26.3% | 320 |
| SE | 22.0% | 267 |
| EU | 15.3% | 186 |
| NL | 1.3% | 16 |
| ZA | 0.1% | 1 |
| MU | 0.1% | 1 |
| IT | 0.1% | 1 |

**Local paths crossing foreign countries:** 144 / 2,462 (5.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### September 2025

By IP geolocation, **CZ** is the most common transit country (28.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CZ | 28.5% | 368 |
| GB | 20.8% | 268 |
| US | 17.9% | 231 |
| JP | 9.2% | 119 |
| DE | 4.1% | 53 |
| SE | 2.2% | 28 |
| FR | 0.5% | 7 |
| CA | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 68.1% **DOMINANT** | 879 |
| US | 16.0% | 207 |
| SE | 11.9% | 154 |
| EU | 7.0% | 90 |
| NL | 0.5% | 6 |

**Local paths crossing foreign countries:** 25 / 1,964 (1.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### October 2025

By IP geolocation, **CZ** is the most common transit country (24.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CZ | 24.6% | 197 |
| GB | 23.3% | 187 |
| US | 21.6% | 173 |
| DE | 6.7% | 54 |
| ZA | 1.4% | 11 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 56.4% **DOMINANT** | 452 |
| EU | 31.3% | 251 |
| US | 14.2% | 114 |
| SE | 6.1% | 49 |
| NL | 1.2% | 10 |
| MU | 0.1% | 1 |
| MW | 0.1% | 1 |

**Local paths crossing foreign countries:** 443 / 5,032 (8.8%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2025

By IP geolocation, **CZ** is the most common transit country (30.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CZ | 30.5% | 246 |
| RO | 18.2% | 147 |
| NO | 15.0% | 121 |
| US | 12.5% | 101 |
| DE | 11.5% | 93 |
| AT | 7.1% | 57 |
| GB | 5.8% | 47 |
| SE | 3.8% | 31 |
| SG | 2.6% | 21 |
| FR | 2.0% | 16 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 58.1% **DOMINANT** | 469 |
| GB | 30.2% | 244 |
| RO | 18.8% | 152 |
| SE | 16.1% | 130 |
| EU | 13.6% | 110 |
| CH | 4.5% | 36 |
| NL | 0.2% | 2 |

**Local paths crossing foreign countries:** 505 / 3,222 (15.7%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### December 2025

By IP geolocation, **CZ** is the most common transit country (24.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| CZ | 24.1% | 109 |
| US | 6.9% | 31 |
| GB | 1.1% | 5 |
| FR | 1.1% | 5 |
| ZA | 1.1% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 51.8% **DOMINANT** | 234 |
| US | 35.8% | 162 |
| EU | 8.0% | 36 |
| NL | 1.1% | 5 |

**Local paths crossing foreign countries:** 36 / 2,496 (1.4%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### January 2026

By IP geolocation, **RO** is the most common transit country (38.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RO | 38.1% | 408 |
| US | 20.9% | 224 |
| AT | 18.7% | 200 |
| GB | 17.3% | 185 |
| CZ | 2.2% | 24 |
| FR | 1.9% | 20 |
| ZA | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 42.8% | 458 |
| RO | 38.1% | 408 |
| SE | 18.7% | 200 |
| EU | 15.2% | 163 |
| GB | 5.0% | 54 |
| NL | 1.9% | 20 |
| MU | 0.1% | 1 |

**Local paths crossing foreign countries:** 0 / 3,596 (0.0%)


### February 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 100.0% **DOMINANT** | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 100.0% **DOMINANT** | 2 |

**Local paths crossing foreign countries:** 2 / 3,367 (0.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### March 2026


**Local paths crossing foreign countries:** 6 / 4,467 (0.1%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### April 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 100.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 8 |
| FR | 100.0% **DOMINANT** | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 100.0% **DOMINANT** | 8 |
| NL | 100.0% **DOMINANT** | 8 |

**Local paths crossing foreign countries:** 12 / 1,773 (0.7%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### May 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 91.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 91.1% **DOMINANT** | 519 |
| US | 31.2% | 178 |
| MU | 15.4% | 88 |
| GB | 11.9% | 68 |
| FR | 6.7% | 38 |
| NL | 1.9% | 11 |
| VE | 1.2% | 7 |
| ES | 0.7% | 4 |
| TZ | 0.4% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 54.6% **DOMINANT** | 311 |
| ZA | 51.4% **DOMINANT** | 293 |
| GB | 47.9% | 273 |
| MU | 40.4% | 230 |
| RW | 13.9% | 79 |
| MW | 8.1% | 46 |
| NL | 3.0% | 17 |
| FR | 2.6% | 15 |
| ES | 1.2% | 7 |
| VE | 1.2% | 7 |

**Local paths crossing foreign countries:** 41 / 10,832 (0.4%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### June 2026

By IP geolocation, **GB** is the dominant transit country, appearing in 65.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| GB | 65.4% **DOMINANT** | 17 |
| ZA | 61.5% **DOMINANT** | 16 |
| FR | 46.2% | 12 |
| US | 38.5% | 10 |
| MU | 11.5% | 3 |
| UG | 3.8% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 80.8% **DOMINANT** | 21 |
| US | 65.4% **DOMINANT** | 17 |
| GB | 19.2% | 5 |
| MU | 15.4% | 4 |

**Local paths crossing foreign countries:** 0 / 65 (0.0%)


### July 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 96.5% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 96.5% **DOMINANT** | 2,079 |
| US | 32.3% | 696 |
| TZ | 24.4% | 525 |
| GB | 6.5% | 139 |
| FR | 3.8% | 81 |
| CN | 1.9% | 41 |
| HK | 1.8% | 38 |
| MU | 1.8% | 38 |
| ES | 1.6% | 34 |
| NL | 1.6% | 34 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 56.8% **DOMINANT** | 1,223 |
| ZA | 33.3% | 717 |
| US | 25.4% | 547 |
| GB | 20.3% | 437 |
| RW | 14.2% | 307 |
| MW | 7.7% | 166 |
| HK | 7.3% | 158 |
| ES | 1.6% | 34 |
| FR | 0.3% | 7 |
| EU | 0.0% | 1 |

**Local paths crossing foreign countries:** 1,717 / 39,878 (4.3%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### August 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 96.1% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 96.1% **DOMINANT** | 1,711 |
| TZ | 25.1% | 447 |
| US | 24.8% | 442 |
| GB | 6.2% | 111 |
| FR | 6.1% | 109 |
| UG | 1.5% | 27 |
| ES | 0.5% | 9 |
| NL | 0.4% | 8 |
| IT | 0.1% | 1 |
| MZ | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 58.5% **DOMINANT** | 1,041 |
| ZA | 33.7% | 599 |
| US | 25.8% | 460 |
| GB | 20.3% | 361 |
| MW | 10.4% | 186 |
| HK | 6.1% | 108 |
| ES | 1.1% | 20 |
| FR | 0.4% | 8 |
| BE | 0.3% | 5 |
| EU | 0.1% | 2 |

**Local paths crossing foreign countries:** 195 / 33,775 (0.6%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### September 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 96.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 96.8% **DOMINANT** | 2,518 |
| US | 34.8% | 906 |
| GB | 3.6% | 94 |
| FR | 3.6% | 93 |
| UG | 1.3% | 33 |
| TZ | 0.8% | 22 |
| NG | 0.8% | 21 |
| NL | 0.4% | 10 |
| SE | 0.3% | 9 |
| MZ | 0.2% | 6 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 47.6% | 1,238 |
| GB | 36.8% | 956 |
| US | 35.7% | 929 |
| ZA | 32.6% | 849 |
| MW | 5.2% | 134 |
| HK | 2.7% | 71 |
| ES | 0.6% | 15 |
| FR | 0.3% | 9 |
| TZ | 0.1% | 3 |
| RW | 0.1% | 2 |

**Local paths crossing foreign countries:** 2,073 / 51,358 (4.0%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### October 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 98.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 98.9% **DOMINANT** | 3,414 |
| US | 31.7% | 1,093 |
| NG | 2.1% | 71 |
| GB | 1.5% | 51 |
| FR | 0.8% | 27 |
| MW | 0.3% | 10 |
| MU | 0.3% | 9 |
| UG | 0.2% | 8 |
| TZ | 0.2% | 8 |
| MZ | 0.2% | 8 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 66.8% **DOMINANT** | 2,305 |
| GB | 22.1% | 761 |
| US | 17.7% | 611 |
| ZA | 7.2% | 249 |
| RW | 4.1% | 140 |
| HK | 2.1% | 74 |
| ES | 0.6% | 22 |
| EU | 0.1% | 2 |
| FR | 0.1% | 2 |
| IN | 0.0% | 1 |

**Local paths crossing foreign countries:** 1,533 / 63,520 (2.4%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


### November 2026

By IP geolocation, **ZA** is the dominant transit country, appearing in 93.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 93.0% **DOMINANT** | 1,806 |
| US | 25.0% | 485 |
| FR | 2.0% | 38 |
| GB | 1.5% | 30 |
| DE | 0.2% | 3 |
| PT | 0.1% | 2 |
| NL | 0.1% | 2 |
| SE | 0.1% | 1 |
| CN | 0.1% | 1 |
| DJ | 0.1% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RW | 47.7% | 926 |
| GB | 20.3% | 395 |
| MU | 17.6% | 342 |
| US | 13.2% | 257 |
| ZA | 8.9% | 172 |
| HK | 3.9% | 76 |
| ES | 0.3% | 6 |
| FR | 0.1% | 2 |
| EU | 0.1% | 1 |

**Local paths crossing foreign countries:** 134 / 29,634 (0.5%). Even nominally domestic paths sometimes egress to a foreign country before returning, a phenomenon known as tromboning, which adds unnecessary latency and exposes local traffic to foreign jurisdictions.


---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from KE is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

869 of 869 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MZ` | 71.9% | 625 |
| `KE -> RU -> FI` | 18.4% | 160 |
| `KE -> DE -> MZ` | 7.8% | 68 |
| `KE -> RU -> SE` | 1.6% | 14 |
| `KE -> HK -> ZA -> MZ` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 72.2% | 627 |
| KE → ZA | 71.9% | 625 |
| KE → RU | 20.0% | 174 |
| RU → FI | 18.4% | 160 |
| KE → DE | 7.8% | 68 |
| DE → MZ | 7.8% | 68 |
| RU → SE | 1.6% | 14 |
| KE → HK | 0.2% | 2 |
| HK → ZA | 0.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MZ | 695 | 2 | ZA (90%) **gated** | -- |
| ZA | 627 | 2 | KE (100%) *(first hop)* | -- |
| RU | 174 | 1 | KE (100%) *(first hop)* | -- |
| FI | 160 | 1 | RU (100%) **gated** | RU |
| DE | 68 | 1 | KE (100%) *(first hop)* | -- |
| SE | 14 | 1 | RU (100%) **gated** | RU |
| HK | 2 | 1 | KE (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (90%), **FI** behind **RU** (100%), **SE** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

814 of 814 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MZ` | 99.3% | 808 |
| `KE -> GB -> FR -> ZA -> MZ` | 0.5% | 4 |
| `KE -> GB -> ZA -> MZ` | 0.2% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MZ | 100.0% | 814 |
| KE → ZA | 99.3% | 808 |
| KE → GB | 0.7% | 6 |
| GB → FR | 0.5% | 4 |
| FR → ZA | 0.5% | 4 |
| GB → ZA | 0.2% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 814 | 3 | KE (99%) *(first hop)* | -- |
| MZ | 814 | 1 | ZA (100%) **gated** | ZA |
| GB | 6 | 1 | KE (100%) *(first hop)* | -- |
| FR | 4 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **MZ** behind **ZA** (100%), **FR** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

1,031 of 1,031 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MZ` | 98.0% | 1,010 |
| `KE -> ZA` | 1.4% | 14 |
| `KE -> GB -> ZA -> MZ` | 0.7% | 7 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 99.3% | 1,024 |
| ZA → MZ | 98.6% | 1,017 |
| KE → GB | 0.7% | 7 |
| GB → ZA | 0.7% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,031 | 2 | KE (99%) *(first hop)* | -- |
| MZ | 1,017 | 1 | ZA (100%) **gated** | ZA |
| GB | 7 | 1 | KE (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

4 of 4 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MZ` | 100.0% | 4 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 100.0% | 4 |
| ZA → MZ | 100.0% | 4 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4 | 1 | KE (100%) *(first hop)* | -- |
| MZ | 4 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

26 of 26 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MZ**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MZ` | 69.2% | 18 |
| `KE -> ZA -> DE -> MZ` | 30.8% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 100.0% | 26 |
| ZA → MZ | 69.2% | 18 |
| ZA → DE | 30.8% | 8 |
| DE → MZ | 30.8% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 26 | 1 | KE (100%) *(first hop)* | -- |
| MZ | 26 | 2 | ZA (69%) | ZA |
| DE | 8 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **DE** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

3 of 3 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **CZ**, **US**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> CZ -> US` | 100.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → CZ | 100.0% | 3 |
| CZ → US | 100.0% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| CZ | 3 | 1 | KE (100%) *(first hop)* | -- |
| US | 3 | 1 | CZ (100%) **gated** | CZ |

Gated relationships found: **US** behind **CZ** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

4,659 of 4,659 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> NL` | 31.6% | 1,471 |
| `KE -> US -> NL` | 9.4% | 440 |
| `KE -> SE -> GB -> NL` | 8.1% | 376 |
| `KE -> SE -> US -> NL` | 7.8% | 363 |
| `KE -> JP -> US -> NL` | 7.1% | 331 |
| `KE -> GB -> NL` | 6.3% | 292 |
| `KE -> JP -> GB -> NL` | 6.2% | 291 |
| `KE -> RO -> BG` | 6.2% | 287 |
| `KE -> DE -> NL` | 5.0% | 231 |
| `KE -> CZ -> US` | 4.1% | 192 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → NL | 31.6% | 1,472 |
| US → NL | 24.3% | 1,134 |
| GB → NL | 21.8% | 1,014 |
| KE → SE | 15.9% | 739 |
| KE → US | 13.8% | 643 |
| KE → JP | 13.4% | 622 |
| KE → RO | 8.8% | 408 |
| SE → GB | 8.1% | 376 |
| SE → US | 7.8% | 363 |
| JP → US | 7.1% | 331 |
| KE → GB | 6.3% | 292 |
| JP → GB | 6.2% | 291 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NL | 3,875 | 5 | KE (38%) *(first hop)* | -- |
| US | 1,530 | 5 | KE (42%) *(first hop)* | -- |
| GB | 1,049 | 5 | SE (36%) | -- |
| SE | 739 | 1 | KE (100%) *(first hop)* | -- |
| JP | 622 | 1 | KE (100%) *(first hop)* | -- |
| RO | 408 | 1 | KE (100%) *(first hop)* | -- |
| BG | 408 | 2 | RO (70%) | RO |
| DE | 231 | 1 | KE (100%) *(first hop)* | -- |
| CZ | 216 | 1 | KE (100%) *(first hop)* | -- |
| AT | 121 | 1 | RO (100%) **gated** | RO |
| ZA | 36 | 1 | KE (100%) *(first hop)* | -- |
| IE | 35 | 1 | GB (100%) **gated** | GB, ZA |

Gated relationships found: **AT** behind **RO** (100%), **IE** behind **GB** (100%), **ES** behind **US** (100%), **CO** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

1,215 of 1,215 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> NL` | 20.2% | 245 |
| `KE -> JP` | 15.5% | 188 |
| `KE -> CZ -> JP` | 14.8% | 180 |
| `KE -> US -> NL` | 10.0% | 122 |
| `KE -> GB -> NL` | 8.7% | 106 |
| `KE -> JP -> US -> NL` | 5.8% | 70 |
| `KE -> SE -> US -> NL` | 5.7% | 69 |
| `KE -> SE -> GB -> NL` | 5.6% | 68 |
| `KE -> JP -> GB -> NL` | 4.9% | 60 |
| `KE -> US -> GB -> NL` | 2.6% | 32 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → JP | 27.4% | 333 |
| GB → NL | 22.6% | 274 |
| US → NL | 22.1% | 269 |
| KE → NL | 20.2% | 246 |
| KE → CZ | 15.3% | 186 |
| CZ → JP | 14.8% | 180 |
| KE → US | 12.7% | 154 |
| KE → SE | 11.3% | 137 |
| KE → GB | 8.7% | 106 |
| JP → US | 5.8% | 70 |
| SE → US | 5.7% | 69 |
| SE → GB | 5.6% | 68 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NL | 815 | 5 | GB (34%) | -- |
| JP | 513 | 2 | KE (65%) *(first hop)* | -- |
| US | 301 | 4 | KE (51%) *(first hop)* | -- |
| GB | 290 | 7 | KE (37%) *(first hop)* | -- |
| CZ | 201 | 2 | KE (93%) *(first hop)* | -- |
| SE | 137 | 1 | KE (100%) *(first hop)* | -- |
| DE | 36 | 1 | KE (100%) *(first hop)* | -- |
| KR | 15 | 1 | CZ (100%) **gated** | CZ, JP |
| FR | 15 | 1 | KE (100%) *(first hop)* | -- |
| IE | 15 | 1 | GB (100%) **gated** | FR, GB |
| ZA | 2 | 1 | KE (100%) *(first hop)* | -- |
| MG | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **KR** behind **CZ** (100%), **IE** behind **GB** (100%), **MG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

1,290 of 1,290 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> CZ -> JP` | 27.2% | 351 |
| `KE -> JP` | 20.6% | 266 |
| `KE -> US` | 10.3% | 133 |
| `KE -> NL` | 10.3% | 133 |
| `KE -> GB -> US -> NL` | 5.4% | 70 |
| `KE -> JP -> GB -> NL` | 4.5% | 58 |
| `KE -> US -> NL` | 4.4% | 57 |
| `KE -> GB -> NL` | 4.3% | 56 |
| `KE -> JP -> US -> NL` | 3.7% | 48 |
| `KE -> DE -> GB -> NL` | 2.1% | 27 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → JP | 29.8% | 385 |
| KE → CZ | 27.6% | 356 |
| CZ → JP | 27.2% | 351 |
| US → NL | 16.9% | 218 |
| KE → US | 15.7% | 202 |
| GB → NL | 12.7% | 164 |
| KE → NL | 10.3% | 133 |
| KE → GB | 9.8% | 126 |
| GB → US | 7.4% | 96 |
| JP → GB | 4.5% | 58 |
| KE → DE | 4.1% | 53 |
| DE → GB | 4.1% | 53 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| JP | 736 | 2 | KE (52%) *(first hop)* | -- |
| NL | 520 | 4 | US (42%) | -- |
| CZ | 368 | 2 | KE (97%) *(first hop)* | -- |
| US | 364 | 4 | KE (55%) *(first hop)* | -- |
| GB | 268 | 7 | KE (47%) *(first hop)* | -- |
| DE | 53 | 1 | KE (100%) *(first hop)* | -- |
| SE | 28 | 1 | KE (100%) *(first hop)* | -- |
| KR | 12 | 1 | CZ (100%) **gated** | CZ, JP |
| FR | 7 | 1 | KE (100%) *(first hop)* | -- |
| IE | 7 | 1 | GB (100%) **gated** | GB |
| MG | 1 | 1 | GB (100%) **gated** | FR, GB |
| CA | 1 | 1 | US (100%) **gated** | JP, US |

Gated relationships found: **KR** behind **CZ** (100%), **IE** behind **GB** (100%), **MG** behind **GB** (100%), **CA** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

802 of 802 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> NL` | 32.4% | 260 |
| `KE -> CZ -> US` | 21.4% | 172 |
| `KE -> GB -> US -> NL` | 15.6% | 125 |
| `KE -> US` | 8.9% | 71 |
| `KE -> US -> NL` | 6.0% | 48 |
| `KE -> DE -> NL` | 4.7% | 38 |
| `KE -> CZ -> NL` | 3.1% | 25 |
| `KE -> GB -> NL` | 2.2% | 18 |
| `KE -> GB -> US` | 2.2% | 18 |
| `KE -> DE -> GB -> US` | 2.0% | 16 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → NL | 32.4% | 260 |
| KE → CZ | 24.6% | 197 |
| US → NL | 21.6% | 173 |
| CZ → US | 21.4% | 172 |
| KE → GB | 20.1% | 161 |
| GB → US | 19.8% | 159 |
| KE → US | 14.8% | 119 |
| KE → DE | 6.7% | 54 |
| DE → NL | 4.7% | 38 |
| CZ → NL | 3.1% | 25 |
| GB → NL | 2.2% | 18 |
| DE → GB | 2.0% | 16 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NL | 514 | 5 | KE (51%) *(first hop)* | -- |
| US | 450 | 3 | CZ (38%) | -- |
| CZ | 197 | 1 | KE (100%) *(first hop)* | -- |
| GB | 187 | 3 | KE (86%) *(first hop)* | -- |
| DE | 54 | 1 | KE (100%) *(first hop)* | -- |
| ZA | 11 | 1 | KE (100%) *(first hop)* | -- |
| IE | 10 | 1 | GB (100%) **gated** | GB, ZA |
| MG | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **IE** behind **GB** (100%), **MG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

807 of 807 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> CZ -> CH` | 20.8% | 168 |
| `KE -> NL` | 16.5% | 133 |
| `KE -> NO -> CH` | 10.8% | 87 |
| `KE -> US -> NL` | 8.3% | 67 |
| `KE -> RO -> BG` | 7.8% | 63 |
| `KE -> RO -> AT -> BG` | 7.1% | 57 |
| `KE -> CZ -> NL` | 6.6% | 53 |
| `KE -> GB -> US -> NL` | 4.2% | 34 |
| `KE -> RO -> DE -> PL` | 2.9% | 23 |
| `KE -> NO` | 2.5% | 20 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → CZ | 27.4% | 221 |
| CZ → CH | 23.3% | 188 |
| KE → RO | 17.7% | 143 |
| KE → NO | 17.5% | 141 |
| KE → NL | 16.6% | 134 |
| US → NL | 12.5% | 101 |
| NO → CH | 10.8% | 87 |
| KE → US | 8.3% | 67 |
| RO → BG | 7.8% | 63 |
| RO → AT | 7.1% | 57 |
| AT → BG | 7.1% | 57 |
| CZ → NL | 6.6% | 53 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NL | 316 | 4 | KE (42%) *(first hop)* | -- |
| CH | 298 | 4 | CZ (63%) | -- |
| CZ | 246 | 4 | KE (90%) *(first hop)* | -- |
| RO | 147 | 2 | KE (97%) *(first hop)* | -- |
| NO | 141 | 1 | KE (100%) *(first hop)* | -- |
| BG | 120 | 2 | RO (52%) | RO |
| US | 113 | 4 | KE (59%) *(first hop)* | -- |
| DE | 94 | 5 | SE (33%) | -- |
| AT | 57 | 1 | RO (100%) **gated** | RO |
| GB | 48 | 5 | KE (85%) *(first hop)* | -- |
| PL | 43 | 2 | DE (70%) | -- |
| SE | 32 | 1 | NO (100%) **gated** | NO |

Gated relationships found: **AT** behind **RO** (100%), **SE** behind **NO** (100%), **FR** behind **DE** (94%), **IL** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

452 of 452 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> JP` | 50.0% | 226 |
| `KE -> CZ -> JP` | 24.1% | 109 |
| `KE -> NL` | 17.9% | 81 |
| `KE -> US -> NL` | 6.9% | 31 |
| `KE -> ZA -> FR -> GB -> IE` | 1.1% | 5 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → JP | 50.0% | 226 |
| KE → CZ | 24.1% | 109 |
| CZ → JP | 24.1% | 109 |
| KE → NL | 17.9% | 81 |
| KE → US | 6.9% | 31 |
| US → NL | 6.9% | 31 |
| KE → ZA | 1.1% | 5 |
| ZA → FR | 1.1% | 5 |
| FR → GB | 1.1% | 5 |
| GB → IE | 1.1% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| JP | 335 | 2 | KE (67%) *(first hop)* | -- |
| NL | 112 | 2 | KE (72%) *(first hop)* | -- |
| CZ | 109 | 1 | KE (100%) *(first hop)* | -- |
| US | 31 | 1 | KE (100%) *(first hop)* | -- |
| ZA | 5 | 1 | KE (100%) *(first hop)* | -- |
| FR | 5 | 1 | ZA (100%) **gated** | ZA |
| GB | 5 | 1 | FR (100%) **gated** | FR, ZA |
| IE | 5 | 1 | GB (100%) **gated** | FR, GB, ZA |

Gated relationships found: **FR** behind **ZA** (100%), **GB** behind **FR** (100%), **IE** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

1,070 of 1,070 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> NL` | 36.7% | 393 |
| `KE -> RO -> BG` | 19.4% | 208 |
| `KE -> RO -> AT -> BG` | 18.7% | 200 |
| `KE -> GB -> US -> NL` | 15.4% | 165 |
| `KE -> US -> NL` | 5.5% | 59 |
| `KE -> CZ -> NL` | 2.2% | 24 |
| `KE -> FR -> GB -> IE` | 1.9% | 20 |
| `KE -> ZA -> MG` | 0.1% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → RO | 38.1% | 408 |
| KE → NL | 36.7% | 393 |
| US → NL | 20.9% | 224 |
| RO → BG | 19.4% | 208 |
| RO → AT | 18.7% | 200 |
| AT → BG | 18.7% | 200 |
| KE → GB | 15.4% | 165 |
| GB → US | 15.4% | 165 |
| KE → US | 5.5% | 59 |
| KE → CZ | 2.2% | 24 |
| CZ → NL | 2.2% | 24 |
| KE → FR | 1.9% | 20 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| NL | 641 | 3 | KE (61%) *(first hop)* | -- |
| RO | 408 | 1 | KE (100%) *(first hop)* | -- |
| BG | 408 | 2 | RO (51%) | RO |
| US | 224 | 2 | GB (74%) | -- |
| AT | 200 | 1 | RO (100%) **gated** | RO |
| GB | 185 | 2 | KE (89%) *(first hop)* | -- |
| CZ | 24 | 1 | KE (100%) *(first hop)* | -- |
| FR | 20 | 1 | KE (100%) *(first hop)* | -- |
| IE | 20 | 1 | GB (100%) **gated** | FR, GB |
| ZA | 1 | 1 | KE (100%) *(first hop)* | -- |
| MG | 1 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **AT** behind **RO** (100%), **IE** behind **GB** (100%), **MG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

2 of 2 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MG**, **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 100.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 100.0% | 2 |
| ZA → MG | 100.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2 | 1 | KE (100%) *(first hop)* | -- |
| MG | 2 | 1 | ZA (100%) **gated** | ZA |

Gated relationships found: **MG** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

8 of 8 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **FR**, **GB**, **IE**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> FR -> GB -> IE` | 100.0% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → FR | 100.0% | 8 |
| FR → GB | 100.0% | 8 |
| GB → IE | 100.0% | 8 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| FR | 8 | 1 | KE (100%) *(first hop)* | -- |
| GB | 8 | 1 | FR (100%) **gated** | FR |
| IE | 8 | 1 | GB (100%) **gated** | FR, GB |

Gated relationships found: **GB** behind **FR** (100%), **IE** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

570 of 570 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 47.5% | 271 |
| `KE -> ZA -> US -> MG` | 24.2% | 138 |
| `KE -> MU -> ZA -> MG` | 8.6% | 49 |
| `KE -> MU -> ZA -> US -> MG` | 3.7% | 21 |
| `KE -> FR -> GB -> IE` | 3.0% | 17 |
| `KE -> GB -> ZA -> MG` | 2.8% | 16 |
| `KE -> GB -> MG` | 1.8% | 10 |
| `KE -> ZA -> MU -> MG` | 1.4% | 8 |
| `KE -> VE -> US -> CO` | 1.2% | 7 |
| `KE -> GB -> FR -> MG` | 1.1% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 73.3% | 418 |
| ZA → MG | 60.7% | 346 |
| US → MG | 29.8% | 170 |
| ZA → US | 28.8% | 164 |
| KE → MU | 13.7% | 78 |
| MU → ZA | 12.5% | 71 |
| KE → GB | 6.1% | 35 |
| GB → ZA | 4.2% | 24 |
| KE → FR | 3.9% | 22 |
| FR → GB | 3.9% | 22 |
| GB → IE | 3.0% | 17 |
| GB → MG | 2.3% | 13 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MG | 546 | 5 | ZA (63%) | -- |
| ZA | 519 | 6 | KE (81%) *(first hop)* | -- |
| US | 178 | 6 | ZA (92%) **gated** | -- |
| MU | 88 | 3 | KE (89%) *(first hop)* | -- |
| GB | 68 | 3 | KE (51%) *(first hop)* | -- |
| FR | 38 | 3 | KE (58%) *(first hop)* | -- |
| IE | 17 | 1 | GB (100%) **gated** | FR, GB |
| NL | 11 | 3 | MU (36%) | -- |
| VE | 7 | 1 | KE (100%) *(first hop)* | -- |
| CO | 7 | 1 | US (100%) **gated** | US, VE |
| ES | 4 | 1 | KE (100%) *(first hop)* | -- |
| TZ | 2 | 1 | KE (100%) *(first hop)* | -- |

Gated relationships found: **US** behind **ZA** (92%), **IE** behind **GB** (100%), **CO** behind **US** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

26 of 26 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **MG**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> GB -> FR -> US -> MG` | 15.4% | 4 |
| `KE -> GB -> ZA -> MG` | 15.4% | 4 |
| `KE -> ZA -> MG` | 11.5% | 3 |
| `KE -> ZA -> US -> MG` | 11.5% | 3 |
| `KE -> FR -> GB -> ZA -> MG` | 11.5% | 3 |
| `KE -> FR -> GB -> US -> MG` | 7.7% | 2 |
| `KE -> GB -> FR -> MG` | 7.7% | 2 |
| `KE -> ZA -> MU -> MG` | 3.8% | 1 |
| `KE -> MU -> ZA -> US -> MG` | 3.8% | 1 |
| `KE -> UG -> MU -> ZA -> MG` | 3.8% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MG | 42.3% | 11 |
| KE → GB | 42.3% | 11 |
| US → MG | 38.5% | 10 |
| KE → ZA | 26.9% | 7 |
| GB → ZA | 26.9% | 7 |
| GB → FR | 23.1% | 6 |
| KE → FR | 23.1% | 6 |
| FR → GB | 23.1% | 6 |
| ZA → US | 15.4% | 4 |
| FR → US | 15.4% | 4 |
| MU → ZA | 7.7% | 2 |
| GB → MG | 7.7% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MG | 26 | 5 | ZA (42%) | -- |
| GB | 17 | 2 | KE (65%) *(first hop)* | -- |
| ZA | 16 | 3 | KE (44%) *(first hop)* | -- |
| FR | 12 | 2 | GB (50%) | -- |
| US | 10 | 3 | ZA (40%) | -- |
| MU | 3 | 3 | ZA (33%) | -- |
| UG | 1 | 1 | KE (100%) *(first hop)* | -- |


### July 2026

2,155 of 2,155 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 41.1% | 885 |
| `KE -> ZA -> US -> MG` | 20.9% | 451 |
| `KE -> TZ -> ZA -> MG` | 16.9% | 365 |
| `KE -> TZ -> ZA -> US -> MG` | 6.5% | 139 |
| `KE -> GB -> ZA -> MG` | 1.8% | 38 |
| `KE -> CN -> ZA -> MG` | 1.1% | 23 |
| `KE -> GB -> FR -> US -> MG` | 1.0% | 22 |
| `KE -> ES -> ZA -> MG` | 0.9% | 20 |
| `KE -> GB -> FR -> MG` | 0.9% | 19 |
| `KE -> ZA -> HK -> US -> MG` | 0.9% | 19 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 65.0% | 1,401 |
| ZA → MG | 64.2% | 1,383 |
| US → MG | 32.0% | 690 |
| ZA → US | 29.3% | 631 |
| KE → TZ | 24.4% | 525 |
| TZ → ZA | 23.4% | 504 |
| KE → GB | 4.3% | 92 |
| GB → ZA | 2.2% | 48 |
| GB → FR | 2.0% | 44 |
| KE → CN | 1.9% | 41 |
| CN → ZA | 1.9% | 41 |
| ZA → HK | 1.8% | 38 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MG | 2,150 | 7 | ZA (64%) | -- |
| ZA | 2,079 | 8 | KE (67%) *(first hop)* | -- |
| US | 696 | 6 | ZA (91%) **gated** | -- |
| TZ | 525 | 1 | KE (100%) *(first hop)* | -- |
| GB | 139 | 5 | KE (66%) *(first hop)* | -- |
| FR | 81 | 5 | GB (54%) | -- |
| CN | 41 | 1 | KE (100%) *(first hop)* | -- |
| HK | 38 | 1 | ZA (100%) **gated** | ZA |
| MU | 38 | 3 | TZ (53%) | -- |
| NL | 37 | 5 | FR (70%) | -- |
| ES | 34 | 2 | KE (76%) *(first hop)* | -- |
| UG | 24 | 2 | KE (96%) *(first hop)* | -- |

Gated relationships found: **US** behind **ZA** (91%), **HK** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

1,780 of 1,780 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 48.7% | 867 |
| `KE -> TZ -> ZA -> MG` | 18.8% | 335 |
| `KE -> ZA -> US -> MG` | 17.1% | 305 |
| `KE -> TZ -> ZA -> US -> MG` | 6.1% | 109 |
| `KE -> FR -> GB -> ZA -> MG` | 2.1% | 38 |
| `KE -> FR -> GB -> MG` | 1.8% | 32 |
| `KE -> UG -> ZA -> MG` | 1.1% | 20 |
| `KE -> FR -> GB -> US -> MG` | 0.5% | 9 |
| `KE -> FR -> MG` | 0.4% | 8 |
| `KE -> GB -> ZA -> MG` | 0.4% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| ZA → MG | 71.5% | 1,273 |
| KE → ZA | 66.5% | 1,183 |
| KE → TZ | 25.1% | 447 |
| TZ → ZA | 25.1% | 446 |
| US → MG | 24.8% | 442 |
| ZA → US | 23.8% | 424 |
| KE → FR | 5.3% | 94 |
| FR → GB | 4.4% | 79 |
| GB → ZA | 2.8% | 49 |
| GB → MG | 2.2% | 40 |
| KE → UG | 1.5% | 27 |
| UG → ZA | 1.5% | 27 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MG | 1,773 | 5 | ZA (72%) | -- |
| ZA | 1,711 | 6 | KE (69%) *(first hop)* | -- |
| TZ | 447 | 1 | KE (100%) *(first hop)* | -- |
| US | 442 | 4 | ZA (96%) **gated** | -- |
| GB | 111 | 5 | FR (71%) | -- |
| FR | 109 | 4 | KE (86%) *(first hop)* | -- |
| UG | 27 | 1 | KE (100%) *(first hop)* | -- |
| NL | 12 | 4 | FR (67%) | -- |
| ES | 9 | 2 | KE (56%) *(first hop)* | -- |
| MZ | 4 | 1 | ZA (100%) **gated** | ZA |
| IT | 1 | 1 | KE (100%) *(first hop)* | -- |

Gated relationships found: **US** behind **ZA** (96%), **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

2,601 of 2,601 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 60.1% | 1,562 |
| `KE -> ZA -> US -> MG` | 31.9% | 830 |
| `KE -> FR -> GB -> US -> MG` | 1.0% | 25 |
| `KE -> FR -> GB -> MG` | 0.9% | 23 |
| `KE -> UG -> ZA -> MG` | 0.8% | 20 |
| `KE -> FR -> GB -> ZA -> MG` | 0.6% | 16 |
| `KE -> NG -> ZA -> MG` | 0.5% | 14 |
| `KE -> UG -> ZA -> US -> MG` | 0.5% | 13 |
| `KE -> TZ -> ZA -> MG` | 0.5% | 12 |
| `KE -> US -> ZA -> MG` | 0.3% | 8 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 92.4% | 2,403 |
| ZA → MG | 63.3% | 1,646 |
| US → MG | 34.4% | 896 |
| ZA → US | 33.1% | 860 |
| KE → FR | 3.0% | 77 |
| FR → GB | 2.5% | 64 |
| KE → UG | 1.3% | 33 |
| UG → ZA | 1.3% | 33 |
| GB → MG | 1.2% | 31 |
| GB → US | 1.2% | 30 |
| KE → TZ | 0.8% | 22 |
| GB → ZA | 0.8% | 21 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MG | 2,589 | 7 | ZA (64%) | -- |
| ZA | 2,518 | 9 | KE (95%) *(first hop)* | -- |
| US | 906 | 5 | ZA (95%) **gated** | -- |
| GB | 94 | 4 | FR (68%) | -- |
| FR | 93 | 5 | KE (83%) *(first hop)* | -- |
| UG | 33 | 1 | KE (100%) *(first hop)* | -- |
| TZ | 22 | 1 | KE (100%) *(first hop)* | -- |
| NG | 21 | 2 | KE (95%) *(first hop)* | -- |
| NL | 16 | 3 | FR (56%) | -- |
| MZ | 10 | 2 | ZA (60%) | -- |
| SE | 9 | 1 | KE (100%) *(first hop)* | -- |
| MU | 5 | 2 | TZ (80%) **gated** | -- |

Gated relationships found: **US** behind **ZA** (95%), **MU** behind **TZ** (80%), **HK** behind **ZA** (100%), **DE** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

3,451 of 3,451 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 65.0% | 2,242 |
| `KE -> ZA -> US -> MG` | 30.5% | 1,051 |
| `KE -> NG -> ZA -> MG` | 1.5% | 53 |
| `KE -> NG -> ZA -> US -> MG` | 0.5% | 16 |
| `KE -> GB -> FR -> US -> MG` | 0.4% | 15 |
| `KE -> GB -> ZA -> MG` | 0.4% | 14 |
| `KE -> GB -> MG` | 0.3% | 10 |
| `KE -> ZA -> MZ` | 0.2% | 7 |
| `KE -> UG -> ZA -> MG` | 0.2% | 6 |
| `KE -> GB -> FR -> MG` | 0.2% | 6 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 95.7% | 3,302 |
| ZA → MG | 67.4% | 2,327 |
| US → MG | 31.6% | 1,092 |
| ZA → US | 31.2% | 1,076 |
| KE → NG | 2.0% | 70 |
| NG → ZA | 2.0% | 70 |
| KE → GB | 1.3% | 46 |
| GB → FR | 0.7% | 23 |
| FR → US | 0.5% | 17 |
| GB → ZA | 0.5% | 16 |
| GB → MG | 0.3% | 11 |
| KE → MW | 0.3% | 10 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| MG | 3,440 | 6 | ZA (68%) | -- |
| ZA | 3,414 | 6 | KE (97%) *(first hop)* | -- |
| US | 1,093 | 2 | ZA (98%) **gated** | -- |
| NG | 71 | 2 | KE (99%) *(first hop)* | -- |
| GB | 52 | 4 | KE (88%) *(first hop)* | -- |
| FR | 27 | 4 | GB (85%) **gated** | -- |
| MZ | 16 | 2 | ZA (50%) | -- |
| MW | 10 | 1 | KE (100%) *(first hop)* | -- |
| MU | 9 | 3 | TZ (78%) | -- |
| UG | 8 | 1 | KE (100%) *(first hop)* | -- |
| TZ | 8 | 1 | KE (100%) *(first hop)* | -- |
| NL | 6 | 3 | KE (67%) *(first hop)* | -- |

Gated relationships found: **US** behind **ZA** (98%), **FR** behind **GB** (85%), **ES** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

1,939 of 1,942 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KE -> ZA -> MG` | 68.3% | 1,324 |
| `KE -> ZA -> US -> MG` | 24.2% | 469 |
| `KE -> ZA` | 4.2% | 82 |
| `KE -> QA` | 0.6% | 11 |
| `KE -> FR -> GB -> US -> MG` | 0.4% | 8 |
| `KE -> NL` | 0.4% | 8 |
| `KE -> FR -> GB -> MG` | 0.4% | 7 |
| `KE -> FR -> MG` | 0.3% | 5 |
| `KE -> FR -> GB -> ZA -> MG` | 0.2% | 3 |
| `KE -> GB -> FR -> US -> MG` | 0.2% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KE → ZA | 97.0% | 1,881 |
| ZA → MG | 68.5% | 1,329 |
| US → MG | 25.0% | 484 |
| ZA → US | 24.3% | 471 |
| KE → FR | 1.5% | 29 |
| FR → GB | 0.9% | 18 |
| KE → QA | 0.6% | 11 |
| GB → US | 0.5% | 9 |
| KE → NL | 0.5% | 9 |
| GB → MG | 0.4% | 8 |
| FR → MG | 0.4% | 8 |
| KE → GB | 0.4% | 7 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 1,888 | 4 | KE (100%) *(first hop)* | -- |
| MG | 1,829 | 4 | ZA (73%) | -- |
| US | 486 | 3 | ZA (97%) **gated** | -- |
| FR | 38 | 4 | KE (76%) *(first hop)* | -- |
| GB | 30 | 6 | FR (60%) | -- |
| QA | 15 | 3 | KE (73%) *(first hop)* | -- |
| NL | 12 | 4 | KE (75%) *(first hop)* | -- |
| DE | 3 | 1 | FR (100%) **gated** | FR |
| PT | 2 | 2 | ZA (50%) | -- |
| MZ | 1 | 1 | ZA (100%) **gated** | ZA |
| SE | 1 | 1 | FR (100%) **gated** | FR |
| NO | 1 | 1 | SE (100%) **gated** | FR, SE |

Gated relationships found: **US** behind **ZA** (97%), **DE** behind **FR** (100%), **MZ** behind **ZA** (100%), **SE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **80.0%** of international tests traverse the single most-used transit AS (AS36994), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (174 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (174 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests (174 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 695 | 80.0% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 405 | 46.6% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 138 | 15.9% |
| 4 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 55 | 6.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 129 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS15399](https://asrank.caida.org/asns/15399) (Wananchi Group (Kenya) L.) | 55 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 29 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 333 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37219](https://asrank.caida.org/asns/37219) (Information and Communic.) | 8 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS49505](https://asrank.caida.org/asns/49505) (OOO Network of data-cent.) | 174 | 0.00 | direct |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 99 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 39 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### February 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 814 | 100.0% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 593 | 72.9% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 176 | 21.6% |
| 4 | [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | KE | 24 | 2.9% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 345 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 45 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 31 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 180 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 24 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37219](https://asrank.caida.org/asns/37219) (Information and Communic.) | 13 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 166 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 10 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### March 2025

Chokepoint coverage: **98.6%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.973$, top operator AS36994 carries 98.6% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.973$, top operator AS36994 carries 98.6% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.973$, top operator AS36994 carries 98.6% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1,017 | 98.6% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 856 | 83.0% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 126 | 12.2% |
| 4 | [AS33771](https://asrank.caida.org/asns/33771) | Safaricom Limited | KE | 26 | 2.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 434 | 0.95 | [AS36994](https://asrank.caida.org/asns/36994) (97%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 49 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 34 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 18 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 345 | 0.98 | [AS36994](https://asrank.caida.org/asns/36994) (99%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 26 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS37219](https://asrank.caida.org/asns/37219) (Information and Communic.) | 10 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 100 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 15 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### April 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 4 | 100.0% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 4 | 100.0% |


### May 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS36994), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS36994 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 26 | 100.0% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 18 | 69.2% |
| 3 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 8 | 30.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 6 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 12 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 8 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (100%) |


### June 2025

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS60068), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS60068 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS60068 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS60068 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS60068](https://asrank.caida.org/asns/60068) | CDN77 | GB | 3 | 100.0% |


### July 2025

Chokepoint coverage: **46.1%** of international tests traverse the single most-used transit AS (AS15830), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.620$, top operator AS15830 carries 76.8% of tests (1,862 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.620$, top operator AS15830 carries 76.8% of tests (1,862 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.620$, top operator AS15830 carries 76.8% of tests (1,862 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 2,148 | 46.1% |
| 2 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,365 | 29.3% |
| 3 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 468 | 10.0% |
| 4 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 134 | 2.9% |
| 5 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 35 | 0.8% |
| 6 | [AS20965](https://asrank.caida.org/asns/20965) | GEANT R&E | NL | 35 | 0.8% |
| 7 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 10 | 0.2% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1 | 0.0% |
| 9 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 1 | 0.0% |
| 10 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 408 | 0.00 | direct |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 35 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 956 | 0.51 | [AS15830](https://asrank.caida.org/asns/15830) (53%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 392 | 0.63 | [AS15830](https://asrank.caida.org/asns/15830) (71%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 2,867 | 0.83 | [AS15830](https://asrank.caida.org/asns/15830) (48%) |


### August 2025

Chokepoint coverage: **33.8%** of international tests traverse the single most-used transit AS (AS15830), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.399$, top operator AS15830 carries 46.0% of tests (321 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.399$, top operator AS15830 carries 46.0% of tests (321 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.399$, top operator AS15830 carries 46.0% of tests (321 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 411 | 33.8% |
| 2 | [AS60068](https://asrank.caida.org/asns/60068) | CDN77 | GB | 383 | 31.5% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 267 | 22.0% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 51 | 4.2% |
| 5 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 21 | 1.7% |
| 6 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 16 | 1.3% |
| 7 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 15 | 1.2% |
| 8 | [AS20965](https://asrank.caida.org/asns/20965) | GEANT R&E | NL | 15 | 1.2% |
| 9 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 1 | 0.1% |
| 10 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 15 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 139 | 1.00 | [AS6830](https://asrank.caida.org/asns/6830) (22%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 197 | 0.71 | [AS15830](https://asrank.caida.org/asns/15830) (70%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 862 | 0.48 | [AS60068](https://asrank.caida.org/asns/60068) (44%) |


### September 2025

Chokepoint coverage: **48.8%** of international tests traverse the single most-used transit AS (AS60068), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.466$, top operator AS60068 carries 58.2% of tests (210 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.466$, top operator AS60068 carries 58.2% of tests (210 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.466$, top operator AS60068 carries 58.2% of tests (210 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS60068](https://asrank.caida.org/asns/60068) | CDN77 | GB | 630 | 48.8% |
| 2 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 382 | 29.6% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 154 | 11.9% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 112 | 8.7% |
| 5 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 98 | 7.6% |
| 6 | [AS6453](https://asrank.caida.org/asns/6453) | TATA Communications Ltd | US | 63 | 4.9% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 30 | 2.3% |
| 8 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 6 | 0.5% |
| 9 | [AS20965](https://asrank.caida.org/asns/20965) | GEANT R&E | NL | 6 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 6 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 179 | 0.85 | [AS15830](https://asrank.caida.org/asns/15830) (84%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 1,104 | 0.54 | [AS60068](https://asrank.caida.org/asns/60068) (57%) |


### October 2025

Chokepoint coverage: **22.7%** of international tests traverse the single most-used transit AS (AS6830), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.282$, top operator AS6830 carries 46.7% of tests (449 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.282$, top operator AS6830 carries 46.7% of tests (449 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.282$, top operator AS6830 carries 46.7% of tests (449 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 182 | 22.7% |
| 2 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 82 | 10.2% |
| 3 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 58 | 7.2% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 49 | 6.1% |
| 5 | [AS7922](https://asrank.caida.org/asns/7922) | Comcast | US | 38 | 4.7% |
| 6 | [AS15830](https://asrank.caida.org/asns/15830) | Equinix as15830 | NL | 35 | 4.4% |
| 7 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 27 | 3.4% |
| 8 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 10 | 1.2% |
| 9 | [AS20965](https://asrank.caida.org/asns/20965) | GEANT R&E | NL | 10 | 1.2% |
| 10 | [AS60068](https://asrank.caida.org/asns/60068) | CDN77 | GB | 4 | 0.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 10 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 151 | 0.53 | [AS6830](https://asrank.caida.org/asns/6830) (54%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 82 | 0.62 | [AS6830](https://asrank.caida.org/asns/6830) (22%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 558 | 0.22 | [AS6830](https://asrank.caida.org/asns/6830) (12%) |


### November 2025

Chokepoint coverage: **23.9%** of international tests traverse the single most-used transit AS (AS60068), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.293$, top operator AS60068 carries 43.7% of tests (377 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.293$, top operator AS60068 carries 43.7% of tests (377 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.293$, top operator AS60068 carries 43.7% of tests (377 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS60068](https://asrank.caida.org/asns/60068) | CDN77 | GB | 193 | 23.9% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 90 | 11.2% |
| 3 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 74 | 9.2% |
| 4 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 74 | 9.2% |
| 5 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 34 | 4.2% |
| 6 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 0.5% |
| 7 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 163 | 0.44 | [AS1299](https://asrank.caida.org/asns/1299) (2%) |
| [AS43350](https://asrank.caida.org/asns/43350) (NForce Entertainment B.V.) | 162 | 0.56 | [AS6830](https://asrank.caida.org/asns/6830) (23%) |
| [AS208172](https://asrank.caida.org/asns/208172) (Proton AG) | 141 | 0.53 | [AS3356](https://asrank.caida.org/asns/3356) (63%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 341 | 0.71 | [AS60068](https://asrank.caida.org/asns/60068) (55%) |


### December 2025

Chokepoint coverage: **49.8%** of international tests traverse the single most-used transit AS (AS60068), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.360$, top operator AS60068 carries 46.5% of tests (179 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.360$, top operator AS60068 carries 46.5% of tests (179 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.360$, top operator AS60068 carries 46.5% of tests (179 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS60068](https://asrank.caida.org/asns/60068) | CDN77 | GB | 225 | 49.8% |
| 2 | [AS2907](https://asrank.caida.org/asns/2907) | National Institute of Informa. | JP | 99 | 21.9% |
| 3 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 27 | 6.0% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 9 | 2.0% |
| 5 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 6 | 1.3% |
| 6 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 5 | 1.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 5 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 112 | 0.48 | [AS174](https://asrank.caida.org/asns/174) (24%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 335 | 0.51 | [AS60068](https://asrank.caida.org/asns/60068) (38%) |


### January 2026

Chokepoint coverage: **8.4%** of international tests traverse the single most-used transit AS (AS6830), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.302$, top operator AS6830 carries 40.1% of tests (858 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.302$, top operator AS6830 carries 40.1% of tests (858 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.302$, top operator AS6830 carries 40.1% of tests (858 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS6830](https://asrank.caida.org/asns/6830) | Liberty Global | NL | 90 | 8.4% |
| 2 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 66 | 6.2% |
| 3 | [AS54825](https://asrank.caida.org/asns/54825) | Equinix Metal | US | 40 | 3.7% |
| 4 | [AS33915](https://asrank.caida.org/asns/33915) | Vodafone Libertel B.V. | NL | 26 | 2.4% |
| 5 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 20 | 1.9% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 1 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 408 | 0.00 | direct |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 20 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS49981](https://asrank.caida.org/asns/49981) (WorldStream B.V.) | 543 | 0.36 | [AS174](https://asrank.caida.org/asns/174) (12%) |
| [AS212238](https://asrank.caida.org/asns/212238) (Datacamp Limited) | 98 | 0.69 | [AS6830](https://asrank.caida.org/asns/6830) (21%) |


### February 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS37100), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS37100 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS37100 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS37100 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 2 | 100.0% |


### April 2026

Chokepoint coverage: **100.0%** of international tests traverse the single most-used transit AS (AS21320), indicating severe single-point dependence.

- Egress, first observed transit: $\mathrm{HHI}=1.000$, top operator AS21320 carries 100.0% of tests
- Egress, first out-of-country: $\mathrm{HHI}=1.000$, top operator AS21320 carries 100.0% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=1.000$, top operator AS21320 carries 100.0% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 8 | 100.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 8 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |


### May 2026

Chokepoint coverage: **44.9%** of international tests traverse the single most-used transit AS (AS327996), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.309$, top operator AS327996 carries 45.1% of tests (3 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.309$, top operator AS327996 carries 45.1% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.309$, top operator AS327996 carries 45.1% of tests (3 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 256 | 44.9% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 249 | 43.7% |
| 3 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 185 | 32.5% |
| 4 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 79 | 13.9% |
| 5 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 46 | 8.1% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 45 | 7.9% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 41 | 7.2% |
| 8 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 22 | 3.9% |
| 9 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 17 | 3.0% |
| 10 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 15 | 2.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12455](https://asrank.caida.org/asns/12455) (Kenyan Post & Telecommun.) | 20 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 256 | 0.76 | [AS327996](https://asrank.caida.org/asns/327996) (87%) |
| [AS21826](https://asrank.caida.org/asns/21826) (Corporación Telemic C.A.) | 7 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 24 | 0.59 | [AS21320](https://asrank.caida.org/asns/21320) (71%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 42 | 0.26 | [AS5511](https://asrank.caida.org/asns/5511) (36%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 6 | 1.00 | [AS37187](https://asrank.caida.org/asns/37187) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 159 | 0.90 | [AS37100](https://asrank.caida.org/asns/37100) (93%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 25 | 0.85 | [AS174](https://asrank.caida.org/asns/174) (92%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 6 | 1.00 | [AS327996](https://asrank.caida.org/asns/327996) (100%) |
| [AS329452](https://asrank.caida.org/asns/329452) (Alwen Networks Co. Limit.) | 19 | 1.00 | [AS327996](https://asrank.caida.org/asns/327996) (100%) |


### June 2026

Chokepoint coverage: **65.4%** of international tests traverse the single most-used transit AS (AS174), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.488$, top operator AS174 carries 65.4% of tests
- Egress, first out-of-country: $\mathrm{HHI}=0.488$, top operator AS174 carries 65.4% of tests
- Egress, first foreign-registered: $\mathrm{HHI}=0.488$, top operator AS174 carries 65.4% of tests

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 17 | 65.4% |
| 2 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 16 | 61.5% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 5 | 19.2% |
| 4 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 4 | 15.4% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 3 | 11.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 20 | 0.74 | [AS174](https://asrank.caida.org/asns/174) (85%) |


### July 2026

Chokepoint coverage: **49.4%** of international tests traverse the single most-used transit AS (AS37100), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.289$, top operator AS37100 carries 47.7% of tests (2 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.289$, top operator AS37100 carries 47.8% of tests (3 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.289$, top operator AS37100 carries 47.7% of tests (2 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 1,064 | 49.4% |
| 2 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 446 | 20.7% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 420 | 19.5% |
| 4 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 307 | 14.2% |
| 5 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 166 | 7.7% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 160 | 7.4% |
| 7 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 146 | 6.8% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 130 | 6.0% |
| 9 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 120 | 5.6% |
| 10 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 91 | 4.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9129](https://asrank.caida.org/asns/9129) (MTN SA) | 88 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS12455](https://asrank.caida.org/asns/12455) (Kenyan Post & Telecommun.) | 20 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 416 | 0.79 | [AS327996](https://asrank.caida.org/asns/327996) (89%) |
| [AS15399](https://asrank.caida.org/asns/15399) (Wananchi Group (Kenya) L.) | 8 | 1.00 | [AS37187](https://asrank.caida.org/asns/37187) (100%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 17 | 1.00 | [AS327996](https://asrank.caida.org/asns/327996) (100%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 169 | 0.30 | [AS37187](https://asrank.caida.org/asns/37187) (44%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 34 | 1.00 | [AS37187](https://asrank.caida.org/asns/37187) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 971 | 0.99 | [AS37100](https://asrank.caida.org/asns/37100) (99%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 20 | 0.74 | [AS36994](https://asrank.caida.org/asns/36994) (85%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 126 | 0.64 | [AS174](https://asrank.caida.org/asns/174) (75%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 41 | 0.61 | [AS327996](https://asrank.caida.org/asns/327996) (73%) |
| [AS328490](https://asrank.caida.org/asns/328490) (Unwired Communications) | 13 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS328835](https://asrank.caida.org/asns/328835) (Easy Broadband) | 7 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS328856](https://asrank.caida.org/asns/328856) (VIJIJI CONNECT) | 113 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS328987](https://asrank.caida.org/asns/328987) (Lime Emerging Solutions) | 27 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329029](https://asrank.caida.org/asns/329029) (Mymanga Networks) | 15 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS329409](https://asrank.caida.org/asns/329409) (JIJI FIBER LTD) | 5 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329535](https://asrank.caida.org/asns/329535) (ONSITE AFRICA LTD) | 24 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329656](https://asrank.caida.org/asns/329656) (Skysurf Limited) | 19 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS329741](https://asrank.caida.org/asns/329741) (Dot Optimas Communicatio.) | 22 | 0.54 | [AS37100](https://asrank.caida.org/asns/37100) (64%) |


### August 2026

Chokepoint coverage: **47.8%** of international tests traverse the single most-used transit AS (AS37100), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.287$, top operator AS37100 carries 47.3% of tests (1 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.287$, top operator AS37100 carries 47.3% of tests (1 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.287$, top operator AS37100 carries 47.3% of tests (1 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 851 | 47.8% |
| 2 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 358 | 20.1% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 352 | 19.8% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 190 | 10.7% |
| 5 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 186 | 10.4% |
| 6 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 135 | 7.6% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 105 | 5.9% |
| 8 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 92 | 5.2% |
| 9 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 82 | 4.6% |
| 10 | [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | ZA | 73 | 4.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9129](https://asrank.caida.org/asns/9129) (MTN SA) | 72 | 0.95 | [AS16637](https://asrank.caida.org/asns/16637) (97%) |
| [AS12455](https://asrank.caida.org/asns/12455) (Kenyan Post & Telecommun.) | 56 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 349 | 0.88 | [AS327996](https://asrank.caida.org/asns/327996) (93%) |
| [AS15399](https://asrank.caida.org/asns/15399) (Wananchi Group (Kenya) L.) | 16 | 0.88 | [AS37187](https://asrank.caida.org/asns/37187) (94%) |
| [AS30844](https://asrank.caida.org/asns/30844) (Liquid Telecommunication.) | 9 | 1.00 | [AS327996](https://asrank.caida.org/asns/327996) (100%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 69 | 0.29 | [AS37187](https://asrank.caida.org/asns/37187) (45%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 69 | 1.00 | [AS37187](https://asrank.caida.org/asns/37187) (100%) |
| [AS36914](https://asrank.caida.org/asns/36914) (Kenya Education Network) | 12 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 686 | 0.99 | [AS37100](https://asrank.caida.org/asns/37100) (99%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 8 | 0.62 | [AS36994](https://asrank.caida.org/asns/36994) (75%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 75 | 0.79 | [AS174](https://asrank.caida.org/asns/174) (88%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 23 | 0.47 | [AS327996](https://asrank.caida.org/asns/327996) (57%) |
| [AS328490](https://asrank.caida.org/asns/328490) (Unwired Communications) | 7 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS328856](https://asrank.caida.org/asns/328856) (VIJIJI CONNECT) | 82 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS328987](https://asrank.caida.org/asns/328987) (Lime Emerging Solutions) | 17 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329029](https://asrank.caida.org/asns/329029) (Mymanga Networks) | 7 | 0.76 | [AS60171](https://asrank.caida.org/asns/60171) (86%) |
| [AS329192](https://asrank.caida.org/asns/329192) (Optinode Group) | 17 | 0.52 | [AS58453](https://asrank.caida.org/asns/58453) (59%) |
| [AS329198](https://asrank.caida.org/asns/329198) (CELCOM NETWORKS) | 18 | 1.00 | [AS37187](https://asrank.caida.org/asns/37187) (100%) |
| [AS329422](https://asrank.caida.org/asns/329422) (Safhome Fibre) | 14 | 1.00 | [AS37187](https://asrank.caida.org/asns/37187) (100%) |
| [AS329437](https://asrank.caida.org/asns/329437) (VENNET) | 10 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329497](https://asrank.caida.org/asns/329497) (Avitech Solutions LTD) | 12 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329504](https://asrank.caida.org/asns/329504) (Vlicom Networks Limited) | 35 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329535](https://asrank.caida.org/asns/329535) (ONSITE AFRICA LTD) | 55 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329656](https://asrank.caida.org/asns/329656) (Skysurf Limited) | 13 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS329660](https://asrank.caida.org/asns/329660) (Asatel Technologies LTD) | 10 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329715](https://asrank.caida.org/asns/329715) (BENJILINK LTD) | 22 | 0.60 | [AS174](https://asrank.caida.org/asns/174) (73%) |
| [AS329741](https://asrank.caida.org/asns/329741) (Dot Optimas Communicatio.) | 11 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |


### September 2026

Chokepoint coverage: **36.6%** of international tests traverse the single most-used transit AS (AS30844), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.210$, top operator AS37100 carries 35.7% of tests (4 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.210$, top operator AS37100 carries 35.8% of tests (8 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.210$, top operator AS37100 carries 35.7% of tests (4 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 952 | 36.6% |
| 2 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 937 | 36.0% |
| 3 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 525 | 20.2% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 301 | 11.6% |
| 5 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 187 | 7.2% |
| 6 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 134 | 5.2% |
| 7 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 91 | 3.5% |
| 8 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 70 | 2.7% |
| 9 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 69 | 2.7% |
| 10 | [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | ZA | 60 | 2.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9129](https://asrank.caida.org/asns/9129) (MTN SA) | 87 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS12455](https://asrank.caida.org/asns/12455) (Kenyan Post & Telecommun.) | 59 | 0.84 | [AS37100](https://asrank.caida.org/asns/37100) (92%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 842 | 0.48 | [AS327996](https://asrank.caida.org/asns/327996) (55%) |
| [AS15399](https://asrank.caida.org/asns/15399) (Wananchi Group (Kenya) L.) | 13 | 0.50 | [AS37187](https://asrank.caida.org/asns/37187) (54%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 84 | 0.23 | [AS37187](https://asrank.caida.org/asns/37187) (33%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 77 | 0.50 | [AS37187](https://asrank.caida.org/asns/37187) (55%) |
| [AS36914](https://asrank.caida.org/asns/36914) (Kenya Education Network) | 11 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 804 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 59 | 0.34 | [AS37187](https://asrank.caida.org/asns/37187) (37%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 163 | 0.37 | [AS30844](https://asrank.caida.org/asns/30844) (49%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 11 | 0.40 | [AS327996](https://asrank.caida.org/asns/327996) (55%) |
| [AS328835](https://asrank.caida.org/asns/328835) (Easy Broadband) | 5 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS328856](https://asrank.caida.org/asns/328856) (VIJIJI CONNECT) | 44 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS328987](https://asrank.caida.org/asns/328987) (Lime Emerging Solutions) | 9 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329192](https://asrank.caida.org/asns/329192) (Optinode Group) | 25 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS329255](https://asrank.caida.org/asns/329255) (Telcoptics) | 33 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329261](https://asrank.caida.org/asns/329261) (NEXT THING NETWORKS) | 6 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329422](https://asrank.caida.org/asns/329422) (Safhome Fibre) | 64 | 0.62 | [AS37662](https://asrank.caida.org/asns/37662) (75%) |
| [AS329497](https://asrank.caida.org/asns/329497) (Avitech Solutions LTD) | 12 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329504](https://asrank.caida.org/asns/329504) (Vlicom Networks Limited) | 31 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329535](https://asrank.caida.org/asns/329535) (ONSITE AFRICA LTD) | 23 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329630](https://asrank.caida.org/asns/329630) (Tego Networks LTD) | 31 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS329656](https://asrank.caida.org/asns/329656) (Skysurf Limited) | 10 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS329660](https://asrank.caida.org/asns/329660) (Asatel Technologies LTD) | 38 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329715](https://asrank.caida.org/asns/329715) (BENJILINK LTD) | 25 | 0.52 | [AS37662](https://asrank.caida.org/asns/37662) (60%) |
| [AS329741](https://asrank.caida.org/asns/329741) (Dot Optimas Communicatio.) | 15 | 0.88 | [AS37100](https://asrank.caida.org/asns/37100) (93%) |


### October 2026

Chokepoint coverage: **56.6%** of international tests traverse the single most-used transit AS (AS37100), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.382$, top operator AS37100 carries 56.7% of tests (14 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.382$, top operator AS37100 carries 56.7% of tests (14 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.382$, top operator AS37100 carries 56.7% of tests (14 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 1,954 | 56.6% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 756 | 21.9% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 351 | 10.2% |
| 4 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 140 | 4.1% |
| 5 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 118 | 3.4% |
| 6 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 74 | 2.1% |
| 7 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 59 | 1.7% |
| 8 | [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | ZA | 58 | 1.7% |
| 9 | [AS36926](https://asrank.caida.org/asns/36926) | Airtel Networks Kenya Limited | KE | 56 | 1.6% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 51 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9129](https://asrank.caida.org/asns/9129) (MTN SA) | 73 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS12455](https://asrank.caida.org/asns/12455) (Kenyan Post & Telecommun.) | 52 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 576 | 0.83 | [AS30844](https://asrank.caida.org/asns/30844) (90%) |
| [AS15399](https://asrank.caida.org/asns/15399) (Wananchi Group (Kenya) L.) | 18 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 91 | 0.34 | [AS36994](https://asrank.caida.org/asns/36994) (42%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 34 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 1,966 | 0.82 | [AS37100](https://asrank.caida.org/asns/37100) (91%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 19 | 0.57 | [AS36994](https://asrank.caida.org/asns/36994) (68%) |
| [AS60171](https://asrank.caida.org/asns/60171) (AFR-IX TELECOM S.L.) | 9 | 0.00 | direct |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 190 | 0.99 | [AS30844](https://asrank.caida.org/asns/30844) (99%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 36 | 0.58 | [AS30844](https://asrank.caida.org/asns/30844) (69%) |
| [AS328490](https://asrank.caida.org/asns/328490) (Unwired Communications) | 12 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS328835](https://asrank.caida.org/asns/328835) (Easy Broadband) | 7 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS328856](https://asrank.caida.org/asns/328856) (VIJIJI CONNECT) | 46 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS329192](https://asrank.caida.org/asns/329192) (Optinode Group) | 28 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS329198](https://asrank.caida.org/asns/329198) (CELCOM NETWORKS) | 14 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS329422](https://asrank.caida.org/asns/329422) (Safhome Fibre) | 52 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS329437](https://asrank.caida.org/asns/329437) (VENNET) | 5 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS329497](https://asrank.caida.org/asns/329497) (Avitech Solutions LTD) | 16 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329504](https://asrank.caida.org/asns/329504) (Vlicom Networks Limited) | 23 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329535](https://asrank.caida.org/asns/329535) (ONSITE AFRICA LTD) | 34 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329630](https://asrank.caida.org/asns/329630) (Tego Networks LTD) | 43 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS329656](https://asrank.caida.org/asns/329656) (Skysurf Limited) | 6 | 1.00 | [AS60171](https://asrank.caida.org/asns/60171) (100%) |
| [AS329660](https://asrank.caida.org/asns/329660) (Asatel Technologies LTD) | 16 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329703](https://asrank.caida.org/asns/329703) (Wekkitech) | 12 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS329715](https://asrank.caida.org/asns/329715) (BENJILINK LTD) | 34 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS329741](https://asrank.caida.org/asns/329741) (Dot Optimas Communicatio.) | 22 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |


### November 2026

Chokepoint coverage: **47.7%** of international tests traverse the single most-used transit AS (AS327708), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.301$, top operator AS327708 carries 49.1% of tests (64 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.302$, top operator AS327708 carries 49.2% of tests (69 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.302$, top operator AS327708 carries 49.1% of tests (66 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS327708](https://asrank.caida.org/asns/327708) | Airtel Rwanda AS327708 | RW | 926 | 47.7% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Telecommunications Ltd | GB | 392 | 20.2% |
| 3 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 176 | 9.1% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 166 | 8.5% |
| 5 | [AS9129](https://asrank.caida.org/asns/9129) | MTN SA | ZA | 91 | 4.7% |
| 6 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 85 | 4.4% |
| 7 | [AS58453](https://asrank.caida.org/asns/58453) | China Mobile International | HK | 69 | 3.6% |
| 8 | [AS37271](https://asrank.caida.org/asns/37271) | Workonline Communications | ZA | 35 | 1.8% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 33 | 1.7% |
| 10 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 32 | 1.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9129](https://asrank.caida.org/asns/9129) (MTN SA) | 24 | 0.92 | [AS16637](https://asrank.caida.org/asns/16637) (96%) |
| [AS12455](https://asrank.caida.org/asns/12455) (Kenyan Post & Telecommun.) | 63 | 0.93 | [AS37100](https://asrank.caida.org/asns/37100) (90%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 193 | 0.55 | [AS30844](https://asrank.caida.org/asns/30844) (71%) |
| [AS15399](https://asrank.caida.org/asns/15399) (Wananchi Group (Kenya) L.) | 9 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS15808](https://asrank.caida.org/asns/15808) (ACCESSKENYA GROUP LTD is.) | 5 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (80%) |
| [AS33771](https://asrank.caida.org/asns/33771) (Safaricom Limited) | 46 | 0.37 | [AS36994](https://asrank.caida.org/asns/36994) (50%) |
| [AS36866](https://asrank.caida.org/asns/36866) (Jamii Telecommunications.) | 10 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS36914](https://asrank.caida.org/asns/36914) (Kenya Education Network) | 7 | 1.00 | [AS174](https://asrank.caida.org/asns/174) (100%) |
| [AS36926](https://asrank.caida.org/asns/36926) (Airtel Networks Kenya Li.) | 1,021 | 0.90 | [AS327708](https://asrank.caida.org/asns/327708) (90%) |
| [AS37061](https://asrank.caida.org/asns/37061) (Safaricom Limited) | 9 | 0.80 | [AS36994](https://asrank.caida.org/asns/36994) (89%) |
| [AS327972](https://asrank.caida.org/asns/327972) (Mawingu Networks Ltd) | 200 | 0.97 | [AS30844](https://asrank.caida.org/asns/30844) (98%) |
| [AS328331](https://asrank.caida.org/asns/328331) (POA INTERNET KENYA LIMIT.) | 21 | 0.51 | [AS37662](https://asrank.caida.org/asns/37662) (57%) |
| [AS328856](https://asrank.caida.org/asns/328856) (VIJIJI CONNECT) | 34 | 1.00 | [AS58453](https://asrank.caida.org/asns/58453) (100%) |
| [AS329192](https://asrank.caida.org/asns/329192) (Optinode Group) | 38 | 0.81 | [AS58453](https://asrank.caida.org/asns/58453) (89%) |
| [AS329198](https://asrank.caida.org/asns/329198) (CELCOM NETWORKS) | 19 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS329254](https://asrank.caida.org/asns/329254) (TRUTH WIRELESS) | 11 | 0.54 | [AS23764](https://asrank.caida.org/asns/23764) (64%) |
| [AS329422](https://asrank.caida.org/asns/329422) (Safhome Fibre) | 19 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS329452](https://asrank.caida.org/asns/329452) (Alwen Networks Co. Limit.) | 34 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |
| [AS329497](https://asrank.caida.org/asns/329497) (Avitech Solutions LTD) | 23 | 0.66 | [AS16637](https://asrank.caida.org/asns/16637) (78%) |
| [AS329504](https://asrank.caida.org/asns/329504) (Vlicom Networks Limited) | 7 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329535](https://asrank.caida.org/asns/329535) (ONSITE AFRICA LTD) | 6 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |
| [AS329630](https://asrank.caida.org/asns/329630) (Tego Networks LTD) | 26 | 0.86 | [AS174](https://asrank.caida.org/asns/174) (92%) |
| [AS329660](https://asrank.caida.org/asns/329660) (Asatel Technologies LTD) | 39 | 1.00 | [AS16637](https://asrank.caida.org/asns/16637) (100%) |
| [AS329715](https://asrank.caida.org/asns/329715) (BENJILINK LTD) | 25 | 0.92 | [AS37662](https://asrank.caida.org/asns/37662) (96%) |
| [AS329741](https://asrank.caida.org/asns/329741) (Dot Optimas Communicatio.) | 23 | 1.00 | [AS37100](https://asrank.caida.org/asns/37100) (100%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1101), and lowest for **1 AS hops** (mean loss 0.0009). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 21 | 0.0008 | 0.0009 | [0.0006, 0.0012] |
| 2 | 2,723 | 0.0234 | 0.0659 | [0.0000, 0.1228] |
| 3 | 185 | 0.0843 | 0.1101 | [0.0393, 0.1785] |
| 4 | 603 | 0.0629 | 0.0953 | [0.0002, 0.1640] |
| 5 | 76 | 0.0002 | 0.0439 | [0.0000, 0.0583] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1042), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 714 | 13 | 0.0103 | 0.0442 |
| 50–200 km | 624 | 50 | 0.0530 | 0.0763 |
| 200–1,000 km | 2,257 | 446 | 0.0719 | 0.0887 |
| 1,000–5,000 km | 309 | 3,928 | 0.0861 | 0.1015 |
| $>5{,}000$ km | 805 | 13,370 | 0.0693 | 0.1042 |

### February 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1490), and lowest for **2 AS hops** (mean loss 0.0675). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 9,683 | 0.0313 | 0.0675 | [0.0007, 0.1134] |
| 3 | 473 | 0.0975 | 0.1283 | [0.0334, 0.2128] |
| 4 | 1,096 | 0.1239 | 0.1490 | [0.0170, 0.2600] |
| 5 | 51 | 0.0025 | 0.0796 | [0.0001, 0.1972] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1687), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 4,052 | 13 | 0.0300 | 0.0667 |
| 50–200 km | 4,258 | 50 | 0.0381 | 0.0675 |
| 200–1,000 km | 6,704 | 341 | 0.0775 | 0.0937 |
| 1,000–5,000 km | 663 | 3,891 | 0.0842 | 0.1009 |
| $>5{,}000$ km | 1,006 | 18,023 | 0.1601 | 0.1687 |

### March 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1537), and lowest for **2 AS hops** (mean loss 0.0651). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 18,655 | 0.0273 | 0.0651 | [0.0007, 0.1099] |
| 3 | 653 | 0.1181 | 0.1537 | [0.0485, 0.2623] |
| 4 | 746 | 0.0701 | 0.0914 | [0.0015, 0.1383] |
| 5 | 26 | 0.1885 | 0.1483 | [0.0000, 0.2566] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1146), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 13,430 | 13 | 0.0374 | 0.0666 |
| 50–200 km | 4,532 | 52 | 0.0259 | 0.0667 |
| 200–1,000 km | 5,743 | 446 | 0.0964 | 0.1061 |
| 1,000–5,000 km | 1,110 | 3,891 | 0.0825 | 0.1015 |
| $>5{,}000$ km | 292 | 5,746 | 0.0901 | 0.1146 |

### April 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1152), and lowest for **2 AS hops** (mean loss 0.0776). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 8,227 | 0.0432 | 0.0776 | [0.0008, 0.1347] |
| 3 | 88 | 0.0924 | 0.1152 | [0.0253, 0.1737] |
| 4 | 50 | 0.0757 | 0.0959 | [0.0000, 0.1363] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1195), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6,865 | 13 | 0.0474 | 0.0703 |
| 50–200 km | 499 | 52 | 0.0279 | 0.0663 |
| 200–1,000 km | 5,564 | 446 | 0.0721 | 0.0914 |
| 1,000–5,000 km | 8 | 1,483 | 0.1315 | 0.1195 |
| $>5{,}000$ km | 50 | 7,192 | 0.0652 | 0.0932 |

### May 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1365), and lowest for **4 AS hops** (mean loss 0.0564). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 14,453 | 0.0647 | 0.0840 | [0.0023, 0.1368] |
| 3 | 701 | 0.1298 | 0.1365 | [0.0857, 0.1780] |
| 4 | 29 | 0.0037 | 0.0564 | [0.0000, 0.1044] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1075), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 12,512 | 13 | 0.0674 | 0.0821 |
| 50–200 km | 985 | 61 | 0.0834 | 0.0916 |
| 200–1,000 km | 11,330 | 446 | 0.0805 | 0.0937 |
| 1,000–5,000 km | 71 | 1,338 | 0.0936 | 0.0899 |
| $>5{,}000$ km | 27 | 13,377 | 0.0037 | 0.1075 |

### June 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1253), and lowest for **2 AS hops** (mean loss 0.1101). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 12,458 | 0.0893 | 0.1101 | [0.0069, 0.1753] |
| 3 | 505 | 0.1081 | 0.1126 | [0.0166, 0.1631] |
| 4 | 93 | 0.0764 | 0.1135 | [0.0043, 0.2040] |
| 5 | 8 | 0.1191 | 0.1253 | [0.1119, 0.1751] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1328), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 10,591 | 13 | 0.0646 | 0.0851 |
| 50–200 km | 1,193 | 52 | 0.0285 | 0.0676 |
| 200–1,000 km | 10,730 | 308 | 0.1184 | 0.1328 |
| 1,000–5,000 km | 36 | 1,369 | 0.0024 | 0.0579 |
| $>5{,}000$ km | 123 | 19,284 | 0.0927 | 0.1097 |

### July 2025

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1449), and lowest for **4 AS hops** (mean loss 0.0716). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 9,189 | 0.0498 | 0.0822 | [0.0030, 0.1210] |
| 3 | 4,644 | 0.0250 | 0.0840 | [0.0000, 0.1431] |
| 4 | 1,012 | 0.0021 | 0.0716 | [0.0000, 0.1128] |
| 5 | 72 | 0.1985 | 0.1449 | [0.0158, 0.2336] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1022), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 9,439 | 27 | 0.0654 | 0.0841 |
| 50–200 km | 2,310 | 50 | 0.0326 | 0.0827 |
| 200–1,000 km | 13,066 | 297 | 0.0806 | 0.0990 |
| 1,000–5,000 km | 1,041 | 1,384 | 0.0270 | 0.0764 |
| $>5{,}000$ km | 3,290 | 19,297 | 0.0607 | 0.1022 |

### August 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0919), and lowest for **1 AS hops** (mean loss 0.0086). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 52 | 0.0025 | 0.0086 | [0.0014, 0.0133] |
| 2 | 2,332 | 0.0683 | 0.0919 | [0.0084, 0.1412] |
| 3 | 632 | 0.0049 | 0.0496 | [0.0000, 0.0721] |
| 4 | 16 | 0.0203 | 0.0470 | [0.0000, 0.0461] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1500), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,028 | 37 | 0.0746 | 0.0927 |
| 50–200 km | 854 | 127 | 0.0052 | 0.0460 |
| 200–1,000 km | 174 | 767 | 0.0441 | 0.0918 |
| 1,000–5,000 km | 73 | 2,925 | 0.1192 | 0.1500 |
| $>5{,}000$ km | 471 | 18,230 | 0.0820 | 0.1217 |

### September 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0721), and lowest for **1 AS hops** (mean loss 0.0063). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 16 | 0.0011 | 0.0063 | [0.0000, 0.0062] |
| 2 | 1,683 | 0.0457 | 0.0721 | [0.0051, 0.1125] |
| 3 | 756 | 0.0024 | 0.0416 | [0.0000, 0.0213] |
| 4 | 7 | 0.0096 | 0.0305 | [0.0001, 0.0222] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1698), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,829 | 20 | 0.0492 | 0.0708 |
| 50–200 km | 965 | 144 | 0.0027 | 0.0433 |
| 200–1,000 km | 54 | 726 | 0.1310 | 0.1698 |
| 1,000–5,000 km | 58 | 2,965 | 0.0197 | 0.0821 |
| $>5{,}000$ km | 289 | 16,590 | 0.1097 | 0.1414 |

### October 2025

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0870), and lowest for **4 AS hops** (mean loss 0.0617). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,841 | 0.0283 | 0.0624 | [0.0035, 0.0936] |
| 3 | 259 | 0.0475 | 0.0870 | [0.0040, 0.1354] |
| 4 | 10 | 0.0514 | 0.0617 | [0.0236, 0.0990] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0712), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 4,228 | 13 | 0.0415 | 0.0712 |
| 50–200 km | 334 | 86 | 0.0226 | 0.0548 |
| 200–1,000 km | 293 | 830 | 0.0085 | 0.0510 |
| 1,000–5,000 km | 150 | 1,338 | 0.0130 | 0.0562 |
| $>5{,}000$ km | 720 | 25,782 | 0.0206 | 0.0633 |

### November 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1236), and lowest for **1 AS hops** (mean loss 0.0123). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 30 | 0.0002 | 0.0123 | [0.0000, 0.0044] |
| 2 | 2,363 | 0.0330 | 0.0637 | [0.0040, 0.1003] |
| 3 | 405 | 0.0041 | 0.0617 | [0.0000, 0.0985] |
| 4 | 5 | 0.0582 | 0.1236 | [0.0017, 0.1653] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0626), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,600 | 13 | 0.0289 | 0.0604 |
| 50–200 km | 140 | 52 | 0.0246 | 0.0521 |
| 200–1,000 km | 163 | 313 | 0.0045 | 0.0509 |
| 1,000–5,000 km | 420 | 1,403 | 0.0084 | 0.0626 |
| $>5{,}000$ km | 642 | 25,782 | 0.0148 | 0.0437 |

### December 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.1177), and lowest for **3 AS hops** (mean loss 0.0603). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 32 | 0.0857 | 0.1177 | [0.0414, 0.1608] |
| 2 | 1,589 | 0.0168 | 0.0605 | [0.0011, 0.0939] |
| 3 | 791 | 0.0160 | 0.0603 | [0.0001, 0.0879] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0843), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,197 | 13 | 0.0206 | 0.0627 |
| 50–200 km | 623 | 91 | 0.0070 | 0.0456 |
| 200–1,000 km | 9 | 540 | 0.0127 | 0.0386 |
| $>5{,}000$ km | 71 | 15,714 | 0.0422 | 0.0843 |

### January 2026

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.1234), and lowest for **2 AS hops** (mean loss 0.0770). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 95 | 0.0953 | 0.1234 | [0.0349, 0.1793] |
| 2 | 2,870 | 0.0514 | 0.0770 | [0.0029, 0.1159] |
| 3 | 1,181 | 0.0644 | 0.0806 | [0.0016, 0.1205] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1415), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,793 | 13 | 0.0573 | 0.0755 |
| 50–200 km | 1,026 | 63 | 0.0375 | 0.0762 |
| 200–1,000 km | 349 | 308 | 0.0708 | 0.0891 |
| 1,000–5,000 km | 224 | 1,686 | 0.0417 | 0.0655 |
| $>5{,}000$ km | 214 | 15,946 | 0.0967 | 0.1415 |

### February 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0805), and lowest for **2 AS hops** (mean loss 0.0725). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,130 | 0.0416 | 0.0725 | [0.0008, 0.1160] |
| 3 | 929 | 0.0598 | 0.0805 | [0.0031, 0.1252] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1238), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 3,071 | 13 | 0.0548 | 0.0779 |
| 50–200 km | 217 | 50 | 0.0089 | 0.0493 |
| 200–1,000 km | 77 | 301 | 0.0673 | 0.0822 |
| $>5{,}000$ km | 2 | 6,932 | 0.1238 | 0.1238 |

### March 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1057), and lowest for **4 AS hops** (mean loss 0.0715). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,563 | 0.0464 | 0.0740 | [0.0023, 0.1198] |
| 3 | 342 | 0.0902 | 0.1057 | [0.0407, 0.1506] |
| 4 | 150 | 0.0293 | 0.0715 | [0.0048, 0.0915] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1422), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 4,055 | 13 | 0.0502 | 0.0753 |
| 50–200 km | 343 | 83 | 0.0581 | 0.0769 |
| 200–1,000 km | 63 | 896 | 0.0981 | 0.1151 |
| $>5{,}000$ km | 6 | 8,255 | 0.1096 | 0.1422 |

### April 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.1088), and lowest for **2 AS hops** (mean loss 0.0670). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,284 | 0.0447 | 0.0670 | [0.0013, 0.1107] |
| 3 | 419 | 0.0976 | 0.1088 | [0.0466, 0.1492] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1155), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1,356 | 13 | 0.0540 | 0.0722 |
| 50–200 km | 283 | 52 | 0.0587 | 0.0799 |
| 200–1,000 km | 122 | 896 | 0.1082 | 0.1155 |
| $>5{,}000$ km | 9 | 7,918 | 0.0216 | 0.0363 |

### May 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1542), and lowest for **5 AS hops** (mean loss 0.0670). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 7,707 | 0.0525 | 0.0746 | [0.0034, 0.1191] |
| 3 | 2,114 | 0.0609 | 0.0821 | [0.0029, 0.1228] |
| 4 | 330 | 0.1277 | 0.1542 | [0.0338, 0.2219] |
| 5 | 11 | 0.0086 | 0.0670 | [0.0021, 0.0807] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1177), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 8,011 | 13 | 0.0501 | 0.0734 |
| 50–200 km | 1,584 | 52 | 0.0642 | 0.0795 |
| 200–1,000 km | 1,196 | 896 | 0.0893 | 0.1128 |
| 1,000–5,000 km | 7 | 4,848 | 0.0968 | 0.1177 |
| $>5{,}000$ km | 403 | 6,150 | 0.0867 | 0.1134 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0576), and lowest for **2 AS hops** (mean loss 0.0432). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 65 | 0.0024 | 0.0432 | [0.0006, 0.0431] |
| 3 | 6 | 0.0474 | 0.0576 | [0.0235, 0.0971] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0839), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 65 | 13 | 0.0024 | 0.0432 |
| $>5{,}000$ km | 16 | 15,961 | 0.0453 | 0.0839 |

### July 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1221), and lowest for **1 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 2 | 24,170 | 0.0369 | 0.0687 | [0.0015, 0.1107] |
| 3 | 9,526 | 0.0246 | 0.0651 | [0.0012, 0.1034] |
| 4 | 525 | 0.1002 | 0.1136 | [0.0222, 0.1746] |
| 5 | 109 | 0.1076 | 0.1221 | [0.0738, 0.1743] |
| 6 | 5 | 0.0222 | 0.0411 | [0.0115, 0.0310] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1602), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 34,321 | 13 | 0.0421 | 0.0712 |
| 50–200 km | 2,620 | 52 | 0.0247 | 0.0667 |
| 200–1,000 km | 1,216 | 337 | 0.0764 | 0.0869 |
| 1,000–5,000 km | 10 | 1,490 | 0.1774 | 0.1602 |
| $>5{,}000$ km | 3,115 | 8,211 | 0.0345 | 0.0714 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2476), and lowest for **1 AS hops** (mean loss 0.0219). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 244 | 0.0029 | 0.0219 | [0.0001, 0.0169] |
| 2 | 27,913 | 0.0462 | 0.0739 | [0.0016, 0.1182] |
| 3 | 2,996 | 0.0243 | 0.0755 | [0.0005, 0.1340] |
| 4 | 582 | 0.1051 | 0.1125 | [0.0195, 0.1744] |
| 5 | 1 | 0.2476 | 0.2476 | [0.2476, 0.2476] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1059), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 24,634 | 13 | 0.0523 | 0.0775 |
| 50–200 km | 5,652 | 128 | 0.0151 | 0.0593 |
| 200–1,000 km | 3,018 | 301 | 0.0823 | 0.0982 |
| 1,000–5,000 km | 288 | 1,254 | 0.0829 | 0.0965 |
| $>5{,}000$ km | 1,960 | 6,114 | 0.0883 | 0.1059 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1270), and lowest for **1 AS hops** (mean loss 0.0355). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 194 | 0.0016 | 0.0355 | [0.0000, 0.0373] |
| 2 | 42,270 | 0.0667 | 0.0978 | [0.0033, 0.1381] |
| 3 | 3,802 | 0.0427 | 0.0799 | [0.0013, 0.1232] |
| 4 | 1,231 | 0.1119 | 0.1270 | [0.0428, 0.1803] |
| 5 | 10 | 0.0410 | 0.0695 | [0.0243, 0.0688] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1400), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 30,657 | 13 | 0.0631 | 0.0939 |
| 50–200 km | 11,689 | 50 | 0.0657 | 0.1021 |
| 200–1,000 km | 6,790 | 301 | 0.0811 | 0.0951 |
| 1,000–5,000 km | 165 | 1,254 | 0.1256 | 0.1400 |
| $>5{,}000$ km | 4,235 | 8,211 | 0.0870 | 0.1115 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1154), and lowest for **2 AS hops** (mean loss 0.0808). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 52,656 | 0.0514 | 0.0808 | [0.0023, 0.1234] |
| 3 | 6,875 | 0.0628 | 0.0911 | [0.0028, 0.1421] |
| 4 | 162 | 0.1068 | 0.1154 | [0.0104, 0.1836] |
| 5 | 61 | 0.0931 | 0.1106 | [0.0089, 0.1641] |
| 7 | 2 | 0.0892 | 0.0892 | [0.0670, 0.1113] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0935), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 15,527 | 13 | 0.0633 | 0.0817 |
| 50–200 km | 35,048 | 149 | 0.0520 | 0.0840 |
| 200–1,000 km | 11,007 | 301 | 0.0658 | 0.0844 |
| 1,000–5,000 km | 429 | 1,147 | 0.0895 | 0.0935 |
| $>5{,}000$ km | 3,915 | 6,780 | 0.0499 | 0.0869 |

### November 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1479), and lowest for **6 AS hops** (mean loss 0.0222). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 88 | 0.0214 | 0.0363 | [0.0015, 0.0591] |
| 2 | 24,918 | 0.0486 | 0.0771 | [0.0028, 0.1206] |
| 3 | 4,393 | 0.0827 | 0.1062 | [0.0058, 0.1595] |
| 4 | 247 | 0.1207 | 0.1479 | [0.0611, 0.2168] |
| 5 | 9 | 0.1087 | 0.1352 | [0.0449, 0.1840] |
| 6 | 3 | 0.0234 | 0.0222 | [0.0149, 0.0300] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1315), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6,794 | 13 | 0.0755 | 0.0938 |
| 50–200 km | 4,488 | 52 | 0.0609 | 0.0874 |
| 200–1,000 km | 17,760 | 277 | 0.0439 | 0.0745 |
| 1,000–5,000 km | 561 | 1,254 | 0.1242 | 0.1315 |
| $>5{,}000$ km | 1,968 | 5,405 | 0.0966 | 0.1149 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 6.1% of schools (6 of 98) are underserved (RTT $\geq 190.5$ ms and loss $\geq 0.1226$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **98**
- Underserved (top quartile RTT + loss): **6** (6.1%)
- Thresholds: RTT $\geq 190.5$ ms, loss $\geq 0.1226$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 46 | 134.2 | 10.8 | 0.0115 | 3 |
| [AS327972](https://asrank.caida.org/asns/327972) | 25 | 28.0 | 3.0 | 0.1192 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 16 | 303.3 | 7.4 | 0.0474 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 5 | 302.7 | 4.3 | 0.1238 | 3 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 26.0 | 6.0 | 0.1306 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 26.8 | 27.9 | 0.0843 | 0 |
| [AS15399](https://asrank.caida.org/asns/15399) | 1 | 22.1 | 4.8 | 0.0814 | 0 |
| [AS49505](https://asrank.caida.org/asns/49505) | 1 | 4.0 | 11.3 | 0.0012 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 1.8 | 2.2 | 0.0000 | 0 |

### February 2025

11.6% of schools (11 of 95) are underserved (RTT $\geq 31.0$ ms and loss $\geq 0.1103$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **95**
- Underserved (top quartile RTT + loss): **11** (11.6%)
- Thresholds: RTT $\geq 31.0$ ms, loss $\geq 0.1103$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327972](https://asrank.caida.org/asns/327972) | 29 | 23.0 | 3.5 | 0.0937 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 24 | 29.6 | 15.2 | 0.1033 | 5 |
| [AS36926](https://asrank.caida.org/asns/36926) | 19 | 3.1 | 12.9 | 0.0005 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13 | 24.6 | 8.2 | 0.0394 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 6 | 320.9 | 3.8 | 0.2280 | 6 |
| [AS37219](https://asrank.caida.org/asns/37219) | 2 | 163.4 | 11.2 | 0.0199 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 25.8 | 84.0 | 0.0638 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 1 | 18.0 | 4.1 | 0.0942 | 0 |

### March 2025

10.7% of schools (13 of 121) are underserved (RTT $\geq 32.4$ ms and loss $\geq 0.1011$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **121**
- Underserved (top quartile RTT + loss): **13** (10.7%)
- Thresholds: RTT $\geq 32.4$ ms, loss $\geq 0.1011$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33771](https://asrank.caida.org/asns/33771) | 62 | 31.3 | 11.6 | 0.0288 | 12 |
| [AS36926](https://asrank.caida.org/asns/36926) | 20 | 18.5 | 9.2 | 0.0121 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 14 | 23.9 | 9.7 | 0.0309 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 10 | 24.3 | 2.9 | 0.0973 | 1 |
| [AS30844](https://asrank.caida.org/asns/30844) | 7 | 9.6 | 7.7 | 0.0159 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 20.9 | 4.5 | 0.0856 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 2 | 18.8 | 5.4 | 0.0055 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 7.2 | 9.1 | 0.0730 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 32.0 | 4.5 | 0.1530 | 0 |
| [AS328490](https://asrank.caida.org/asns/328490) | 1 | 3.8 | 2.9 | 0.1311 | 0 |
| [AS328734](https://asrank.caida.org/asns/328734) | 1 | 16.0 | 2.2 | 0.0335 | 0 |

### April 2025

Only 1.4% of schools (1 of 74) are underserved (RTT $\geq 24.2$ ms and loss $\geq 0.0735$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **74**
- Underserved (top quartile RTT + loss): **1** (1.4%)
- Thresholds: RTT $\geq 24.2$ ms, loss $\geq 0.0735$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 24 | 8.7 | 11.4 | 0.0249 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 17 | 19.0 | 2.8 | 0.0715 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 15 | 23.6 | 8.8 | 0.0518 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 7 | 7.8 | 24.6 | 0.0009 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 6 | 9.2 | 7.8 | 0.0152 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 2 | 34.8 | 3.7 | 0.1176 | 1 |
| [AS36866](https://asrank.caida.org/asns/36866) | 1 | 19.1 | 3.8 | 0.0054 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 8.8 | 3.1 | 0.0526 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 1 | 20.5 | 3.7 | 0.1080 | 0 |

### May 2025

Only 6.8% of schools (10 of 148) are underserved (RTT $\geq 30.6$ ms and loss $\geq 0.0935$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **148**
- Underserved (top quartile RTT + loss): **10** (6.8%)
- Thresholds: RTT $\geq 30.6$ ms, loss $\geq 0.0935$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33771](https://asrank.caida.org/asns/33771) | 42 | 32.2 | 13.6 | 0.0488 | 9 |
| [AS36926](https://asrank.caida.org/asns/36926) | 30 | 3.0 | 15.2 | 0.0097 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 28 | 24.4 | 7.6 | 0.0663 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 27 | 21.4 | 4.3 | 0.0917 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 8 | 9.5 | 6.6 | 0.0383 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 7 | 193.0 | 8.9 | 0.0763 | 1 |
| [AS37061](https://asrank.caida.org/asns/37061) | 3 | 16.7 | 7.6 | 0.0872 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 21.0 | 4.6 | 0.1129 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 13.1 | 6.0 | 0.0005 | 0 |

### June 2025

Only 7.4% of schools (11 of 149) are underserved (RTT $\geq 34.1$ ms and loss $\geq 0.1176$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **149**
- Underserved (top quartile RTT + loss): **11** (7.4%)
- Thresholds: RTT $\geq 34.1$ ms, loss $\geq 0.1176$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33771](https://asrank.caida.org/asns/33771) | 50 | 31.8 | 10.7 | 0.1010 | 5 |
| [AS36926](https://asrank.caida.org/asns/36926) | 24 | 3.3 | 13.1 | 0.0767 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 24 | 25.0 | 3.3 | 0.1069 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 19 | 23.8 | 7.1 | 0.0753 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 16 | 189.5 | 7.8 | 0.0691 | 2 |
| [AS30844](https://asrank.caida.org/asns/30844) | 7 | 14.9 | 5.8 | 0.0563 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 3 | 40.8 | 1.0 | 0.1685 | 2 |
| [AS37219](https://asrank.caida.org/asns/37219) | 2 | 6.6 | 22.6 | 0.0167 | 0 |
| [AS12455](https://asrank.caida.org/asns/12455) | 1 | 31.5 | 3.1 | 0.0000 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 1 | 23.4 | 3.5 | 0.0198 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 1 | 22.0 | 1.5 | 0.1370 | 0 |
| [AS328490](https://asrank.caida.org/asns/328490) | 1 | 50.6 | 2.5 | 0.1665 | 1 |

### July 2025

Only 4.2% of schools (9 of 214) are underserved (RTT $\geq 35.9$ ms and loss $\geq 0.1040$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **214**
- Underserved (top quartile RTT + loss): **9** (4.2%)
- Thresholds: RTT $\geq 35.9$ ms, loss $\geq 0.1040$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33771](https://asrank.caida.org/asns/33771) | 55 | 32.8 | 11.7 | 0.0759 | 7 |
| [AS329014](https://asrank.caida.org/asns/329014) | 37 | 6.1 | 7.5 | 0.1037 | 0 |
| [AS36926](https://asrank.caida.org/asns/36926) | 35 | 172.3 | 7.2 | 0.0014 | 1 |
| [AS327972](https://asrank.caida.org/asns/327972) | 23 | 24.5 | 3.7 | 0.0888 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 22 | 23.0 | 7.5 | 0.0739 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 9 | 1.0 | 56.5 | 0.0685 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 9 | 11.5 | 4.3 | 0.0378 | 1 |
| [AS327708](https://asrank.caida.org/asns/327708) | 7 | 166.7 | 5.7 | 0.0071 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 3 | 7.6 | 53.3 | 0.0002 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 3 | 30.7 | 5.9 | 0.0501 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 2 | 1.3 | 61.8 | 0.1270 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 2 | 20.6 | 5.8 | 0.0057 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 2 | 82.0 | 14.5 | 0.0494 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 2 | 3.0 | 43.5 | 0.0215 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 22.8 | 2.3 | 0.1172 | 0 |
| [AS15399](https://asrank.caida.org/asns/15399) | 1 | 5.2 | 6.0 | 0.0057 | 0 |

### August 2025

Only 4.0% of schools (2 of 50) are underserved (RTT $\geq 24.7$ ms and loss $\geq 0.0851$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **50**
- Underserved (top quartile RTT + loss): **2** (4.0%)
- Thresholds: RTT $\geq 24.7$ ms, loss $\geq 0.0851$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 13 | 23.5 | 8.5 | 0.0747 | 1 |
| [AS30844](https://asrank.caida.org/asns/30844) | 7 | 9.9 | 7.6 | 0.0149 | 0 |
| [AS36926](https://asrank.caida.org/asns/36926) | 7 | 25.5 | 5.7 | 0.0002 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 5 | 1.0 | 53.0 | 0.0636 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 3 | 1.7 | 89.8 | 0.0918 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 3 | 211.0 | 5.1 | 0.0251 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 3 | 3.0 | 55.6 | 0.0265 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 2 | 22.6 | 4.6 | 0.1044 | 1 |
| [AS37219](https://asrank.caida.org/asns/37219) | 2 | 91.7 | 18.0 | 0.0378 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 18.5 | 2.7 | 0.1247 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 1 | 33.5 | 16.4 | 0.0461 | 0 |
| [AS36914](https://asrank.caida.org/asns/36914) | 1 | 1.5 | 33.3 | 0.0032 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 21.3 | 4.6 | 0.0889 | 0 |

### September 2025

Only 5.3% of schools (4 of 76) are underserved (RTT $\geq 27.2$ ms and loss $\geq 0.0806$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **76**
- Underserved (top quartile RTT + loss): **4** (5.3%)
- Thresholds: RTT $\geq 27.2$ ms, loss $\geq 0.0806$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS327972](https://asrank.caida.org/asns/327972) | 21 | 23.4 | 2.9 | 0.0777 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13 | 23.1 | 7.1 | 0.0625 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 9 | 33.3 | 13.1 | 0.0195 | 1 |
| [AS30844](https://asrank.caida.org/asns/30844) | 8 | 10.8 | 5.1 | 0.0103 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 8 | 1.0 | 51.5 | 0.0581 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 6 | 117.1 | 10.5 | 0.0349 | 0 |
| [AS36926](https://asrank.caida.org/asns/36926) | 4 | 20.1 | 5.8 | 0.0260 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 3 | 1.0 | 78.5 | 0.1191 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 19.2 | 4.9 | 0.0891 | 0 |
| [AS36914](https://asrank.caida.org/asns/36914) | 1 | 3.0 | 83.4 | 0.0015 | 0 |
| [AS329437](https://asrank.caida.org/asns/329437) | 1 | 3.3 | 11.7 | 0.0756 | 0 |

### October 2025

Only 3.0% of schools (4 of 133) are underserved (RTT $\geq 25.8$ ms and loss $\geq 0.0621$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **133**
- Underserved (top quartile RTT + loss): **4** (3.0%)
- Thresholds: RTT $\geq 25.8$ ms, loss $\geq 0.0621$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 43 | 24.7 | 5.4 | 0.0113 | 1 |
| [AS327972](https://asrank.caida.org/asns/327972) | 38 | 22.4 | 4.3 | 0.0607 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 19 | 23.6 | 5.2 | 0.0401 | 1 |
| [AS33771](https://asrank.caida.org/asns/33771) | 9 | 29.8 | 17.6 | 0.0141 | 1 |
| [AS212238](https://asrank.caida.org/asns/212238) | 7 | 1.0 | 51.1 | 0.0531 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 6 | 10.2 | 5.5 | 0.0144 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 3 | 1.7 | 95.8 | 0.0798 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 3 | 3.0 | 53.5 | 0.0232 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 15.8 | 8.4 | 0.0407 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 6.0 | 26.0 | 0.0014 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1 | 27.1 | 6.3 | 0.0130 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 1 | 17.3 | 5.5 | 0.1155 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 1 | 4.8 | 7.4 | 0.0891 | 0 |

### November 2025

Only 6.1% of schools (3 of 49) are underserved (RTT $\geq 26.3$ ms and loss $\geq 0.0343$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **49**
- Underserved (top quartile RTT + loss): **3** (6.1%)
- Thresholds: RTT $\geq 26.3$ ms, loss $\geq 0.0343$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 17 | 23.8 | 5.9 | 0.0308 | 1 |
| [AS327708](https://asrank.caida.org/asns/327708) | 7 | 25.6 | 9.8 | 0.0055 | 0 |
| [AS36926](https://asrank.caida.org/asns/36926) | 6 | 28.1 | 6.5 | 0.0055 | 1 |
| [AS212238](https://asrank.caida.org/asns/212238) | 4 | 1.3 | 61.7 | 0.0281 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 3 | 13.5 | 8.4 | 0.0861 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 2 | 4.8 | 5.5 | 0.0105 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 2 | 21.8 | 60.2 | 0.0058 | 0 |
| [AS43350](https://asrank.caida.org/asns/43350) | 2 | 2.9 | 72.6 | 0.0105 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 2 | 8.6 | 81.7 | 0.0124 | 0 |
| [AS208172](https://asrank.caida.org/asns/208172) | 2 | 31.0 | 45.3 | 0.0000 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 2 | 20.6 | 4.1 | 0.0778 | 1 |

### December 2025

Only 7.7% of schools (4 of 52) are underserved (RTT $\geq 26.8$ ms and loss $\geq 0.0451$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **52**
- Underserved (top quartile RTT + loss): **4** (7.7%)
- Thresholds: RTT $\geq 26.8$ ms, loss $\geq 0.0451$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 27 | 25.2 | 7.4 | 0.0102 | 1 |
| [AS327972](https://asrank.caida.org/asns/327972) | 7 | 23.7 | 4.5 | 0.0525 | 1 |
| [AS37061](https://asrank.caida.org/asns/37061) | 5 | 19.6 | 3.7 | 0.0636 | 2 |
| [AS36866](https://asrank.caida.org/asns/36866) | 5 | 21.0 | 6.1 | 0.0060 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3 | 23.2 | 5.8 | 0.0969 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 3 | 5.7 | 4.0 | 0.0013 | 0 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1 | 1.6 | 91.5 | 0.1109 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 1 | 0.9 | 54.3 | 0.0013 | 0 |

### January 2026

Only 8.4% of schools (7 of 83) are underserved (RTT $\geq 24.3$ ms and loss $\geq 0.0865$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **83**
- Underserved (top quartile RTT + loss): **7** (8.4%)
- Thresholds: RTT $\geq 24.3$ ms, loss $\geq 0.0865$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 20 | 24.2 | 7.9 | 0.0231 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 13 | 20.5 | 5.2 | 0.0083 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 12 | 20.5 | 6.2 | 0.0692 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 8 | 23.3 | 7.8 | 0.0856 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 8 | 31.2 | 14.8 | 0.0970 | 4 |
| [AS49981](https://asrank.caida.org/asns/49981) | 7 | 1.6 | 72.3 | 0.1057 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 4 | 17.0 | 5.8 | 0.0239 | 0 |
| [AS12455](https://asrank.caida.org/asns/12455) | 2 | 10.4 | 22.7 | 0.0209 | 0 |
| [AS9009](https://asrank.caida.org/asns/9009) | 2 | 18.5 | 55.3 | 0.0537 | 0 |
| [AS327708](https://asrank.caida.org/asns/327708) | 2 | 14.6 | 7.3 | 0.0690 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 2 | 4.1 | 11.3 | 0.0947 | 0 |
| [AS212238](https://asrank.caida.org/asns/212238) | 1 | 1.8 | 50.3 | 0.0302 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 1 | 25.5 | 3.5 | 0.1058 | 1 |
| [AS329452](https://asrank.caida.org/asns/329452) | 1 | 4.0 | 11.5 | 0.0986 | 0 |

### February 2026

Only 5.6% of schools (4 of 71) are underserved (RTT $\geq 25.0$ ms and loss $\geq 0.0774$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **71**
- Underserved (top quartile RTT + loss): **4** (5.6%)
- Thresholds: RTT $\geq 25.0$ ms, loss $\geq 0.0774$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 31 | 24.2 | 8.9 | 0.0203 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 10 | 18.6 | 15.4 | 0.1194 | 4 |
| [AS327972](https://asrank.caida.org/asns/327972) | 9 | 23.8 | 5.2 | 0.0708 | 0 |
| [AS12455](https://asrank.caida.org/asns/12455) | 8 | 11.8 | 22.3 | 0.0231 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4 | 23.1 | 8.6 | 0.1027 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 3 | 5.1 | 7.1 | 0.0000 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 1 | 17.8 | 7.4 | 0.0090 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 55.6 | 2.4 | 0.0600 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 1 | 20.5 | 6.0 | 0.1454 | 0 |
| [AS329452](https://asrank.caida.org/asns/329452) | 1 | 4.0 | 11.8 | 0.1040 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 1 | 4.0 | 11.1 | 0.1014 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 1 | 8.0 | 3.3 | 0.0374 | 0 |

### March 2026

Only 2.9% of schools (3 of 105) are underserved (RTT $\geq 24.9$ ms and loss $\geq 0.0678$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **105**
- Underserved (top quartile RTT + loss): **3** (2.9%)
- Thresholds: RTT $\geq 24.9$ ms, loss $\geq 0.0678$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 49 | 24.8 | 8.1 | 0.0198 | 1 |
| [AS327972](https://asrank.caida.org/asns/327972) | 15 | 21.0 | 5.5 | 0.0605 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 13 | 23.7 | 6.9 | 0.0729 | 1 |
| [AS12455](https://asrank.caida.org/asns/12455) | 8 | 12.8 | 13.5 | 0.0097 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 5 | 5.3 | 7.7 | 0.0008 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 3 | 33.3 | 10.6 | 0.0568 | 1 |
| [AS329656](https://asrank.caida.org/asns/329656) | 2 | 9.4 | 3.1 | 0.0548 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 20.7 | 5.0 | 0.0707 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 2 | 4.1 | 11.3 | 0.0938 | 0 |
| [AS329452](https://asrank.caida.org/asns/329452) | 2 | 3.9 | 10.2 | 0.0959 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 1 | 19.4 | 6.6 | 0.0003 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 1.5 | 13.6 | 0.0005 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1 | 12.5 | 2.2 | 0.1004 | 0 |
| [AS329101](https://asrank.caida.org/asns/329101) | 1 | 5.0 | 22.3 | 0.0283 | 0 |

### April 2026

Only 2.1% of schools (1 of 48) are underserved (RTT $\geq 25.1$ ms and loss $\geq 0.0860$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **48**
- Underserved (top quartile RTT + loss): **1** (2.1%)
- Thresholds: RTT $\geq 25.1$ ms, loss $\geq 0.0860$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 20 | 25.0 | 7.6 | 0.0158 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 8 | 23.4 | 5.5 | 0.0971 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 4 | 25.2 | 4.1 | 0.0261 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 3 | 17.5 | 6.8 | 0.0782 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 3 | 5.4 | 6.8 | 0.0000 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 3 | 11.5 | 4.4 | 0.1302 | 1 |
| [AS12455](https://asrank.caida.org/asns/12455) | 2 | 9.8 | 46.6 | 0.0060 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 2 | 7.6 | 3.6 | 0.0905 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 1 | 16.7 | 8.1 | 0.0001 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 1 | 4.5 | 16.7 | 0.0727 | 0 |
| [AS329452](https://asrank.caida.org/asns/329452) | 1 | 4.4 | 10.4 | 0.0992 | 0 |

### May 2026

Only 8.8% of schools (12 of 137) are underserved (RTT $\geq 25.7$ ms and loss $\geq 0.0859$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **137**
- Underserved (top quartile RTT + loss): **12** (8.8%)
- Thresholds: RTT $\geq 25.7$ ms, loss $\geq 0.0859$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 49 | 24.5 | 6.4 | 0.0188 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 25 | 23.0 | 5.9 | 0.0871 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 21 | 33.1 | 14.1 | 0.0448 | 6 |
| [AS327972](https://asrank.caida.org/asns/327972) | 15 | 22.1 | 7.6 | 0.0742 | 1 |
| [AS12455](https://asrank.caida.org/asns/12455) | 10 | 11.0 | 34.7 | 0.0098 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 6 | 19.8 | 4.1 | 0.0032 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 4 | 9.8 | 3.4 | 0.0134 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 2 | 28.7 | 6.0 | 0.1424 | 2 |
| [AS328331](https://asrank.caida.org/asns/328331) | 2 | 30.4 | 1.1 | 0.0697 | 1 |
| [AS21826](https://asrank.caida.org/asns/21826) | 1 | 91.1 | 56.4 | 0.0968 | 1 |
| [AS329452](https://asrank.caida.org/asns/329452) | 1 | 4.0 | 12.8 | 0.1075 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 1 | 10.8 | 5.6 | 0.0971 | 0 |

### June 2026

A notable 33.3% of schools (1 of 3) fall into the underserved category (RTT $\geq 9.4$ ms and loss $\geq 0.0164$), suggesting widespread path-quality challenges rather than isolated problems.

- Schools with $\geq 5$ tests: **3**
- Underserved (top quartile RTT + loss): **1** (33.3%)
- Thresholds: RTT $\geq 9.4$ ms, loss $\geq 0.0164$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS15399](https://asrank.caida.org/asns/15399) | 2 | 7.8 | 12.3 | 0.0009 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 1 | 10.1 | 2.4 | 0.0319 | 1 |

### July 2026

Only 5.9% of schools (30 of 510) are underserved (RTT $\geq 26.8$ ms and loss $\geq 0.0883$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **510**
- Underserved (top quartile RTT + loss): **30** (5.9%)
- Thresholds: RTT $\geq 26.8$ ms, loss $\geq 0.0883$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS33771](https://asrank.caida.org/asns/33771) | 152 | 12.7 | 16.1 | 0.0610 | 18 |
| [AS36926](https://asrank.caida.org/asns/36926) | 132 | 26.3 | 5.5 | 0.0136 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 69 | 23.1 | 6.2 | 0.0731 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 38 | 22.3 | 7.1 | 0.0892 | 0 |
| [AS36866](https://asrank.caida.org/asns/36866) | 29 | 19.7 | 7.1 | 0.0010 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 21 | 19.4 | 2.7 | 0.1203 | 4 |
| [AS37061](https://asrank.caida.org/asns/37061) | 15 | 20.5 | 6.2 | 0.1040 | 4 |
| [AS328835](https://asrank.caida.org/asns/328835) | 11 | 3.3 | 22.2 | 0.0345 | 0 |
| [AS328987](https://asrank.caida.org/asns/328987) | 8 | 4.3 | 14.5 | 0.0913 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 5 | 5.0 | 10.0 | 0.0773 | 0 |
| [AS15399](https://asrank.caida.org/asns/15399) | 5 | 6.6 | 15.1 | 0.0007 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 5 | 4.1 | 4.6 | 0.0258 | 0 |
| [AS9129](https://asrank.caida.org/asns/9129) | 4 | 11.8 | 14.1 | 0.0377 | 0 |
| [AS12455](https://asrank.caida.org/asns/12455) | 4 | 49.7 | 13.7 | 0.0829 | 2 |
| [AS328490](https://asrank.caida.org/asns/328490) | 3 | 3.5 | 5.2 | 0.1238 | 0 |
| [AS328856](https://asrank.caida.org/asns/328856) | 3 | 4.2 | 25.6 | 0.0108 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 3 | 9.0 | 12.0 | 0.0179 | 0 |
| [AS329029](https://asrank.caida.org/asns/329029) | 1 | 3.4 | 14.3 | 0.0556 | 0 |
| [AS329409](https://asrank.caida.org/asns/329409) | 1 | 5.1 | 10.4 | 0.1413 | 0 |
| [AS329741](https://asrank.caida.org/asns/329741) | 1 | 3.8 | 18.6 | 0.0880 | 0 |

### August 2026

Only 6.5% of schools (36 of 556) are underserved (RTT $\geq 26.8$ ms and loss $\geq 0.0965$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **556**
- Underserved (top quartile RTT + loss): **36** (6.5%)
- Thresholds: RTT $\geq 26.8$ ms, loss $\geq 0.0965$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 182 | 26.1 | 6.0 | 0.0114 | 1 |
| [AS33771](https://asrank.caida.org/asns/33771) | 69 | 9.8 | 16.1 | 0.0640 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 68 | 22.7 | 6.3 | 0.0920 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 60 | 22.5 | 6.1 | 0.0719 | 1 |
| [AS36866](https://asrank.caida.org/asns/36866) | 45 | 20.5 | 5.5 | 0.0009 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 21 | 19.7 | 3.2 | 0.1264 | 8 |
| [AS329504](https://asrank.caida.org/asns/329504) | 18 | 157.4 | 7.3 | 0.1629 | 17 |
| [AS12455](https://asrank.caida.org/asns/12455) | 16 | 25.2 | 4.0 | 0.0082 | 0 |
| [AS37061](https://asrank.caida.org/asns/37061) | 10 | 22.6 | 5.7 | 0.1262 | 2 |
| [AS329660](https://asrank.caida.org/asns/329660) | 7 | 38.8 | 8.4 | 0.0771 | 2 |
| [AS15399](https://asrank.caida.org/asns/15399) | 7 | 5.3 | 23.2 | 0.0005 | 0 |
| [AS328835](https://asrank.caida.org/asns/328835) | 6 | 3.7 | 24.0 | 0.0084 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 5 | 4.4 | 9.8 | 0.1101 | 0 |
| [AS9129](https://asrank.caida.org/asns/9129) | 5 | 10.0 | 9.4 | 0.0513 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 4 | 6.6 | 5.4 | 0.0453 | 1 |
| [AS328987](https://asrank.caida.org/asns/328987) | 4 | 4.8 | 7.1 | 0.1516 | 0 |
| [AS328856](https://asrank.caida.org/asns/328856) | 4 | 4.2 | 21.8 | 0.0188 | 0 |
| [AS329192](https://asrank.caida.org/asns/329192) | 4 | 4.3 | 5.1 | 0.1064 | 0 |
| [AS36914](https://asrank.caida.org/asns/36914) | 4 | 6.8 | 33.3 | 0.0027 | 0 |
| [AS329715](https://asrank.caida.org/asns/329715) | 2 | 3.7 | 9.0 | 0.1148 | 0 |
| [AS328490](https://asrank.caida.org/asns/328490) | 2 | 7.3 | 3.1 | 0.0967 | 0 |
| [AS15808](https://asrank.caida.org/asns/15808) | 2 | 9.2 | 39.5 | 0.0578 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 2 | 13.7 | 3.9 | 0.0958 | 0 |
| [AS329741](https://asrank.caida.org/asns/329741) | 2 | 4.0 | 20.1 | 0.0871 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 0.9 | 71.9 | 0.0239 | 0 |
| [AS329177](https://asrank.caida.org/asns/329177) | 1 | 4.0 | 8.7 | 0.0629 | 0 |
| [AS329029](https://asrank.caida.org/asns/329029) | 1 | 3.3 | 20.1 | 0.0690 | 0 |
| [AS329422](https://asrank.caida.org/asns/329422) | 1 | 3.4 | 9.3 | 0.1119 | 0 |
| [AS329198](https://asrank.caida.org/asns/329198) | 1 | 18.1 | 6.0 | 0.1261 | 0 |
| [AS329437](https://asrank.caida.org/asns/329437) | 1 | 3.3 | 23.7 | 0.0888 | 0 |
| [AS329497](https://asrank.caida.org/asns/329497) | 1 | 3.5 | 4.8 | 0.1182 | 0 |

### September 2026

Only 6.7% of schools (46 of 685) are underserved (RTT $\geq 25.0$ ms and loss $\geq 0.1069$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **685**
- Underserved (top quartile RTT + loss): **46** (6.7%)
- Thresholds: RTT $\geq 25.0$ ms, loss $\geq 0.1069$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 161 | 24.6 | 6.7 | 0.0173 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 151 | 21.5 | 4.6 | 0.1029 | 3 |
| [AS33771](https://asrank.caida.org/asns/33771) | 88 | 15.6 | 19.0 | 0.0700 | 10 |
| [AS327972](https://asrank.caida.org/asns/327972) | 85 | 22.1 | 6.7 | 0.0864 | 3 |
| [AS36866](https://asrank.caida.org/asns/36866) | 51 | 19.8 | 5.4 | 0.0039 | 1 |
| [AS37061](https://asrank.caida.org/asns/37061) | 28 | 14.8 | 11.6 | 0.0783 | 6 |
| [AS328331](https://asrank.caida.org/asns/328331) | 17 | 17.0 | 2.7 | 0.1241 | 5 |
| [AS12455](https://asrank.caida.org/asns/12455) | 15 | 10.2 | 2.5 | 0.2765 | 0 |
| [AS329504](https://asrank.caida.org/asns/329504) | 15 | 154.0 | 7.5 | 0.1490 | 13 |
| [AS329660](https://asrank.caida.org/asns/329660) | 12 | 25.2 | 8.9 | 0.1180 | 4 |
| [AS328835](https://asrank.caida.org/asns/328835) | 10 | 4.2 | 24.4 | 0.0185 | 0 |
| [AS328987](https://asrank.caida.org/asns/328987) | 6 | 4.6 | 5.1 | 0.0391 | 0 |
| [AS9129](https://asrank.caida.org/asns/9129) | 5 | 9.9 | 10.2 | 0.0641 | 0 |
| [AS15399](https://asrank.caida.org/asns/15399) | 5 | 7.2 | 27.1 | 0.0006 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 5 | 4.8 | 12.5 | 0.0759 | 0 |
| [AS329497](https://asrank.caida.org/asns/329497) | 3 | 3.2 | 4.8 | 0.1038 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 3 | 3.3 | 6.8 | 0.0207 | 0 |
| [AS36914](https://asrank.caida.org/asns/36914) | 3 | 4.9 | 41.7 | 0.0138 | 0 |
| [AS329715](https://asrank.caida.org/asns/329715) | 2 | 3.1 | 14.6 | 0.0885 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 2 | 9.8 | 4.1 | 0.0560 | 0 |
| [AS329192](https://asrank.caida.org/asns/329192) | 2 | 4.3 | 4.8 | 0.1152 | 0 |
| [AS328856](https://asrank.caida.org/asns/328856) | 2 | 4.2 | 15.7 | 0.0438 | 0 |
| [AS329630](https://asrank.caida.org/asns/329630) | 2 | 6.9 | 10.3 | 0.0640 | 0 |
| [AS329422](https://asrank.caida.org/asns/329422) | 2 | 3.7 | 13.3 | 0.0835 | 0 |
| [AS37027](https://asrank.caida.org/asns/37027) | 1 | 1.8 | 15.7 | 0.0080 | 0 |
| [AS328475](https://asrank.caida.org/asns/328475) | 1 | 20.6 | 3.0 | 0.1496 | 0 |
| [AS328490](https://asrank.caida.org/asns/328490) | 1 | 2.5 | 38.0 | 0.1378 | 0 |
| [AS329198](https://asrank.caida.org/asns/329198) | 1 | 35.0 | 1.3 | 0.1487 | 1 |
| [AS329255](https://asrank.caida.org/asns/329255) | 1 | 9.6 | 9.7 | 0.1042 | 0 |
| [AS329261](https://asrank.caida.org/asns/329261) | 1 | 9.8 | 8.2 | 0.1325 | 0 |
| [AS329437](https://asrank.caida.org/asns/329437) | 1 | 3.2 | 28.4 | 0.0958 | 0 |
| [AS329556](https://asrank.caida.org/asns/329556) | 1 | 4.1 | 16.0 | 0.0457 | 0 |
| [AS329703](https://asrank.caida.org/asns/329703) | 1 | 5.8 | 9.5 | 0.0574 | 0 |
| [AS329741](https://asrank.caida.org/asns/329741) | 1 | 4.0 | 25.1 | 0.0695 | 0 |

### October 2026

Only 3.8% of schools (33 of 858) are underserved (RTT $\geq 26.4$ ms and loss $\geq 0.0991$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **858**
- Underserved (top quartile RTT + loss): **33** (3.8%)
- Thresholds: RTT $\geq 26.4$ ms, loss $\geq 0.0991$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 309 | 26.0 | 5.8 | 0.0291 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 197 | 21.2 | 5.8 | 0.0924 | 1 |
| [AS327972](https://asrank.caida.org/asns/327972) | 101 | 24.3 | 5.7 | 0.0940 | 11 |
| [AS33771](https://asrank.caida.org/asns/33771) | 86 | 13.9 | 17.6 | 0.0144 | 6 |
| [AS36866](https://asrank.caida.org/asns/36866) | 32 | 19.0 | 4.7 | 0.0774 | 0 |
| [AS12455](https://asrank.caida.org/asns/12455) | 30 | 23.6 | 2.8 | 0.0014 | 0 |
| [AS329504](https://asrank.caida.org/asns/329504) | 16 | 19.9 | 7.6 | 0.1240 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 15 | 15.3 | 5.0 | 0.1185 | 5 |
| [AS37061](https://asrank.caida.org/asns/37061) | 11 | 20.2 | 5.8 | 0.1001 | 2 |
| [AS329660](https://asrank.caida.org/asns/329660) | 10 | 28.8 | 7.9 | 0.1270 | 5 |
| [AS328835](https://asrank.caida.org/asns/328835) | 8 | 2.7 | 45.5 | 0.0220 | 0 |
| [AS9129](https://asrank.caida.org/asns/9129) | 5 | 10.1 | 12.4 | 0.0472 | 0 |
| [AS15399](https://asrank.caida.org/asns/15399) | 4 | 5.5 | 33.7 | 0.0006 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 3 | 3.3 | 7.3 | 0.0078 | 0 |
| [AS329715](https://asrank.caida.org/asns/329715) | 3 | 4.2 | 9.2 | 0.0901 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 3 | 5.3 | 10.9 | 0.0979 | 0 |
| [AS328490](https://asrank.caida.org/asns/328490) | 3 | 5.7 | 8.2 | 0.1409 | 0 |
| [AS328987](https://asrank.caida.org/asns/328987) | 2 | 5.0 | 11.9 | 0.0485 | 0 |
| [AS329630](https://asrank.caida.org/asns/329630) | 2 | 6.8 | 37.2 | 0.0202 | 0 |
| [AS329192](https://asrank.caida.org/asns/329192) | 2 | 4.5 | 5.5 | 0.1167 | 0 |
| [AS329422](https://asrank.caida.org/asns/329422) | 2 | 3.7 | 16.2 | 0.0909 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 2 | 13.6 | 2.6 | 0.0654 | 0 |
| [AS37129](https://asrank.caida.org/asns/37129) | 1 | 7.7 | 19.0 | 0.0422 | 0 |
| [AS328734](https://asrank.caida.org/asns/328734) | 1 | 9.0 | 4.3 | 0.1141 | 0 |
| [AS60171](https://asrank.caida.org/asns/60171) | 1 | 5.6 | 32.9 | 0.0592 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 17.1 | 42.5 | 0.1363 | 0 |
| [AS328856](https://asrank.caida.org/asns/328856) | 1 | 4.4 | 15.3 | 0.0386 | 0 |
| [AS329497](https://asrank.caida.org/asns/329497) | 1 | 3.6 | 5.4 | 0.0970 | 0 |
| [AS329437](https://asrank.caida.org/asns/329437) | 1 | 4.4 | 21.7 | 0.0869 | 0 |
| [AS329373](https://asrank.caida.org/asns/329373) | 1 | 180.5 | 4.7 | 0.0885 | 0 |
| [AS329198](https://asrank.caida.org/asns/329198) | 1 | 14.4 | 10.6 | 0.0932 | 0 |
| [AS329452](https://asrank.caida.org/asns/329452) | 1 | 14.7 | 4.7 | 0.0539 | 0 |
| [AS329703](https://asrank.caida.org/asns/329703) | 1 | 5.6 | 6.9 | 0.0585 | 0 |
| [AS329741](https://asrank.caida.org/asns/329741) | 1 | 5.0 | 19.0 | 0.0828 | 0 |

### November 2026

Only 4.2% of schools (27 of 643) are underserved (RTT $\geq 28.4$ ms and loss $\geq 0.1040$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **643**
- Underserved (top quartile RTT + loss): **27** (4.2%)
- Thresholds: RTT $\geq 28.4$ ms, loss $\geq 0.1040$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS36926](https://asrank.caida.org/asns/36926) | 273 | 27.1 | 5.1 | 0.0249 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 94 | 21.9 | 4.7 | 0.1031 | 0 |
| [AS327972](https://asrank.caida.org/asns/327972) | 92 | 24.4 | 5.7 | 0.0932 | 6 |
| [AS12455](https://asrank.caida.org/asns/12455) | 41 | 27.4 | 2.7 | 0.0000 | 0 |
| [AS33771](https://asrank.caida.org/asns/33771) | 39 | 8.5 | 14.7 | 0.0444 | 1 |
| [AS329504](https://asrank.caida.org/asns/329504) | 14 | 20.8 | 5.5 | 0.1550 | 2 |
| [AS329660](https://asrank.caida.org/asns/329660) | 14 | 43.5 | 7.5 | 0.1315 | 10 |
| [AS36866](https://asrank.caida.org/asns/36866) | 13 | 19.3 | 4.8 | 0.0070 | 0 |
| [AS328331](https://asrank.caida.org/asns/328331) | 7 | 19.5 | 3.9 | 0.0723 | 2 |
| [AS37061](https://asrank.caida.org/asns/37061) | 6 | 25.8 | 5.6 | 0.1202 | 1 |
| [AS329715](https://asrank.caida.org/asns/329715) | 5 | 4.5 | 10.4 | 0.0816 | 0 |
| [AS9129](https://asrank.caida.org/asns/9129) | 5 | 10.0 | 12.8 | 0.0689 | 0 |
| [AS15399](https://asrank.caida.org/asns/15399) | 5 | 5.3 | 32.4 | 0.0019 | 0 |
| [AS329741](https://asrank.caida.org/asns/329741) | 2 | 4.2 | 10.1 | 0.1055 | 0 |
| [AS328490](https://asrank.caida.org/asns/328490) | 2 | 4.4 | 23.6 | 0.1378 | 0 |
| [AS329497](https://asrank.caida.org/asns/329497) | 2 | 3.7 | 7.6 | 0.1030 | 0 |
| [AS329535](https://asrank.caida.org/asns/329535) | 2 | 4.1 | 11.7 | 0.1209 | 0 |
| [AS329198](https://asrank.caida.org/asns/329198) | 2 | 15.1 | 9.1 | 0.1211 | 0 |
| [AS329192](https://asrank.caida.org/asns/329192) | 2 | 4.0 | 4.3 | 0.1188 | 0 |
| [AS36914](https://asrank.caida.org/asns/36914) | 2 | 7.5 | 26.6 | 0.0152 | 0 |
| [AS30844](https://asrank.caida.org/asns/30844) | 2 | 9.3 | 3.6 | 0.2018 | 0 |
| [AS329452](https://asrank.caida.org/asns/329452) | 2 | 9.2 | 7.3 | 0.0895 | 0 |
| [AS329630](https://asrank.caida.org/asns/329630) | 2 | 7.1 | 8.9 | 0.0661 | 0 |
| [AS329422](https://asrank.caida.org/asns/329422) | 2 | 3.9 | 12.1 | 0.0981 | 0 |
| [AS15808](https://asrank.caida.org/asns/15808) | 1 | 14.9 | 14.8 | 0.0435 | 0 |
| [AS37129](https://asrank.caida.org/asns/37129) | 1 | 9.6 | 19.5 | 0.0363 | 0 |
| [AS37219](https://asrank.caida.org/asns/37219) | 1 | 7.9 | 60.4 | 0.0808 | 0 |
| [AS328734](https://asrank.caida.org/asns/328734) | 1 | 8.6 | 3.5 | 0.1425 | 0 |
| [AS60171](https://asrank.caida.org/asns/60171) | 1 | 6.9 | 34.4 | 0.0380 | 0 |
| [AS328987](https://asrank.caida.org/asns/328987) | 1 | 5.3 | 12.7 | 0.0997 | 0 |
| [AS328856](https://asrank.caida.org/asns/328856) | 1 | 4.4 | 10.8 | 0.0823 | 0 |
| [AS329341](https://asrank.caida.org/asns/329341) | 1 | 4.9 | 11.2 | 0.1140 | 0 |
| [AS329373](https://asrank.caida.org/asns/329373) | 1 | 180.2 | 9.7 | 0.1580 | 1 |
| [AS329437](https://asrank.caida.org/asns/329437) | 1 | 3.7 | 19.1 | 0.0849 | 0 |
| [AS329254](https://asrank.caida.org/asns/329254) | 1 | 9.7 | 22.7 | 0.1414 | 0 |
| [AS329656](https://asrank.caida.org/asns/329656) | 1 | 19.1 | 7.3 | 0.1259 | 0 |
| [AS329703](https://asrank.caida.org/asns/329703) | 1 | 7.6 | 3.2 | 0.0258 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 1,915 of 31,576 traceroutes (6.1%) were attributed to a school, covering 79 of 79 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 504 client IPs carry 79 schools: counting IPs overstates the school count by $6.38\times$. 15 IPs (3.0%) serve more than one school (up to 5), and 53 schools (67.1%) appear on more than one IP (up to 55). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 57 schools with at least 5 attributed tests, median RTT across schools is 14 ms and 3 (5.3%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 65.7% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 40% of the variance in school median RTT (log scale; 5 ISPs, 41 schools), leaving 60% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $-0.21$ | $0.126$ | 57 | no |
| AS path length vs median RTT | $+0.25$ | $0.061$ | 57 | no |
| Transit countries vs median RTT | $+0.35$ | $0.007$ | 57 | yes |
| Path churn vs median loss | $-0.06$ | $0.681$ | 57 | no |

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 3 distinct IXPs; 1,351 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 1,192 | 62.2% | 64 | Airtel Networks Kenya Limited ([AS36926](https://asrank.caida.org/asns/36926)), Wananchi Group (Kenya) Limited ([AS15399](https://asrank.caida.org/asns/15399)) |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 89 | 4.6% | 42 | Safaricom Limited ([AS33771](https://asrank.caida.org/asns/33771)), Airtel Networks Kenya Limited ([AS36926](https://asrank.caida.org/asns/36926)) |
| [KIXP-Mombasa](https://www.peeringdb.com/search?q=KIXP-Mombasa) | 73 | 3.8% | 2 | Safaricom Limited ([AS329660](https://asrank.caida.org/asns/329660)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `7bfd2dd0` | Airtel Networks Kenya Limited ([AS36926](https://asrank.caida.org/asns/36926)) | Mombasa-Coast-KE | 5 | 306 | 0.2 | 0.025 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `d2e27c88` | Safaricom Limited ([AS329373](https://asrank.caida.org/asns/329373)) | Nairobi-Nairobi-KE | 15 | 170 | 10.7 | 0.003 | 7% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 |  |
| `1e78788d` | Safaricom Limited ([AS329373](https://asrank.caida.org/asns/329373)) | Nairobi-Nairobi-KE | 23 | 169 | 12.5 | 0.245 | 13% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 | yes |
| `80ce08f1` | Airtel Networks Kenya Limited ([AS36926](https://asrank.caida.org/asns/36926)) | Eldoret-Rift Valley-KE | 7 | 97 | 0.6 | 0.041 | 100% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `2688fba7` | Safaricom Limited ([AS33771](https://asrank.caida.org/asns/33771)) | Nairobi-Nairobi-KE | 8 | 88 | 42.8 | 0.001 | 50% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `8159d8d0` | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) | Nairobi-Nairobi-KE | 11 | 71 | 129.8 | 0.019 | 91% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 4 |  |
| `473eaebd` | Safaricom Limited ([AS33771](https://asrank.caida.org/asns/33771)) | Nairobi-Nairobi-KE | 7 | 36 | 13.3 | 0.146 | 0% | — | 2 | yes |
| `e382aea7` | Mawingu Networks Ltd ([AS327972](https://asrank.caida.org/asns/327972)) | Meru-Eastern-KE | 25 | 34 | 3.7 | 0.098 | 84% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |
| `3993dd1b` | Safaricom Limited ([AS33771](https://asrank.caida.org/asns/33771)) | Nairobi-Nairobi-KE | 6 | 33 | 14.4 | 0.148 | 0% | — | 2 | yes |
| `474760d9` | Safaricom Limited ([AS33771](https://asrank.caida.org/asns/33771)) | Nairobi-Nairobi-KE | 54 | 32 | 6.4 | 0.091 | 31% | [KIXP - Nairobi](https://www.peeringdb.com/search?q=KIXP%20-%20Nairobi) | 2 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Safaricom Limited | [AS33771](https://asrank.caida.org/asns/33771) | 19 | 18 | 20 | 37% ± 30% | 2 |
| Airtel Networks Kenya Limited | [AS36926](https://asrank.caida.org/asns/36926) | 11 | 26 | 16 | 91% ± 12% | 0 |
| Wananchi Group (Kenya) Limited | [AS15399](https://asrank.caida.org/asns/15399) | 5 | 5 | 2 | 96% ± 6% | 0 |
| Mawingu Networks Ltd | [AS327972](https://asrank.caida.org/asns/327972) | 3 | 23 | 6 | 90% ± 7% | 0 |
| Tego Networks LTD | [AS329630](https://asrank.caida.org/asns/329630) | 3 | 7 | 1 | 97% ± 4% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,491 of 1,915 attributed tests (77.9%) reported a Wi-Fi link, across 66 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **9% of Wi-Fi tests (134, across 20 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 1.47 km from the school GIGA has registered, but 258 km at the 90th percentile and 721 km at worst, with 249 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 47 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 33 | 70% |
| Generation | 802.11ac | 12 | 26% |
| Generation | 802.11ax | 2 | 4% |
| Band | 2.4 GHz | 35 | 74% |
| Band | 5 GHz | 12 | 26% |
| Security | WPA2 | 43 | 91% |
| Security | Open | 3 | 6% |
| Security | WPA3 | 1 | 2% |

3 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 8.6 Mb/s — a ratio of 0.05. Only 4.5% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

8 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $+0.26$ | $0.079$ | 47 | no |
| Signal strength vs RTT | $-0.07$ | $0.646$ | 47 | no |
| Signal strength vs loss | $-0.08$ | $0.601$ | 47 | no |
| Radio rate vs throughput | $-0.15$ | $0.299$ | 47 | no |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 1% (2 groups, 47 schools); Wi-Fi generation explains 0% (2 groups, 45 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 35 | 9.4 | 135 | -54 | 12 |
| 5 GHz | 12 | 12.8 | 676 | -54 | 25 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 33 | 9.3 | 120 | 12 |
| 802.11ac | 12 | 12.8 | 676 | 23 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

There is a pronounced diurnal RTT swing of **177.4 ms** between the best hour (03:00, 16.6 ms) and the worst (06:00, 194.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (372 tests); quietest: 04:00 (10)
- Median RTT: best at 03:00 (16.6 ms), worst at 06:00 (194.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 606 | 151.6 | 6.8 | 0.0492 |
| Tuesday | 834 | 33.5 | 6.0 | 0.0261 |
| Wednesday | 622 | 21.9 | 7.7 | 0.0643 |
| Thursday | 782 | 20.3 | 9.5 | 0.0471 |
| Friday | 710 | 21.9 | 8.6 | 0.0357 |
| Saturday | 699 | 36.6 | 8.2 | 0.0634 |
| Sunday | 616 | 29.8 | 8.0 | 0.0671 |

- Tests/day: mean=325, min=6, max=618
- IPs/day: mean=45

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (8.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (1,282 tests); quietest: 04:00 (78)
- Median RTT: best at 05:00 (18.0 ms), worst at 20:00 (26.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,669 | 25.1 | 6.1 | 0.0621 |
| Tuesday | 2,461 | 23.7 | 7.5 | 0.0658 |
| Wednesday | 2,726 | 23.9 | 7.0 | 0.0578 |
| Thursday | 2,461 | 23.6 | 7.1 | 0.0565 |
| Friday | 1,885 | 23.0 | 7.3 | 0.0499 |
| Saturday | 2,272 | 23.6 | 7.3 | 0.0538 |
| Sunday | 2,209 | 24.9 | 5.7 | 0.0441 |

- Tests/day: mean=463, min=4, max=860
- IPs/day: mean=39

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (12.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (1,965 tests); quietest: 05:00 (157)
- Median RTT: best at 04:00 (12.1 ms), worst at 19:00 (24.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,512 | 21.4 | 7.2 | 0.0440 |
| Tuesday | 3,743 | 22.4 | 7.6 | 0.0414 |
| Wednesday | 3,435 | 22.5 | 7.2 | 0.0621 |
| Thursday | 3,044 | 20.7 | 8.7 | 0.0576 |
| Friday | 3,949 | 20.8 | 8.4 | 0.0340 |
| Saturday | 3,754 | 22.8 | 7.3 | 0.0406 |
| Sunday | 3,690 | 22.6 | 6.6 | 0.0598 |

- Tests/day: mean=644, min=4, max=1,273
- IPs/day: mean=38

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (7.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **22:00** (1,053 tests); quietest: 04:00 (36)
- Median RTT: best at 05:00 (15.3 ms), worst at 22:00 (23.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,938 | 19.6 | 7.6 | 0.0430 |
| Tuesday | 1,901 | 19.2 | 7.3 | 0.0562 |
| Wednesday | 2,654 | 21.5 | 7.5 | 0.0561 |
| Thursday | 1,674 | 19.7 | 9.6 | 0.0447 |
| Friday | 1,547 | 20.3 | 8.4 | 0.0563 |
| Saturday | 1,671 | 21.8 | 7.5 | 0.0564 |
| Sunday | 1,715 | 21.2 | 8.3 | 0.0709 |

- Tests/day: mean=345, min=1, max=772
- IPs/day: mean=31

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (7.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (1,721 tests); quietest: 03:00 (89)
- Median RTT: best at 04:00 (15.1 ms), worst at 19:00 (22.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,525 | 20.5 | 7.8 | 0.0689 |
| Tuesday | 4,090 | 20.8 | 7.9 | 0.0784 |
| Wednesday | 3,935 | 20.0 | 8.7 | 0.0697 |
| Thursday | 3,828 | 20.6 | 7.8 | 0.0815 |
| Friday | 3,257 | 20.6 | 8.7 | 0.0629 |
| Saturday | 3,471 | 20.0 | 7.9 | 0.0732 |
| Sunday | 2,963 | 21.4 | 7.4 | 0.0724 |

- Tests/day: mean=643, min=5, max=1,157
- IPs/day: mean=50

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (10.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **18:00** (1,631 tests); quietest: 04:00 (69)
- Median RTT: best at 03:00 (18.0 ms), worst at 20:00 (28.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,113 | 23.1 | 6.3 | 0.0828 |
| Tuesday | 3,329 | 22.7 | 7.9 | 0.0802 |
| Wednesday | 3,526 | 23.2 | 5.2 | 0.0795 |
| Thursday | 3,036 | 22.8 | 7.2 | 0.0713 |
| Friday | 2,990 | 22.2 | 7.1 | 0.0962 |
| Saturday | 3,142 | 22.7 | 6.3 | 0.0930 |
| Sunday | 2,956 | 22.6 | 6.5 | 0.1010 |

- Tests/day: mean=608, min=10, max=1,510
- IPs/day: mean=47

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (19.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **12:00** (2,176 tests); quietest: 03:00 (182)
- Median RTT: best at 04:00 (3.9 ms), worst at 22:00 (23.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,362 | 20.1 | 8.0 | 0.0702 |
| Tuesday | 4,845 | 20.0 | 7.9 | 0.0656 |
| Wednesday | 4,184 | 20.3 | 7.8 | 0.0668 |
| Thursday | 4,356 | 20.2 | 7.7 | 0.0671 |
| Friday | 3,482 | 20.7 | 6.7 | 0.0756 |
| Saturday | 4,069 | 21.0 | 7.1 | 0.0737 |
| Sunday | 3,378 | 20.9 | 7.5 | 0.0758 |

- Tests/day: mean=761, min=8, max=1,494
- IPs/day: mean=81

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

There is a pronounced diurnal RTT swing of **21.5 ms** between the best hour (02:00, 1.0 ms) and the worst (21:00, 22.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **16:00** (277 tests); quietest: 04:00 (39)
- Median RTT: best at 02:00 (1.0 ms), worst at 21:00 (22.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 537 | 20.0 | 9.3 | 0.0536 |
| Tuesday | 441 | 18.7 | 10.9 | 0.0431 |
| Wednesday | 490 | 17.6 | 9.7 | 0.0703 |
| Thursday | 552 | 19.3 | 9.6 | 0.0433 |
| Friday | 591 | 19.5 | 8.7 | 0.0446 |
| Saturday | 551 | 20.4 | 9.3 | 0.0698 |
| Sunday | 515 | 14.9 | 16.5 | 0.0508 |

- Tests/day: mean=94, min=1, max=239
- IPs/day: mean=24

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

There is a pronounced diurnal RTT swing of **20.2 ms** between the best hour (04:00, 0.8 ms) and the worst (20:00, 21.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **15:00** (248 tests); quietest: 04:00 (23)
- Median RTT: best at 04:00 (0.8 ms), worst at 20:00 (21.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 507 | 4.3 | 11.9 | 0.0287 |
| Tuesday | 624 | 9.6 | 9.6 | 0.0222 |
| Wednesday | 415 | 3.7 | 11.2 | 0.0400 |
| Thursday | 367 | 9.6 | 13.5 | 0.0418 |
| Friday | 407 | 7.7 | 8.9 | 0.0251 |
| Saturday | 407 | 16.5 | 12.5 | 0.0358 |
| Sunday | 527 | 16.0 | 12.2 | 0.0265 |

- Tests/day: mean=105, min=2, max=241
- IPs/day: mean=31

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

There is a pronounced diurnal RTT swing of **23.0 ms** between the best hour (03:00, 1.1 ms) and the worst (21:00, 24.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (428 tests); quietest: 04:00 (34)
- Median RTT: best at 03:00 (1.1 ms), worst at 21:00 (24.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 649 | 21.1 | 6.7 | 0.0371 |
| Tuesday | 831 | 21.9 | 6.6 | 0.0262 |
| Wednesday | 1,087 | 21.4 | 6.1 | 0.0269 |
| Thursday | 920 | 20.5 | 7.2 | 0.0330 |
| Friday | 860 | 21.0 | 6.8 | 0.0349 |
| Saturday | 741 | 22.3 | 5.1 | 0.0432 |
| Sunday | 746 | 22.8 | 4.5 | 0.0445 |

- Tests/day: mean=182, min=9, max=323
- IPs/day: mean=51

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (6.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **18:00** (296 tests); quietest: 05:00 (25)
- Median RTT: best at 04:00 (17.5 ms), worst at 11:00 (24.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 602 | 23.9 | 6.1 | 0.0190 |
| Tuesday | 597 | 21.0 | 7.1 | 0.0253 |
| Wednesday | 569 | 22.9 | 9.3 | 0.0226 |
| Thursday | 494 | 23.5 | 6.0 | 0.0301 |
| Friday | 446 | 22.5 | 9.6 | 0.0194 |
| Saturday | 741 | 23.3 | 8.3 | 0.0235 |
| Sunday | 580 | 23.3 | 7.9 | 0.0194 |

- Tests/day: mean=130, min=8, max=220
- IPs/day: mean=29

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (10.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (222 tests); quietest: 02:00 (18)
- Median RTT: best at 03:00 (15.0 ms), worst at 20:00 (25.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 440 | 22.7 | 7.6 | 0.0185 |
| Tuesday | 476 | 22.6 | 8.2 | 0.0209 |
| Wednesday | 514 | 22.8 | 6.5 | 0.0151 |
| Thursday | 400 | 23.1 | 7.9 | 0.0156 |
| Friday | 362 | 22.4 | 8.8 | 0.0238 |
| Saturday | 375 | 23.2 | 7.5 | 0.0062 |
| Sunday | 381 | 22.9 | 8.3 | 0.0182 |

- Tests/day: mean=76, min=3, max=109
- IPs/day: mean=25

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (17.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (339 tests); quietest: 06:00 (29)
- Median RTT: best at 05:00 (5.0 ms), worst at 21:00 (22.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 567 | 19.6 | 10.4 | 0.0640 |
| Tuesday | 669 | 20.8 | 9.4 | 0.0522 |
| Wednesday | 643 | 20.8 | 9.1 | 0.0527 |
| Thursday | 700 | 20.0 | 8.6 | 0.0505 |
| Friday | 807 | 20.7 | 10.3 | 0.0497 |
| Saturday | 740 | 20.2 | 10.6 | 0.0573 |
| Sunday | 540 | 20.5 | 8.9 | 0.0644 |

- Tests/day: mean=120, min=9, max=161
- IPs/day: mean=42

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (8.1 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **12:00** (241 tests); quietest: 03:00 (9)
- Median RTT: best at 05:00 (16.7 ms), worst at 21:00 (24.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 544 | 21.2 | 9.1 | 0.0319 |
| Tuesday | 513 | 21.2 | 9.0 | 0.0549 |
| Wednesday | 524 | 21.2 | 9.7 | 0.0683 |
| Thursday | 521 | 20.5 | 9.1 | 0.0407 |
| Friday | 493 | 22.2 | 9.4 | 0.0365 |
| Saturday | 419 | 21.9 | 7.9 | 0.0701 |
| Sunday | 355 | 23.0 | 7.7 | 0.0479 |

- Tests/day: mean=94, min=2, max=141
- IPs/day: mean=34

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (12.7 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (381 tests); quietest: 03:00 (18)
- Median RTT: best at 03:00 (14.5 ms), worst at 21:00 (27.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 779 | 22.8 | 7.2 | 0.0517 |
| Tuesday | 811 | 20.8 | 7.8 | 0.0475 |
| Wednesday | 555 | 21.5 | 8.8 | 0.0320 |
| Thursday | 595 | 22.0 | 7.6 | 0.0577 |
| Friday | 508 | 23.0 | 8.2 | 0.0624 |
| Saturday | 532 | 22.7 | 7.1 | 0.0458 |
| Sunday | 687 | 22.8 | 5.5 | 0.0615 |

- Tests/day: mean=115, min=1, max=206
- IPs/day: mean=41

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (9.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **11:00** (139 tests); quietest: 01:00 (3)
- Median RTT: best at 05:00 (15.8 ms), worst at 20:00 (24.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 251 | 23.5 | 4.9 | 0.0475 |
| Tuesday | 250 | 22.1 | 6.7 | 0.0515 |
| Wednesday | 332 | 21.3 | 7.6 | 0.0419 |
| Thursday | 309 | 21.4 | 7.6 | 0.0630 |
| Friday | 239 | 22.5 | 6.8 | 0.0680 |
| Saturday | 182 | 23.0 | 4.6 | 0.0876 |
| Sunday | 218 | 23.0 | 4.8 | 0.0728 |

- Tests/day: mean=59, min=35, max=88
- IPs/day: mean=22

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (5.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (869 tests); quietest: 03:00 (34)
- Median RTT: best at 04:00 (19.5 ms), worst at 20:00 (24.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,427 | 23.0 | 7.2 | 0.0521 |
| Tuesday | 1,701 | 22.4 | 6.6 | 0.0604 |
| Wednesday | 1,747 | 22.5 | 7.3 | 0.0535 |
| Thursday | 1,586 | 22.7 | 7.2 | 0.0652 |
| Friday | 1,731 | 22.6 | 7.4 | 0.0472 |
| Saturday | 1,718 | 22.9 | 5.3 | 0.0696 |
| Sunday | 1,492 | 22.8 | 6.7 | 0.0640 |

- Tests/day: mean=292, min=9, max=481
- IPs/day: mean=66

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

There is a pronounced diurnal RTT swing of **383.7 ms** between the best hour (23:00, 4.8 ms) and the worst (11:00, 388.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (18 tests); quietest: 01:00 (1)
- Median RTT: best at 23:00 (4.8 ms), worst at 11:00 (388.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 30 | 9.0 | 1.4 | 0.0217 |
| Tuesday | 9 | 11.6 | 7.8 | 0.0163 |
| Wednesday | 7 | 8.2 | 9.2 | 0.0042 |
| Thursday | 12 | 10.1 | 13.0 | 0.0012 |
| Friday | 9 | 388.4 | 2.5 | 0.0216 |
| Saturday | 13 | 11.3 | 4.8 | 0.0282 |
| Sunday | 11 | 58.1 | 5.3 | 0.0136 |

- Tests/day: mean=5, min=1, max=16
- IPs/day: mean=2

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (7.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (3,151 tests); quietest: 04:00 (174)
- Median RTT: best at 03:00 (18.3 ms), worst at 21:00 (25.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,474 | 21.3 | 8.0 | 0.0448 |
| Tuesday | 6,080 | 21.9 | 6.8 | 0.0346 |
| Wednesday | 6,555 | 21.1 | 7.8 | 0.0448 |
| Thursday | 7,231 | 21.5 | 7.4 | 0.0373 |
| Friday | 6,454 | 21.4 | 7.1 | 0.0406 |
| Saturday | 5,141 | 22.1 | 7.0 | 0.0506 |
| Sunday | 5,098 | 22.8 | 6.5 | 0.0470 |

- Tests/day: mean=1,078, min=52, max=1,419
- IPs/day: mean=246

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (6.6 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **21:00** (2,686 tests); quietest: 03:00 (165)
- Median RTT: best at 02:00 (16.9 ms), worst at 21:00 (23.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 5,603 | 20.2 | 7.2 | 0.0510 |
| Tuesday | 4,654 | 20.1 | 7.6 | 0.0481 |
| Wednesday | 4,752 | 21.0 | 6.7 | 0.0509 |
| Thursday | 4,789 | 21.1 | 6.5 | 0.0435 |
| Friday | 4,702 | 21.0 | 7.3 | 0.0565 |
| Saturday | 6,190 | 21.6 | 6.7 | 0.0516 |
| Sunday | 4,865 | 21.7 | 6.5 | 0.0513 |

- Tests/day: mean=912, min=31, max=1,865
- IPs/day: mean=200

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (5.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (3,975 tests); quietest: 04:00 (255)
- Median RTT: best at 04:00 (17.7 ms), worst at 21:00 (22.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 7,249 | 19.9 | 7.6 | 0.0699 |
| Tuesday | 9,317 | 20.0 | 7.3 | 0.0674 |
| Wednesday | 8,580 | 20.2 | 7.2 | 0.0651 |
| Thursday | 7,092 | 20.3 | 7.3 | 0.0634 |
| Friday | 7,405 | 20.6 | 6.3 | 0.0713 |
| Saturday | 7,026 | 21.0 | 6.1 | 0.0690 |
| Sunday | 7,290 | 21.3 | 5.8 | 0.0771 |

- Tests/day: mean=1,420, min=21, max=2,482
- IPs/day: mean=298

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (6.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **20:00** (5,115 tests); quietest: 04:00 (267)
- Median RTT: best at 02:00 (18.7 ms), worst at 20:00 (25.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 8,646 | 23.2 | 6.5 | 0.0563 |
| Tuesday | 9,151 | 22.9 | 6.4 | 0.0624 |
| Wednesday | 9,373 | 22.8 | 6.6 | 0.0613 |
| Thursday | 11,209 | 22.6 | 6.8 | 0.0577 |
| Friday | 10,332 | 22.9 | 7.3 | 0.0526 |
| Saturday | 10,400 | 23.6 | 6.1 | 0.0593 |
| Sunday | 7,860 | 23.3 | 6.0 | 0.0590 |

- Tests/day: mean=1,717, min=61, max=3,138
- IPs/day: mean=358

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Nairobi)._

RTT variation across the day is modest (9.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **19:00** (2,475 tests); quietest: 03:00 (122)
- Median RTT: best at 03:00 (18.3 ms), worst at 20:00 (28.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,645 | 22.6 | 6.8 | 0.0643 |
| Tuesday | 4,406 | 23.6 | 6.5 | 0.0608 |
| Wednesday | 4,453 | 23.3 | 6.3 | 0.0606 |
| Thursday | 3,932 | 22.8 | 6.0 | 0.0606 |
| Friday | 3,904 | 23.0 | 5.7 | 0.0478 |
| Saturday | 4,023 | 23.9 | 5.5 | 0.0597 |
| Sunday | 6,213 | 24.3 | 5.5 | 0.0540 |

- Tests/day: mean=831, min=20, max=2,332
- IPs/day: mean=172

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 74.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 74.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| arn03 | 100.0% | 9 |
| arn04 | 100.0% | 5 |
| hel02 | 100.0% | 160 |
| mpm02 | 70.8% | 695 |
| nbo01 | 73.6% | 4,000 |

The median detour ratio $\rho = 1.40$ indicates moderate routing inefficiency. Typical paths are about 40\% longer than the geographic optimum.

The mean is $\rho = 85.72$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=85.72, median=1.40
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| arn03 | 1.05 | 1.05 | 9 |
| arn04 | 1.05 | 1.05 | 5 |
| hel02 | 1.00 | 1.00 | 160 |
| mpm02 | 2.18 | 2.07 | 695 |
| nbo01 | 103.93 | 1.27 | 4,000 |

Path stability is moderate: 72.9% of flows use a single AS path, with an average of 1.30 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 166
- Mean distinct AS paths per flow: 1.30
- Flows with a single stable path: 72.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 6 / 4,869 measurements have a reverse traceroute (0.1%)

### February 2025

Reachability is low at 67.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 67.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mpm02 | 70.5% | 814 |
| nbo01 | 67.6% | 15,869 |

The median detour ratio $\rho = 1.07$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 58.98$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=58.98, median=1.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mpm02 | 1.59 | 1.40 | 814 |
| nbo01 | 61.93 | 1.07 | 15,869 |

Path stability is high: 83.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 179
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 83.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 16,683 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability stands at 80.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 80.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 78.6% | 14 |
| mpm02 | 77.5% | 1,017 |
| nbo01 | 82.8% | 22,522 |
| nbo328977 | 40.7% | 1,574 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 6.85$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.85, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.24 | 1.11 | 14 |
| mpm02 | 1.63 | 1.40 | 1,017 |
| nbo01 | 7.31 | 1.00 | 22,522 |
| nbo328977 | 3.74 | 1.00 | 1,574 |

Path stability is high: 90.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 252
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 25,127 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability is low at 64.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mpm02 | 50.0% | 4 |
| nbo01 | 78.7% | 7,286 |
| nbo328977 | 46.8% | 5,810 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 12.65$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=12.65, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mpm02 | 1.64 | 1.64 | 4 |
| nbo01 | 10.69 | 1.07 | 7,286 |
| nbo328977 | 15.11 | 1.00 | 5,810 |

Path stability is moderate: 71.5% of flows use a single AS path, with an average of 1.32 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 130
- Mean distinct AS paths per flow: 1.32
- Flows with a single stable path: 71.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 13,100 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability is low at 61.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 61.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| mpm02 | 69.2% | 26 |
| nbo01 | 72.9% | 14,647 |
| nbo328977 | 44.2% | 10,396 |

The median detour ratio $\rho = 1.07$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 11.92$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=11.92, median=1.07
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| mpm02 | 3.99 | 2.15 | 26 |
| nbo01 | 12.61 | 1.08 | 14,647 |
| nbo328977 | 10.96 | 1.00 | 10,396 |

Path stability is high: 84.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 269
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 84.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 25,069 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability is low at 57.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 57.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 72.0% | 11,713 |
| nbo328977 | 42.6% | 11,376 |
| nuq03 | 100.0% | 3 |

The median detour ratio $\rho = 1.09$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 14.02$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.02, median=1.09
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 9.29 | 2.81 | 11,713 |
| nbo328977 | 18.58 | 1.01 | 11,376 |
| nuq03 | 1170.50 | 1170.50 | 3 |

Path stability is moderate: 71.1% of flows use a single AS path, with an average of 1.32 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 291
- Mean distinct AS paths per flow: 1.32
- Flows with a single stable path: 71.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 23,092 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability is low at 51.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 51.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 1,415 |
| ams11 | 100.0% | 311 |
| ams54825 | 36.5% | 2,148 |
| bog02 | 100.0% | 1 |
| dub01 | 100.0% | 35 |
| lax04 | 100.0% | 148 |
| lax06 | 100.0% | 181 |
| lax10 | 100.0% | 11 |
| mpm02 | 0.0% | 1 |
| nbo01 | 48.3% | 14,560 |
| nbo328977 | 46.1% | 10,457 |
| sof01 | 98.6% | 220 |
| sof02 | 100.0% | 188 |

The median detour ratio $\rho = 2.81$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 190.18$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=190.18, median=2.81
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 4.35 | 3.00 | 1,415 |
| ams11 | 2.51 | 3.00 | 311 |
| ams54825 | 923.55 | 333.30 | 2,148 |
| bog02 | 2.56 | 2.56 | 1 |
| dub01 | 2.06 | 2.05 | 35 |
| lax04 | 1.19 | 1.26 | 148 |
| lax06 | 8.42 | 3.00 | 181 |
| lax10 | 3.00 | 3.00 | 11 |
| mpm02 | 1.39 | 1.39 | 1 |
| nbo01 | 40.75 | 2.81 | 14,560 |
| nbo328977 | 292.33 | 1.07 | 10,457 |
| sof01 | 1.03 | 1.04 | 220 |
| sof02 | 4.08 | 5.76 | 188 |

Path stability is moderate: 69.9% of flows use a single AS path, with an average of 1.43 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 425
- Mean distinct AS paths per flow: 1.43
- Flows with a single stable path: 69.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 356 / 29,676 measurements have a reverse traceroute (1.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.5, reverse: 3.0

### August 2025

Reachability stands at 83.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 83.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 186 |
| ams11 | 100.0% | 85 |
| ams54825 | 45.3% | 543 |
| dub01 | 100.0% | 15 |
| hnd02 | 100.0% | 306 |
| hnd07 | 100.0% | 55 |
| icn02 | 100.0% | 15 |
| kix02 | 100.0% | 7 |
| lhr07 | 100.0% | 1 |
| nbo01 | 91.8% | 2,106 |
| nbo328977 | 59.6% | 356 |
| tnr01 | 100.0% | 2 |

The median detour ratio $\rho = 2.81$ is substantially above 1.0, indicating that typical school traffic travels roughly 2.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 197.23$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=197.23, median=2.81
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 4.37 | 2.91 | 186 |
| ams11 | 2.40 | 2.91 | 85 |
| ams54825 | 787.08 | 305.11 | 543 |
| dub01 | 1.21 | 1.21 | 15 |
| hnd02 | 8.35 | 8.35 | 306 |
| hnd07 | 8.36 | 8.35 | 55 |
| icn02 | 2.11 | 1.11 | 15 |
| kix02 | 1.30 | 1.30 | 7 |
| lhr07 | 1.63 | 1.63 | 1 |
| nbo01 | 13.06 | 2.80 | 2,106 |
| nbo328977 | 747.85 | 2.99 | 356 |
| tnr01 | 2.31 | 2.31 | 2 |

Path stability is high: 87.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.25. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 101
- Mean distinct AS paths per flow: 1.25
- Flows with a single stable path: 87.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 105 / 3,677 measurements have a reverse traceroute (2.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 2.9

### September 2025

Reachability stands at 76.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 76.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 90 |
| ams11 | 100.0% | 48 |
| ams54825 | 39.5% | 382 |
| dub01 | 100.0% | 7 |
| hnd02 | 100.0% | 535 |
| hnd07 | 100.0% | 78 |
| icn02 | 100.0% | 12 |
| kix02 | 100.0% | 4 |
| mia02 | 100.0% | 6 |
| mia04 | 100.0% | 5 |
| mia05 | 100.0% | 13 |
| nbo01 | 73.9% | 1,602 |
| nbo328977 | 66.6% | 362 |
| sea03 | 100.0% | 42 |
| sea04 | 100.0% | 35 |
| sea08 | 100.0% | 32 |
| tnr01 | 0.0% | 1 |

The median detour ratio $\rho = 1.54$ indicates moderate routing inefficiency. Typical paths are about 54\% longer than the geographic optimum.

The mean is $\rho = 114.75$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=114.75, median=1.54
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 4.25 | 2.91 | 90 |
| ams11 | 2.67 | 2.91 | 48 |
| ams54825 | 821.86 | 373.91 | 382 |
| dub01 | 1.31 | 1.21 | 7 |
| hnd02 | 8.36 | 8.36 | 535 |
| hnd07 | 8.35 | 8.35 | 78 |
| icn02 | 1.11 | 1.11 | 12 |
| kix02 | 1.30 | 1.30 | 4 |
| mia02 | 1.06 | 1.06 | 6 |
| mia04 | 1.01 | 1.01 | 5 |
| mia05 | 1.13 | 1.08 | 13 |
| nbo01 | 2.41 | 1.54 | 1,602 |
| nbo328977 | 137.29 | 1.00 | 362 |
| sea03 | 2.95 | 2.95 | 42 |
| sea04 | 1.00 | 1.00 | 35 |
| sea08 | 1.00 | 1.00 | 32 |
| tnr01 | 7.07 | 7.07 | 1 |

Path stability is high: 88.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.16. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 144
- Mean distinct AS paths per flow: 1.16
- Flows with a single stable path: 88.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 48 / 3,254 measurements have a reverse traceroute (1.5%)

### October 2025

Reachability is low at 71.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 71.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 251 |
| ams11 | 100.0% | 90 |
| ams15830 | 52.9% | 138 |
| ams54825 | 51.4% | 35 |
| dfw02 | 100.0% | 26 |
| dfw03 | 100.0% | 30 |
| dfw08 | 100.0% | 30 |
| dfw12 | 100.0% | 4 |
| dfw15830 | 0.0% | 34 |
| dub01 | 100.0% | 10 |
| nbo01 | 65.6% | 2,669 |
| nbo328977 | 73.1% | 2,363 |
| nuq03 | 100.0% | 36 |
| nuq04 | 100.0% | 37 |
| nuq06 | 100.0% | 42 |
| nuq08 | 100.0% | 38 |
| tnr01 | 0.0% | 1 |

The median detour ratio $\rho = 1.54$ indicates moderate routing inefficiency. Typical paths are about 54\% longer than the geographic optimum.

The mean is $\rho = 203.03$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=203.03, median=1.54
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 11.02 | 2.91 | 251 |
| ams11 | 14.01 | 2.91 | 90 |
| ams15830 | 756.18 | 309.62 | 138 |
| ams54825 | 767.52 | 309.62 | 35 |
| dfw02 | 1.65 | 1.65 | 26 |
| dfw03 | 1.00 | 1.00 | 30 |
| dfw08 | 1.65 | 1.65 | 30 |
| dfw12 | 1.65 | 1.65 | 4 |
| dfw15830 | 1005.59 | 729.14 | 34 |
| dub01 | 2.12 | 2.09 | 10 |
| nbo01 | 4.17 | 2.30 | 2,669 |
| nbo328977 | 370.22 | 1.00 | 2,363 |
| nuq03 | 1149.88 | 1149.99 | 36 |
| nuq04 | 1149.99 | 1149.99 | 37 |
| nuq06 | 28.36 | 1.00 | 42 |
| nuq08 | 1153.34 | 1153.34 | 38 |
| tnr01 | 2.25 | 2.25 | 1 |

Path stability is high: 90.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 281
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 110 / 5,834 measurements have a reverse traceroute (1.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.3, reverse: 2.8

### November 2025

Reachability is low at 70.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 70.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 106 |
| ams11 | 100.0% | 5 |
| ams15830 | 66.3% | 101 |
| ams396982 | 35.8% | 95 |
| arn396982 | 0.0% | 1 |
| ber02 | 100.0% | 1 |
| dfw02 | 100.0% | 1 |
| dfw03 | 100.0% | 3 |
| dfw08 | 100.0% | 3 |
| dfw15830 | 0.0% | 1 |
| dfw396982 | 100.0% | 4 |
| lhr04 | 100.0% | 1 |
| mil05 | 100.0% | 3 |
| mil06 | 66.7% | 3 |
| mil07 | 100.0% | 5 |
| nbo01 | 88.0% | 1,595 |
| nbo328977 | 45.2% | 1,627 |
| sof01 | 88.9% | 63 |
| sof02 | 94.7% | 57 |
| svg01 | 100.0% | 20 |
| tlv02 | 100.0% | 12 |
| waw02 | 100.0% | 30 |
| zrh02 | 100.0% | 292 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 296.67$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=296.67, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 28.87 | 2.58 | 106 |
| ams11 | 1.08 | 1.08 | 5 |
| ams15830 | 476.63 | 33.12 | 101 |
| ams396982 | 38.43 | 2.91 | 95 |
| arn396982 | 1.47 | 1.47 | 1 |
| ber02 | 11.52 | 11.52 | 1 |
| dfw02 | 1.08 | 1.08 | 1 |
| dfw03 | 1.11 | 1.11 | 3 |
| dfw08 | 1.25 | 1.08 | 3 |
| dfw15830 | 3.22 | 3.22 | 1 |
| dfw396982 | 1.17 | 1.04 | 4 |
| lhr04 | 4.73 | 4.73 | 1 |
| mil05 | 35.49 | 5.95 | 3 |
| mil06 | 1.01 | 1.02 | 3 |
| mil07 | 3.04 | 1.03 | 5 |
| nbo01 | 3.99 | 1.00 | 1,595 |
| nbo328977 | 610.20 | 1.00 | 1,627 |
| sof01 | 1.04 | 1.05 | 63 |
| sof02 | 5.75 | 5.75 | 57 |
| svg01 | 1.00 | 1.00 | 20 |
| tlv02 | 1.34 | 1.34 | 12 |
| waw02 | 2790.29 | 2578.63 | 30 |
| zrh02 | 195.06 | 100.65 | 292 |

Path stability is high: 86.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 106
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 86.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 38 / 4,029 measurements have a reverse traceroute (0.9%)

### December 2025

Reachability stands at 82.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 82.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 36 |
| ams11 | 100.0% | 1 |
| ams15830 | 100.0% | 31 |
| ams396982 | 100.0% | 44 |
| dub01 | 100.0% | 5 |
| hnd02 | 100.0% | 127 |
| hnd07 | 100.0% | 4 |
| hnd396982 | 0.0% | 105 |
| hnd63770 | 0.0% | 99 |
| nbo01 | 90.3% | 2,052 |
| nbo328977 | 73.6% | 444 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 29.50$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=29.50, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.83 | 1.44 | 36 |
| ams11 | 1.44 | 1.44 | 1 |
| ams15830 | 305.12 | 305.12 | 31 |
| ams396982 | 1.18 | 1.01 | 44 |
| dub01 | 1.80 | 1.79 | 5 |
| hnd02 | 8.37 | 8.37 | 127 |
| hnd07 | 8.35 | 8.35 | 4 |
| hnd396982 | 8.36 | 8.36 | 105 |
| hnd63770 | 1.01 | 1.01 | 99 |
| nbo01 | 1.77 | 1.00 | 2,052 |
| nbo328977 | 161.46 | 1.00 | 444 |

Path stability is high: 84.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 100
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 84.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 43 / 2,948 measurements have a reverse traceroute (1.5%)

### January 2026

Reachability stands at 89.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 163 |
| ams11 | 100.0% | 10 |
| ams15830 | 88.4% | 224 |
| ams396982 | 84.4% | 244 |
| dub01 | 100.0% | 20 |
| nbo01 | 88.7% | 3,596 |
| sof01 | 100.0% | 208 |
| sof02 | 100.0% | 200 |
| tnr01 | 100.0% | 1 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 23.05$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=23.05, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 2.13 | 1.44 | 163 |
| ams11 | 1.59 | 1.44 | 10 |
| ams15830 | 429.24 | 309.62 | 224 |
| ams396982 | 11.21 | 1.44 | 244 |
| dub01 | 1.13 | 1.09 | 20 |
| nbo01 | 1.92 | 1.00 | 3,596 |
| sof01 | 1.05 | 1.05 | 208 |
| sof02 | 5.75 | 5.75 | 200 |
| tnr01 | 2.37 | 2.37 | 1 |

Path stability is moderate: 63.3% of flows use a single AS path, with an average of 1.43 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 109
- Mean distinct AS paths per flow: 1.43
- Flows with a single stable path: 63.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 32 / 4,666 measurements have a reverse traceroute (0.7%)

### February 2026

Reachability stands at 90.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 90.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 90.8% | 3,367 |
| tnr01 | 100.0% | 2 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.88$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.88, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 2.88 | 1.00 | 3,367 |
| tnr01 | 3.06 | 3.06 | 2 |

Path stability is moderate: 68.3% of flows use a single AS path, with an average of 1.38 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 82
- Mean distinct AS paths per flow: 1.38
- Flows with a single stable path: 68.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3,369 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability stands at 90.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 90.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 90.8% | 4,467 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.90$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.90, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 2.90 | 1.00 | 4,467 |

Path stability is high: 90.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 121
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 90.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,467 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is high at 95.6%, meaning nearly all traceroutes successfully reach the destination AS. This indicates reliable forwarding across observed paths.

**Reachability:** 95.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dub01 | 100.0% | 8 |
| nbo01 | 95.6% | 1,773 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 20.43$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=20.43, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dub01 | 1.09 | 1.09 | 8 |
| nbo01 | 20.52 | 1.00 | 1,773 |

Path stability is high: 83.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 53
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 1,781 measurements have a reverse traceroute (0.2%)

### May 2026

Reachability stands at 89.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bog02 | 100.0% | 3 |
| bog05 | 100.0% | 4 |
| dub01 | 100.0% | 17 |
| nbo01 | 90.3% | 10,832 |
| tnr01 | 65.4% | 546 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 17.66$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=17.66, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bog02 | 6.10 | 6.10 | 3 |
| bog05 | 6.00 | 6.09 | 4 |
| dub01 | 1.09 | 1.09 | 17 |
| nbo01 | 18.20 | 1.00 | 10,832 |
| tnr01 | 7.44 | 3.71 | 546 |

Path stability is moderate: 56.8% of flows use a single AS path, with an average of 1.78 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 234
- Mean distinct AS paths per flow: 1.78
- Flows with a single stable path: 56.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 63 / 11,402 measurements have a reverse traceroute (0.6%)

### June 2026

Reachability stands at 78.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 78.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| nbo01 | 100.0% | 65 |
| tnr01 | 23.1% | 26 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.43$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.43, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| nbo01 | 1.00 | 1.00 | 65 |
| tnr01 | 9.48 | 7.99 | 26 |

Path stability is high: 83.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 6
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 83.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 91 measurements have a reverse traceroute (3.3%)

### July 2026

Reachability stands at 81.7%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 81.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 0.0% | 1 |
| ams15830 | 100.0% | 1 |
| ams396982 | 100.0% | 1 |
| mpm02 | 0.0% | 2 |
| nbo01 | 82.6% | 39,878 |
| tnr01 | 64.3% | 2,150 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 32.79$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=32.79, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.16 | 1.16 | 1 |
| ams15830 | 3.62 | 3.62 | 1 |
| ams396982 | 1.00 | 1.00 | 1 |
| mpm02 | 1.06 | 1.06 | 2 |
| nbo01 | 34.15 | 1.00 | 39,878 |
| tnr01 | 7.66 | 3.50 | 2,150 |

Path stability is moderate: 60.4% of flows use a single AS path, with an average of 1.52 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 864
- Mean distinct AS paths per flow: 1.52
- Flows with a single stable path: 60.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 567 / 42,033 measurements have a reverse traceroute (1.3%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.4

### August 2026

Reachability stands at 89.3%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 2 |
| ams15830 | 100.0% | 1 |
| ams396982 | 100.0% | 1 |
| mpm02 | 66.7% | 3 |
| nbo01 | 89.6% | 33,775 |
| tnr01 | 83.6% | 1,773 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 7.05$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.05, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.18 | 1.18 | 2 |
| ams15830 | 2.40 | 2.40 | 1 |
| ams396982 | 1.13 | 1.13 | 1 |
| mpm02 | 1.99 | 2.08 | 3 |
| nbo01 | 7.26 | 1.00 | 33,775 |
| tnr01 | 3.08 | 2.63 | 1,773 |

Path stability is high: 89.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 849
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 89.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 685 / 35,555 measurements have a reverse traceroute (1.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.2, reverse: 3.3

### September 2026

Reachability stands at 88.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 88.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 1 |
| ams15830 | 100.0% | 1 |
| ams396982 | 100.0% | 4 |
| mpm02 | 50.0% | 4 |
| nbo01 | 88.5% | 51,358 |
| tlv03 | 100.0% | 1 |
| tnr01 | 79.9% | 2,589 |
| waw03 | 100.0% | 1 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 43.04$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=43.04, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 2.03 | 2.03 | 1 |
| ams15830 | 338.72 | 338.72 | 1 |
| ams396982 | 1.13 | 1.13 | 4 |
| mpm02 | 1.76 | 1.82 | 4 |
| nbo01 | 44.92 | 1.00 | 51,358 |
| tlv03 | 1.28 | 1.28 | 1 |
| tnr01 | 4.83 | 2.64 | 2,589 |
| waw03 | 2420.92 | 2420.92 | 1 |

Path stability is moderate: 66.2% of flows use a single AS path, with an average of 1.41 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,131
- Mean distinct AS paths per flow: 1.41
- Flows with a single stable path: 66.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 835 / 53,959 measurements have a reverse traceroute (1.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.1, reverse: 3.1

### October 2026

Reachability stands at 89.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 89.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 1 |
| ams15830 | 100.0% | 1 |
| lhr04 | 0.0% | 1 |
| mpm02 | 100.0% | 8 |
| nbo01 | 89.5% | 63,520 |
| tnr01 | 84.1% | 3,440 |

The median detour ratio $\rho = 1.01$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 16.61$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.61, median=1.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.49 | 1.49 | 1 |
| ams15830 | 14.40 | 14.40 | 1 |
| lhr04 | 2.21 | 2.21 | 1 |
| mpm02 | 1.98 | 1.70 | 8 |
| nbo01 | 17.17 | 1.01 | 63,520 |
| tnr01 | 6.48 | 2.70 | 3,440 |

Path stability is moderate: 59.3% of flows use a single AS path, with an average of 1.51 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,400
- Mean distinct AS paths per flow: 1.51
- Flows with a single stable path: 59.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,392 / 66,971 measurements have a reverse traceroute (2.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.0

### November 2026

Reachability stands at 93.9%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 93.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 1 |
| ams15830 | 100.0% | 1 |
| ams396982 | 100.0% | 8 |
| doh03 | 70.6% | 17 |
| jnb01 | 74.6% | 71 |
| jnb03 | 83.3% | 12 |
| lga06 | 100.0% | 1 |
| mpm02 | 100.0% | 1 |
| nbo01 | 94.7% | 29,634 |
| svg01 | 0.0% | 1 |
| tnr01 | 82.5% | 1,829 |

The median detour ratio $\rho = 1.01$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 6.98$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.98, median=1.01
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.32 | 1.32 | 1 |
| ams15830 | 2.34 | 2.34 | 1 |
| ams396982 | 1.23 | 1.13 | 8 |
| doh03 | 2.02 | 1.23 | 17 |
| jnb01 | 1.55 | 1.32 | 71 |
| jnb03 | 1.13 | 1.05 | 12 |
| lga06 | 1.14 | 1.14 | 1 |
| mpm02 | 1.63 | 1.63 | 1 |
| nbo01 | 7.27 | 1.01 | 29,634 |
| svg01 | 1.19 | 1.19 | 1 |
| tnr01 | 2.55 | 2.26 | 1,829 |

Path stability is high: 83.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.19. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 972
- Mean distinct AS paths per flow: 1.19
- Flows with a single stable path: 83.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 783 / 31,576 measurements have a reverse traceroute (2.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 3.0, reverse: 3.1

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS36914**, adding a mean of **17.0 ms** per traceroute (23.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 17.0 | 1.1 | 23.9% | 4,000 |
| [AS36926](https://asrank.caida.org/asns/36926) | 46.8 | 2.4 | 62.1% | 1,838 |
| [AS14593](https://asrank.caida.org/asns/14593) | 70.3 | 0.3 | 36.8% | 1,007 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.3 | 2.3% | 695 |
| [AS36994](https://asrank.caida.org/asns/36994) | 33.5 | 24.2 | 23.5% | 695 |
| [AS37662](https://asrank.caida.org/asns/37662) | 50.4 | 47.2 | 50.8% | 509 |
| [AS30844](https://asrank.caida.org/asns/30844) | 116.4 | 121.5 | 90.1% | 399 |
| [AS174](https://asrank.caida.org/asns/174) | 171.9 | 37.0 | 54.3% | 397 |
| [AS36944](https://asrank.caida.org/asns/36944) | 12.1 | 0.5 | 3.5% | 307 |
| [AS15399](https://asrank.caida.org/asns/15399) | 2.4 | 2.6 | 30.8% | 196 |

By country, **KE** contributes the most to RTT with a mean of 10.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 10.3 | 0.4 | 17,234 |
| ZA | 18.7 | 2.5 | 2,060 |
| MZ | 17.9 | 4.4 | 1,390 |
| GB | 58.6 | 0.6 | 1,261 |
| PT | 14.6 | 0.0 | 846 |
| RU | 1.6 | 0.2 | 675 |
| DE | 142.9 | 0.0 | 536 |
| NL | 2.5 | 0.2 | 524 |

### February 2025

The single largest RTT contributor is **AS36914**, adding a mean of **9.5 ms** per traceroute (18.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 9.5 | 1.1 | 18.8% | 15,758 |
| [AS14593](https://asrank.caida.org/asns/14593) | 15.4 | 0.4 | 61.3% | 6,344 |
| [AS36926](https://asrank.caida.org/asns/36926) | 26.0 | 2.4 | 58.8% | 3,623 |
| [AS30844](https://asrank.caida.org/asns/30844) | 142.1 | 140.4 | 59.0% | 1,016 |
| [AS174](https://asrank.caida.org/asns/174) | 51.7 | 37.2 | 17.4% | 822 |
| [AS36994](https://asrank.caida.org/asns/36994) | 14.1 | 10.4 | 14.4% | 805 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 2.3% | 805 |
| [AS36944](https://asrank.caida.org/asns/36944) | 3.4 | 0.5 | 1.0% | 722 |
| [AS37662](https://asrank.caida.org/asns/37662) | 57.5 | 50.5 | 59.3% | 610 |
| [AS33771](https://asrank.caida.org/asns/33771) | 20.0 | 20.2 | 61.9% | 350 |

By country, **KE** contributes the most to RTT with a mean of 6.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 6.4 | 0.5 | 60,489 |
| GB | 27.6 | 0.5 | 4,046 |
| PT | 6.2 | 0.0 | 2,428 |
| ZA | 21.6 | 2.9 | 2,051 |
| MZ | 8.2 | 4.9 | 1,610 |
| ES | 12.3 | 12.9 | 868 |
| FR | 12.4 | 12.3 | 843 |
| NL | 26.9 | 0.8 | 5 |

### March 2025

The single largest RTT contributor is **AS36914**, adding a mean of **2.9 ms** per traceroute (36.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.9 | 1.2 | 36.5% | 22,185 |
| [AS14593](https://asrank.caida.org/asns/14593) | 19.3 | 0.4 | 81.6% | 8,709 |
| [AS36926](https://asrank.caida.org/asns/36926) | 11.7 | 0.5 | 38.2% | 7,554 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.4 | 0.3 | 3.9% | 1,574 |
| [AS30844](https://asrank.caida.org/asns/30844) | 39.5 | 14.8 | 211.6% | 1,465 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 2.4% | 1,007 |
| [AS36994](https://asrank.caida.org/asns/36994) | 14.6 | 10.4 | 15.0% | 1,007 |
| [AS37662](https://asrank.caida.org/asns/37662) | 91.2 | 50.6 | 96.1% | 848 |
| [AS36866](https://asrank.caida.org/asns/36866) | 3.1 | 2.8 | 15.5% | 753 |
| [AS328331](https://asrank.caida.org/asns/328331) | 0.2 | 0.1 | 0.9% | 576 |

By country, **KE** contributes the most to RTT with a mean of 4.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 4.6 | 0.4 | 90,042 |
| ZA | 21.1 | 4.0 | 2,440 |
| MZ | 8.4 | 6.5 | 2,014 |
| GB | 25.4 | 0.2 | 208 |
| PT | 14.6 | 4.5 | 111 |
| FR | 12.9 | 12.1 | 57 |
| ES | 12.8 | 12.9 | 37 |
| NL | 29.0 | 29.0 | 4 |

### April 2025

The single largest RTT contributor is **AS36914**, adding a mean of **2.0 ms** per traceroute (21.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.0 | 1.1 | 21.6% | 7,171 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.6 | 0.3 | 7.7% | 5,810 |
| [AS36926](https://asrank.caida.org/asns/36926) | 17.5 | 2.4 | 73.1% | 4,549 |
| [AS14593](https://asrank.caida.org/asns/14593) | 30.4 | 0.3 | 44.2% | 2,752 |
| [AS30844](https://asrank.caida.org/asns/30844) | 6.3 | 1.0 | 74.8% | 1,744 |
| [AS36866](https://asrank.caida.org/asns/36866) | 3.5 | 3.2 | 16.5% | 318 |
| [AS328331](https://asrank.caida.org/asns/328331) | 0.2 | 0.1 | 1.3% | 214 |
| [AS37219](https://asrank.caida.org/asns/37219) | 0.1 | 0.0 | 1.3% | 117 |
| [AS37100](https://asrank.caida.org/asns/37100) | 28.4 | 13.0 | 39.2% | 105 |
| [AS37061](https://asrank.caida.org/asns/37061) | 9.4 | 11.1 | 32.1% | 89 |

By country, **KE** contributes the most to RTT with a mean of 4.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 4.9 | 0.3 | 40,969 |
| ZA | 5.4 | 0.1 | 238 |
| MZ | 8.8 | 4.6 | 8 |
| PT | 14.3 | 14.3 | 6 |
| FR | 140.1 | 140.1 | 3 |

### May 2025

The single largest RTT contributor is **AS36914**, adding a mean of **2.3 ms** per traceroute (21.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.3 | 1.1 | 21.5% | 14,437 |
| [AS328977](https://asrank.caida.org/asns/328977) | 1.0 | 0.3 | 9.3% | 10,396 |
| [AS36926](https://asrank.caida.org/asns/36926) | 12.6 | 2.4 | 83.1% | 6,688 |
| [AS14593](https://asrank.caida.org/asns/14593) | 26.0 | 0.4 | 126.1% | 6,045 |
| [AS30844](https://asrank.caida.org/asns/30844) | 17.0 | 6.8 | 232.4% | 1,698 |
| [AS37061](https://asrank.caida.org/asns/37061) | 8.8 | 2.2 | 47.3% | 1,200 |
| [AS33771](https://asrank.caida.org/asns/33771) | 12.2 | 11.1 | 73.1% | 629 |
| [AS328331](https://asrank.caida.org/asns/328331) | 0.2 | 0.0 | 1.3% | 508 |
| [AS37100](https://asrank.caida.org/asns/37100) | 221.9 | 56.9 | 297.0% | 182 |
| [AS37662](https://asrank.caida.org/asns/37662) | 26.3 | 7.8 | 234.6% | 151 |

By country, **KE** contributes the most to RTT with a mean of 5.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 5.0 | 0.4 | 78,561 |
| ZA | 16.7 | 7.6 | 57 |
| MZ | 36.3 | 2.4 | 46 |
| DE | 15510.7 | 0.0 | 24 |
| PT | 38.8 | 14.2 | 12 |
| FR | 147.9 | 147.9 | 4 |

### June 2025

The single largest RTT contributor is **AS36914**, adding a mean of **2.7 ms** per traceroute (19.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.7 | 1.2 | 19.8% | 11,477 |
| [AS328977](https://asrank.caida.org/asns/328977) | 3.2 | 1.0 | 14.1% | 11,376 |
| [AS36926](https://asrank.caida.org/asns/36926) | 24.8 | 3.0 | 81.7% | 6,704 |
| [AS14593](https://asrank.caida.org/asns/14593) | 39.6 | 0.4 | 187.7% | 3,641 |
| [AS328490](https://asrank.caida.org/asns/328490) | 9.5 | 8.3 | 30.9% | 2,033 |
| [AS30844](https://asrank.caida.org/asns/30844) | 22.9 | 10.0 | 178.9% | 873 |
| [AS37061](https://asrank.caida.org/asns/37061) | 12.1 | 12.8 | 48.2% | 674 |
| [AS37100](https://asrank.caida.org/asns/37100) | 112.4 | 162.0 | 230.5% | 325 |
| [AS33771](https://asrank.caida.org/asns/33771) | 12.4 | 11.1 | 77.3% | 312 |
| [AS37662](https://asrank.caida.org/asns/37662) | 13.6 | 8.7 | 149.3% | 305 |

By country, **KE** contributes the most to RTT with a mean of 6.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 6.9 | 0.6 | 69,365 |
| PT | 17.0 | 11.5 | 207 |
| FR | 86.5 | 133.4 | 157 |
| NL | 16.9 | 1.0 | 113 |
| ZA | 4.7 | 0.6 | 109 |
| GB | 3.8 | 1.4 | 24 |
| AE | 0.0 | 0.0 | 21 |
| DJ | 85.0 | 85.0 | 12 |

### July 2025

The single largest RTT contributor is **AS36914**, adding a mean of **5.5 ms** per traceroute (23.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 5.5 | 1.1 | 23.8% | 14,379 |
| [AS328977](https://asrank.caida.org/asns/328977) | 2.0 | 0.3 | 9.6% | 10,457 |
| [AS36926](https://asrank.caida.org/asns/36926) | 5.6 | 2.5 | 8.4% | 5,487 |
| [AS14593](https://asrank.caida.org/asns/14593) | 17.4 | 0.4 | 78.0% | 3,929 |
| [AS37662](https://asrank.caida.org/asns/37662) | 9.1 | 6.3 | 24.1% | 2,792 |
| [AS37100](https://asrank.caida.org/asns/37100) | 152.9 | 164.1 | 122.4% | 2,756 |
| [AS1299](https://asrank.caida.org/asns/1299) | 192.5 | 0.1 | 596.9% | 1,704 |
| [AS37061](https://asrank.caida.org/asns/37061) | 7.4 | 2.1 | 39.7% | 1,464 |
| [AS212238](https://asrank.caida.org/asns/212238) | 0.0 | 0.0 | 0.0% | 1,310 |
| [AS1273](https://asrank.caida.org/asns/1273) | 4.1 | 0.2 | 148.0% | 1,204 |

By country, **KE** contributes the most to RTT with a mean of 8.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 8.6 | 0.5 | 79,962 |
| NL | 4.0 | 0.0 | 11,567 |
| US | 1.6 | 0.4 | 3,383 |
| PT | 16.8 | 11.3 | 2,267 |
| FR | 79.4 | 138.7 | 1,855 |
| RO | 403.1 | 0.0 | 1,704 |
| GB | 58.2 | 0.3 | 1,542 |
| ZA | 4.9 | 1.0 | 1,311 |

### August 2025

The single largest RTT contributor is **AS36914**, adding a mean of **4.3 ms** per traceroute (31.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 4.3 | 1.3 | 31.1% | 2,102 |
| [AS14593](https://asrank.caida.org/asns/14593) | 10.0 | 0.4 | 39.6% | 1,491 |
| [AS212238](https://asrank.caida.org/asns/212238) | 0.0 | 0.0 | 0.0% | 482 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.3 | 0.3 | 2.1% | 356 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.2 | 0.2 | 22.8% | 329 |
| [AS1299](https://asrank.caida.org/asns/1299) | 5.1 | 0.1 | 24.4% | 279 |
| [AS2518](https://asrank.caida.org/asns/2518) | 2.1 | 0.8 | 309.6% | 265 |
| [AS30844](https://asrank.caida.org/asns/30844) | 82.8 | 19.5 | 1008.5% | 206 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.2 | 1.3 | 80.2% | 195 |
| [AS37061](https://asrank.caida.org/asns/37061) | 2.7 | 0.3 | 11.6% | 185 |

By country, **KE** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 5.2 | 0.4 | 9,685 |
| NL | 2.6 | 0.0 | 2,336 |
| JP | 0.7 | 0.0 | 1,857 |
| US | 0.9 | 0.3 | 460 |
| GB | 5.1 | 0.2 | 344 |
| CZ | 0.0 | 0.0 | 189 |
| SE | 0.2 | 0.2 | 137 |
| DE | 20.4 | 2.3 | 35 |

### September 2025

The single largest RTT contributor is **AS36914**, adding a mean of **7.3 ms** per traceroute (44.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 7.3 | 1.1 | 44.1% | 1,588 |
| [AS14593](https://asrank.caida.org/asns/14593) | 5.6 | 0.3 | 33.1% | 782 |
| [AS212238](https://asrank.caida.org/asns/212238) | 0.0 | 0.0 | 0.0% | 734 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.8 | 0.2 | 105.9% | 519 |
| [AS2518](https://asrank.caida.org/asns/2518) | 2.6 | 0.8 | 362.0% | 437 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 1.1% | 362 |
| [AS329437](https://asrank.caida.org/asns/329437) | 1.6 | 0.6 | 27.1% | 240 |
| [AS30844](https://asrank.caida.org/asns/30844) | 105.8 | 126.2 | 1344.0% | 226 |
| [AS36926](https://asrank.caida.org/asns/36926) | 23.7 | 0.4 | 16.9% | 200 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.0 | 1.0 | 73.2% | 176 |

By country, **KE** contributes the most to RTT with a mean of 7.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 7.1 | 0.3 | 7,834 |
| JP | 0.8 | 0.0 | 2,803 |
| NL | 0.4 | 0.0 | 1,551 |
| US | 3.4 | 0.2 | 878 |
| GB | 1.5 | 0.1 | 690 |
| CZ | 0.0 | 0.0 | 335 |
| DE | 0.6 | 0.1 | 53 |
| SE | 0.2 | 0.1 | 28 |

### October 2025

The single largest RTT contributor is **AS36914**, adding a mean of **10.1 ms** per traceroute (47.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 10.1 | 1.1 | 47.7% | 2,645 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.8% | 2,363 |
| [AS14593](https://asrank.caida.org/asns/14593) | 143.9 | 0.5 | 497.9% | 2,255 |
| [AS36926](https://asrank.caida.org/asns/36926) | 4.0 | 2.5 | 15.4% | 1,045 |
| [AS212238](https://asrank.caida.org/asns/212238) | 0.0 | 0.0 | 0.0% | 383 |
| [AS30844](https://asrank.caida.org/asns/30844) | 93.5 | 127.8 | 1042.5% | 231 |
| [AS1273](https://asrank.caida.org/asns/1273) | 3.9 | 0.2 | 139.5% | 215 |
| [AS6830](https://asrank.caida.org/asns/6830) | 10.1 | 0.3 | 384.9% | 165 |
| [AS43350](https://asrank.caida.org/asns/43350) | 345.5 | 0.0 | 407.7% | 132 |
| [AS329535](https://asrank.caida.org/asns/329535) | 1.7 | 1.5 | 35.3% | 96 |

By country, **KE** contributes the most to RTT with a mean of 24.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 24.2 | 0.3 | 15,656 |
| US | 0.3 | 0.0 | 1,724 |
| NL | 31.8 | 0.1 | 1,500 |
| GB | 2.9 | 0.0 | 581 |
| CZ | 0.2 | 0.0 | 174 |
| DE | 30.5 | 4.4 | 48 |
| ZA | 21.6 | 1.5 | 28 |
| IE | 4.9 | 4.8 | 20 |

### November 2025

The single largest RTT contributor is **AS14593**, adding a mean of **17.4 ms** per traceroute (71.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 17.4 | 0.4 | 71.2% | 1,765 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.7% | 1,627 |
| [AS36914](https://asrank.caida.org/asns/36914) | 2.9 | 1.4 | 15.5% | 1,581 |
| [AS15169](https://asrank.caida.org/asns/15169) | 7.5 | 1.7 | 105.0% | 352 |
| [AS36926](https://asrank.caida.org/asns/36926) | 9.2 | 8.5 | 31.0% | 343 |
| [AS212238](https://asrank.caida.org/asns/212238) | 0.0 | 0.0 | 0.0% | 193 |
| [AS43350](https://asrank.caida.org/asns/43350) | 27.4 | 4.7 | 731.0% | 154 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.5 | 0.5 | 50.2% | 151 |
| [AS9009](https://asrank.caida.org/asns/9009) | 6.7 | 0.0 | 13.1% | 145 |
| [AS208172](https://asrank.caida.org/asns/208172) | 0.0 | 0.0 | 0.0% | 137 |

By country, **KE** contributes the most to RTT with a mean of 5.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 5.2 | 0.3 | 8,806 |
| US | 1.8 | 0.4 | 690 |
| NL | 9.6 | 0.3 | 680 |
| CH | 6.4 | 1.3 | 527 |
| RO | 1999.1 | 0.0 | 445 |
| NO | 0.5 | 0.0 | 436 |
| CZ | 0.3 | 0.0 | 332 |
| DE | 12.3 | 8.2 | 207 |

### December 2025

The single largest RTT contributor is **AS36914**, adding a mean of **2.6 ms** per traceroute (18.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.6 | 1.2 | 18.4% | 2,037 |
| [AS36926](https://asrank.caida.org/asns/36926) | 5.2 | 5.5 | 18.2% | 1,494 |
| [AS327708](https://asrank.caida.org/asns/327708) | 0.1 | 0.0 | 0.6% | 525 |
| [AS328977](https://asrank.caida.org/asns/328977) | 0.2 | 0.2 | 0.7% | 444 |
| [AS14593](https://asrank.caida.org/asns/14593) | 108.9 | 0.4 | 374.6% | 316 |
| [AS60068](https://asrank.caida.org/asns/60068) | 0.3 | 0.2 | 35.7% | 209 |
| [AS36866](https://asrank.caida.org/asns/36866) | 3.4 | 2.9 | 16.7% | 168 |
| [AS37061](https://asrank.caida.org/asns/37061) | 1.8 | 0.0 | 12.7% | 123 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2.3 | 2.1 | 118.5% | 120 |
| [AS33771](https://asrank.caida.org/asns/33771) | 10.6 | 10.8 | 55.1% | 115 |

By country, **KE** contributes the most to RTT with a mean of 6.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 6.1 | 0.4 | 9,134 |
| JP | 0.7 | 0.1 | 1,184 |
| NL | 1.2 | 0.3 | 352 |
| CZ | 0.0 | 0.0 | 109 |
| US | 0.5 | 0.4 | 82 |
| GB | 43.4 | 0.7 | 15 |
| IE | 4.8 | 5.3 | 10 |
| FR | 0.9 | 0.0 | 5 |

### January 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.5 ms** per traceroute (18.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.5 | 1.1 | 18.0% | 3,561 |
| [AS36926](https://asrank.caida.org/asns/36926) | 2.0 | 2.3 | 7.9% | 1,567 |
| [AS327708](https://asrank.caida.org/asns/327708) | 0.1 | 0.0 | 1.0% | 739 |
| [AS14593](https://asrank.caida.org/asns/14593) | 40.0 | 0.3 | 164.2% | 664 |
| [AS49981](https://asrank.caida.org/asns/49981) | 1.8 | 1.1 | 65.4% | 526 |
| [AS9009](https://asrank.caida.org/asns/9009) | 0.0 | 0.0 | 0.0% | 387 |
| [AS36866](https://asrank.caida.org/asns/36866) | 3.2 | 2.8 | 15.5% | 330 |
| [AS329452](https://asrank.caida.org/asns/329452) | 0.0 | 0.0 | 0.0% | 271 |
| [AS37100](https://asrank.caida.org/asns/37100) | 0.9 | 0.2 | 25.0% | 271 |
| [AS1299](https://asrank.caida.org/asns/1299) | 33.7 | 33.8 | 107.2% | 197 |

By country, **KE** contributes the most to RTT with a mean of 3.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 3.5 | 0.3 | 14,248 |
| NL | 0.9 | 0.2 | 2,025 |
| RO | 0.9 | 0.0 | 1,142 |
| GB | 4.3 | 0.0 | 720 |
| BG | 14.8 | 15.7 | 381 |
| US | 1.8 | 0.2 | 251 |
| AT | 14.2 | 14.0 | 215 |
| IE | 4.9 | 8.0 | 40 |

### February 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.8 ms** per traceroute (19.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.8 | 1.2 | 19.7% | 3,328 |
| [AS36926](https://asrank.caida.org/asns/36926) | 2.9 | 2.4 | 11.2% | 1,613 |
| [AS327708](https://asrank.caida.org/asns/327708) | 0.0 | 0.0 | 0.0% | 578 |
| [AS12455](https://asrank.caida.org/asns/12455) | 0.8 | 0.6 | 6.4% | 501 |
| [AS14593](https://asrank.caida.org/asns/14593) | 43.1 | 0.3 | 175.5% | 388 |
| [AS328490](https://asrank.caida.org/asns/328490) | 1.7 | 0.0 | 18.7% | 178 |
| [AS329535](https://asrank.caida.org/asns/329535) | 1.0 | 0.9 | 24.2% | 173 |
| [AS37100](https://asrank.caida.org/asns/37100) | 1.9 | 0.2 | 22.9% | 152 |
| [AS329452](https://asrank.caida.org/asns/329452) | 0.0 | 0.0 | 0.0% | 149 |
| [AS30844](https://asrank.caida.org/asns/30844) | 53.1 | 4.8 | 1006.0% | 90 |

By country, **KE** contributes the most to RTT with a mean of 2.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 2.7 | 0.4 | 13,687 |
| MG | 9.7 | 0.4 | 10 |
| ZA | 21.7 | 15.9 | 8 |
| US | 0.0 | 0.0 | 4 |

### March 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.2 ms** per traceroute (17.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.2 | 1.2 | 17.2% | 4,414 |
| [AS36926](https://asrank.caida.org/asns/36926) | 3.4 | 2.4 | 12.7% | 1,964 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.9 | 0.3 | 3.6% | 992 |
| [AS37100](https://asrank.caida.org/asns/37100) | 2.0 | 0.3 | 35.2% | 339 |
| [AS12455](https://asrank.caida.org/asns/12455) | 0.6 | 0.5 | 4.7% | 263 |
| [AS329452](https://asrank.caida.org/asns/329452) | 0.0 | 0.0 | 0.0% | 240 |
| [AS329101](https://asrank.caida.org/asns/329101) | 0.2 | 0.1 | 2.8% | 147 |
| [AS329409](https://asrank.caida.org/asns/329409) | 0.3 | 0.2 | 4.9% | 145 |
| [AS329535](https://asrank.caida.org/asns/329535) | 59.9 | 0.8 | 1707.0% | 134 |
| [AS30844](https://asrank.caida.org/asns/30844) | 24.7 | 4.6 | 397.1% | 134 |

By country, **KE** contributes the most to RTT with a mean of 1.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 1.7 | 0.3 | 18,210 |
| ZA | 0.0 | 0.0 | 7 |

### April 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.4 ms** per traceroute (18.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.4 | 1.1 | 18.6% | 1,747 |
| [AS36926](https://asrank.caida.org/asns/36926) | 4.3 | 5.5 | 15.6% | 645 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4.2 | 0.3 | 16.7% | 577 |
| [AS30844](https://asrank.caida.org/asns/30844) | 39.7 | 0.9 | 168.4% | 237 |
| [AS328490](https://asrank.caida.org/asns/328490) | 5.4 | 3.5 | 65.7% | 117 |
| [AS329656](https://asrank.caida.org/asns/329656) | 0.0 | 0.0 | 0.0% | 117 |
| [AS328331](https://asrank.caida.org/asns/328331) | 0.1 | 0.0 | 0.7% | 94 |
| [AS37100](https://asrank.caida.org/asns/37100) | 0.3 | 0.2 | 7.1% | 77 |
| [AS329452](https://asrank.caida.org/asns/329452) | 0.0 | 0.0 | 0.0% | 77 |
| [AS12455](https://asrank.caida.org/asns/12455) | 0.8 | 0.6 | 7.1% | 60 |

By country, **KE** contributes the most to RTT with a mean of 2.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 2.4 | 0.3 | 7,878 |
| GB | 39.8 | 0.6 | 28 |
| IE | 3.2 | 0.2 | 24 |
| US | 0.0 | 0.0 | 22 |
| FR | 0.0 | 0.0 | 9 |
| NL | 5.0 | 5.0 | 1 |

### May 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.9 ms** per traceroute (19.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.9 | 1.0 | 19.6% | 10,698 |
| [AS14593](https://asrank.caida.org/asns/14593) | 52.9 | 0.3 | 210.5% | 4,851 |
| [AS36926](https://asrank.caida.org/asns/36926) | 3.2 | 2.4 | 12.6% | 3,705 |
| [AS327708](https://asrank.caida.org/asns/327708) | 1.2 | 0.0 | 0.8% | 1,368 |
| [AS30844](https://asrank.caida.org/asns/30844) | 37.8 | 2.6 | 206.6% | 1,084 |
| [AS12455](https://asrank.caida.org/asns/12455) | 0.9 | 0.6 | 8.5% | 554 |
| [AS37054](https://asrank.caida.org/asns/37054) | 76.3 | 46.8 | 50.4% | 539 |
| [AS329452](https://asrank.caida.org/asns/329452) | 0.0 | 0.0 | 0.0% | 324 |
| [AS37100](https://asrank.caida.org/asns/37100) | 49.8 | 51.5 | 45.8% | 319 |
| [AS327996](https://asrank.caida.org/asns/327996) | 0.5 | 0.0 | 0.4% | 253 |

By country, **KE** contributes the most to RTT with a mean of 7.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 7.0 | 0.3 | 47,856 |
| MG | 9.0 | 0.4 | 2,502 |
| ZA | 15.4 | 0.0 | 2,496 |
| GB | 2456.1 | 5.3 | 289 |
| US | 25.2 | 28.6 | 252 |
| MU | 2.6 | 0.1 | 98 |
| NL | 3.6 | 0.0 | 73 |
| FR | 3359.7 | 0.0 | 60 |

### June 2026

The single largest RTT contributor is **AS36914**, adding a mean of **1.1 ms** per traceroute (10.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 1.1 | 0.7 | 10.1% | 61 |
| [AS329656](https://asrank.caida.org/asns/329656) | 11.3 | 4.1 | 101.2% | 36 |
| [AS37054](https://asrank.caida.org/asns/37054) | 190.9 | 230.4 | 58.7% | 26 |
| [AS15399](https://asrank.caida.org/asns/15399) | 14.0 | 1.7 | 201.6% | 25 |
| [AS174](https://asrank.caida.org/asns/174) | 26065.6 | 35732.5 | 6331.0% | 17 |
| [AS37271](https://asrank.caida.org/asns/37271) | 14042.6 | 3.8 | 3634.8% | 16 |
| [AS327996](https://asrank.caida.org/asns/327996) | 4.6 | 1.4 | 3.8% | 5 |
| [AS30844](https://asrank.caida.org/asns/30844) | 78.4 | 73.5 | 71.3% | 5 |
| [AS37100](https://asrank.caida.org/asns/37100) | 79.4 | 83.8 | 81.5% | 4 |
| [AS329741](https://asrank.caida.org/asns/329741) | 0.6 | 0.8 | 0.6% | 4 |

By country, **KE** contributes the most to RTT with a mean of 3.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 3.3 | 0.5 | 302 |
| MG | 13.3 | 0.4 | 118 |
| GB | 4772.7 | 0.0 | 93 |
| ZA | 29.9 | 2.0 | 55 |
| FR | 9373.1 | 32.4 | 24 |
| US | 122.9 | 178.7 | 10 |
| MU | 7.6 | 9.1 | 4 |
| UG | 25.9 | 25.9 | 1 |

### July 2026

The single largest RTT contributor is **AS36914**, adding a mean of **4.5 ms** per traceroute (30.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 4.5 | 0.9 | 30.6% | 39,493 |
| [AS36926](https://asrank.caida.org/asns/36926) | 4.5 | 2.3 | 10.8% | 19,488 |
| [AS327708](https://asrank.caida.org/asns/327708) | 0.5 | 0.0 | 0.4% | 6,187 |
| [AS14593](https://asrank.caida.org/asns/14593) | 275.7 | 0.3 | 1293.8% | 6,089 |
| [AS37054](https://asrank.caida.org/asns/37054) | 74.0 | 47.7 | 50.7% | 2,130 |
| [AS30844](https://asrank.caida.org/asns/30844) | 96.3 | 0.9 | 265.2% | 2,080 |
| [AS16637](https://asrank.caida.org/asns/16637) | 12.1 | 1.5 | 49.7% | 1,989 |
| [AS328856](https://asrank.caida.org/asns/328856) | 0.1 | 0.0 | 4.1% | 1,888 |
| [AS9129](https://asrank.caida.org/asns/9129) | 11.1 | 0.0 | 8.7% | 1,640 |
| [AS37100](https://asrank.caida.org/asns/37100) | 68.8 | 66.1 | 56.0% | 1,068 |

By country, **KE** contributes the most to RTT with a mean of 15.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 15.7 | 0.3 | 167,750 |
| ZA | 13.8 | 0.2 | 11,566 |
| MG | 8.8 | 0.5 | 9,550 |
| GB | 3253.7 | 0.4 | 1,077 |
| TZ | 5.1 | 2.9 | 956 |
| US | 32.3 | 27.2 | 767 |
| NL | 7.9 | 6.2 | 283 |
| FR | 2147.9 | 2.7 | 206 |

### August 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.6 ms** per traceroute (17.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.6 | 0.5 | 17.7% | 33,754 |
| [AS36926](https://asrank.caida.org/asns/36926) | 3.3 | 2.6 | 11.9% | 14,738 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2193.5 | 0.9 | 9010.8% | 5,467 |
| [AS16637](https://asrank.caida.org/asns/16637) | 18.1 | 7.1 | 102.6% | 1,914 |
| [AS37054](https://asrank.caida.org/asns/37054) | 54.7 | 43.8 | 35.5% | 1,770 |
| [AS9129](https://asrank.caida.org/asns/9129) | 1.7 | 0.0 | 5.6% | 1,616 |
| [AS328856](https://asrank.caida.org/asns/328856) | 0.4 | 0.4 | 10.1% | 1,332 |
| [AS36866](https://asrank.caida.org/asns/36866) | 13.1 | 3.4 | 57.5% | 1,244 |
| [AS30844](https://asrank.caida.org/asns/30844) | 57.4 | 9.7 | 137.0% | 1,189 |
| [AS329535](https://asrank.caida.org/asns/329535) | 9.1 | 0.4 | 185.1% | 1,156 |

By country, **KE** contributes the most to RTT with a mean of 89.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 89.1 | 0.4 | 135,908 |
| ZA | 22.1 | 6.0 | 7,664 |
| MG | 3.6 | 0.4 | 6,346 |
| GB | 37.3 | 4.9 | 1,075 |
| TZ | 2.8 | 0.0 | 639 |
| US | 0.8 | 0.0 | 442 |
| FR | 15498.3 | 175.0 | 225 |
| NL | 114.9 | 135.5 | 222 |

### September 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.6 ms** per traceroute (18.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.6 | 0.6 | 18.9% | 51,075 |
| [AS36926](https://asrank.caida.org/asns/36926) | 2.7 | 2.4 | 9.9% | 18,638 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2189.6 | 0.8 | 9731.8% | 15,117 |
| [AS16637](https://asrank.caida.org/asns/16637) | 16.7 | 7.0 | 76.2% | 2,662 |
| [AS37054](https://asrank.caida.org/asns/37054) | 63.7 | 46.1 | 42.4% | 2,576 |
| [AS30844](https://asrank.caida.org/asns/30844) | 662.2 | 7.3 | 581.2% | 2,463 |
| [AS36866](https://asrank.caida.org/asns/36866) | 5.7 | 3.1 | 29.0% | 1,810 |
| [AS9129](https://asrank.caida.org/asns/9129) | 0.9 | 0.0 | 4.2% | 1,602 |
| [AS327972](https://asrank.caida.org/asns/327972) | 0.1 | 0.0 | 0.6% | 1,396 |
| [AS12455](https://asrank.caida.org/asns/12455) | 2.4 | 0.6 | 23.0% | 1,330 |

By country, **KE** contributes the most to RTT with a mean of 155.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 155.2 | 0.4 | 204,399 |
| ZA | 18.4 | 3.5 | 12,757 |
| MG | 5.7 | 0.4 | 10,158 |
| US | 7.2 | 0.0 | 1,767 |
| GB | 1216.0 | 1.8 | 597 |
| FR | 9599.8 | 34.1 | 253 |
| SE | 1.7 | 0.8 | 166 |
| NL | 194.5 | 6.5 | 146 |

### October 2026

The single largest RTT contributor is **AS36914**, adding a mean of **3.7 ms** per traceroute (22.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 3.7 | 1.1 | 22.2% | 63,163 |
| [AS36926](https://asrank.caida.org/asns/36926) | 3.2 | 2.5 | 11.2% | 37,692 |
| [AS14593](https://asrank.caida.org/asns/14593) | 789.4 | 0.3 | 3463.6% | 10,531 |
| [AS30844](https://asrank.caida.org/asns/30844) | 448.1 | 1.2 | 1346.3% | 4,014 |
| [AS37054](https://asrank.caida.org/asns/37054) | 68.1 | 48.8 | 48.0% | 3,423 |
| [AS37100](https://asrank.caida.org/asns/37100) | 58.4 | 60.9 | 49.6% | 2,284 |
| [AS16637](https://asrank.caida.org/asns/16637) | 14.4 | 3.2 | 59.4% | 1,816 |
| [AS9129](https://asrank.caida.org/asns/9129) | 0.5 | 0.0 | 1.4% | 1,376 |
| [AS329422](https://asrank.caida.org/asns/329422) | 0.3 | 0.3 | 8.6% | 1,239 |
| [AS12455](https://asrank.caida.org/asns/12455) | 1.4 | 0.6 | 11.3% | 1,108 |

By country, **KE** contributes the most to RTT with a mean of 39.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 39.2 | 0.4 | 272,622 |
| ZA | 15.4 | 1.7 | 17,091 |
| MG | 8.0 | 0.4 | 15,312 |
| US | 31.2 | 28.8 | 1,123 |
| GB | 3968.2 | 1.6 | 547 |
| NL | 12.3 | 5.1 | 191 |
| NG | 2.8 | 0.0 | 161 |
| FR | 20.8 | 7.3 | 88 |

### November 2026

The single largest RTT contributor is **AS36914**, adding a mean of **2.3 ms** per traceroute (13.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS36914](https://asrank.caida.org/asns/36914) | 2.3 | 0.8 | 13.1% | 29,641 |
| [AS36926](https://asrank.caida.org/asns/36926) | 7.2 | 2.7 | 13.8% | 17,353 |
| [AS327972](https://asrank.caida.org/asns/327972) | 0.1 | 0.0 | 0.5% | 2,765 |
| [AS30844](https://asrank.caida.org/asns/30844) | 18.2 | 1.3 | 51.8% | 2,764 |
| [AS14593](https://asrank.caida.org/asns/14593) | 353.5 | 0.4 | 1396.6% | 2,607 |
| [AS37054](https://asrank.caida.org/asns/37054) | 48.6 | 45.5 | 32.2% | 1,829 |
| [AS16637](https://asrank.caida.org/asns/16637) | 19.9 | 7.0 | 77.3% | 1,046 |
| [AS9129](https://asrank.caida.org/asns/9129) | 5.4 | 5.0 | 16.2% | 1,027 |
| [AS327708](https://asrank.caida.org/asns/327708) | 0.6 | 0.0 | 0.4% | 926 |
| [AS12455](https://asrank.caida.org/asns/12455) | 6.0 | 0.7 | 38.5% | 841 |

By country, **KE** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KE | 11.9 | 0.4 | 123,271 |
| MG | 3.6 | 0.4 | 6,547 |
| ZA | 112.7 | 5.3 | 6,228 |
| US | 0.8 | 0.0 | 498 |
| GB | 15.0 | 5.0 | 279 |
| NL | 125.9 | 136.3 | 134 |
| FR | 9768.3 | 64.8 | 98 |
| MU | 16.1 | 2.1 | 15 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| arn03 | 0.2% | 0.0% | -0.2pp |
| arn04 | 0.1% | 0.0% | -0.1pp |
| hel02 | 3.3% | 0.0% | -3.3pp |
| mpm02 | 14.3% | 4.9% | -9.4pp |
| nbo01 | 82.2% | 95.1% | +13.0pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 6.4 | 5.4 | -1.0 |
| **AS Path Length** (mean) | 2.2 | 1.9 | -0.3 |
| **Geo Distance** (mean) | 2667.2 km | 1286.4 km | -1380.7 km |
| **Countries Traversed** (mean) | 1.7 | 1.4 | -0.3 |

### IXP Crossing

- **January 2025:** 65.6% (3,196 / 4,869)
- **February 2025:** 64.7% (10,793 / 16,683)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| CINX:_CINX_Peering | 30 | 41 | ZA |
| DE-CIX_Frankfurt:_DE-CIX_Frankfurt_Peering_LAN | 68 | -- | DE |
| JINX:_JINX_Peering | 31 | -- | ZA |
| KIXP_-_Mombasa_icolo:_Main | 7 | -- | KE |
| KIXP_-_Nairobi | 1,506 | 3,468 | KE |
| KIXP_-_Nairobi:_Peering_LAN | 988 | 6,511 | KE |
| NAPAfrica_IX_Cape_Town | 288 | 129 | ZA |
| NAPAfrica_IX_Durban | 129 | 409 | ZA |
| NAPAfrica_IX_Johannesburg:_Peering | 149 | 235 | ZA |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 869 | 814 |
| Unique transit ASNs | 4 | 4 |
| HHI | 0.400 | 0.405 |
| Top-1 share | 80.0% | 100.0% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $<50$ km | 0.0103 | 0.0300 | 714 | 4,052 |
| 50–200 km | 0.0530 | 0.0381 | 624 | 4,258 |
| 200–1,000 km | 0.0719 | 0.0775 | 2,257 | 6,704 |
| 1,000–5,000 km | 0.0861 | 0.0842 | 309 | 663 |
| $>5{,}000$ km | 0.0693 | 0.1601 | 805 | 1,006 |
