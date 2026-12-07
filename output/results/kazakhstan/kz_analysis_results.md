# Kazakhstan School Traceroute Analysis Results

**Country:** Kazakhstan (KZ)  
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
| School measurements | 19,091 | 62,325 | 74,278 | 61,685 | 68,037 | 48,567 | 9,055 | 5,515 | 10,692 | 8,521 | 6,113 | 12,924 | 12,392 | 14,180 | 10,888 | 11,602 | 8,466 | 4,461 | 3,074 | 8,002 | 9,338 | 8,811 | 9,092 |
| …with a usable traceroute | 19,091 (100.0%) | 62,325 (100.0%) | 74,278 (100.0%) | 61,685 (100.0%) | 68,037 (100.0%) | 48,567 (100.0%) | 9,055 (100.0%) | 5,515 (100.0%) | 10,692 (100.0%) | 8,521 (100.0%) | 6,113 (100.0%) | 12,924 (100.0%) | 12,392 (100.0%) | 14,180 (100.0%) | 10,888 (100.0%) | 11,602 (100.0%) | 8,466 (100.0%) | 4,461 (100.0%) | 3,074 (100.0%) | 8,002 (100.0%) | 9,338 (100.0%) | 8,811 (100.0%) | 9,092 (100.0%) |
| Total rows | 19,091 | 62,325 | 74,278 | 61,685 | 68,037 | 48,567 | 9,055 | 5,515 | 10,692 | 8,521 | 6,113 | 12,924 | 12,392 | 14,180 | 10,888 | 11,602 | 8,466 | 4,461 | 3,074 | 8,002 | 9,338 | 8,811 | 9,092 |
| Unique school IPs | 1,555 | 2,626 | 2,566 | 2,169 | 1,770 | 1,394 | 688 | 1,273 | 2,002 | 1,522 | 1,531 | 2,433 | 2,281 | 2,778 | 2,415 | 2,582 | 1,984 | 1,121 | 840 | 1,859 | 2,571 | 2,389 | 2,376 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 64 | 457 | 577 | 928 | 743 | 906 | 648 | 295 | 163 | 690 | 692 | 602 | 611 |
| …from schools geolocated abroad | 5,172 | 17,827 | 25,329 | 34,106 | 39,884 | 33,876 | 1,712 | 51 | 74 | 124 | 13 | 10 | 5 | 0 | 13 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| …from IPs listed by several countries | 0 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 96 | 3 |
| …not run by the Giga Meter app | 19,091 | 62,325 | 74,278 | 61,685 | 68,037 | 48,567 | 9,055 | 5,515 | 10,692 | 8,521 | 4,846 | 7,280 | 5,575 | 5,280 | 3,402 | 3,236 | 2,158 | 1,167 | 701 | 1,915 | 2,256 | 1,568 | 1,530 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

4 school tests (0.0%) in November 2026 are from schools GIGA lists in Kazakhstan that geolocation places elsewhere (DE 3, AE 1). They are counted here.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| arn04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ath03 | -- | -- | -- | -- | 1 | 1 | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| beg01 | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ccu45117 | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| del02 | 5,659 | 18,218 | 18,274 | 1,767 | 449 | 156 | 64 | 371 | 3,702 | 83 | 23 | 102 | 256 | 132 | 21 | 28 | 41 | -- | -- | 1 | -- | -- | -- | 29.6% | 29.2% | 24.6% | 2.9% | 0.7% | 0.3% | 0.7% | 6.7% | 34.6% | 1.0% | 0.4% | 0.8% | 2.1% | 0.9% | 0.2% | 0.2% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| del04 | 3,973 | 12,767 | 16,562 | 1,698 | 346 | 132 | 71 | 333 | 3,223 | 74 | 22 | 111 | 258 | 127 | 29 | 13 | 30 | -- | -- | 2 | -- | -- | -- | 20.8% | 20.5% | 22.3% | 2.8% | 0.5% | 0.3% | 0.8% | 6.0% | 30.1% | 0.9% | 0.4% | 0.9% | 2.1% | 0.9% | 0.3% | 0.1% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| del05 | 1,115 | 3,867 | 3,527 | 259 | 55 | 23 | 4 | 103 | 617 | 26 | 13 | 23 | 72 | 36 | 10 | 1 | 11 | -- | -- | -- | -- | -- | -- | 5.8% | 6.2% | 4.7% | 0.4% | 0.1% | 0.0% | 0.0% | 1.9% | 5.8% | 0.3% | 0.2% | 0.2% | 0.6% | 0.3% | 0.1% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| del45117 | -- | -- | -- | -- | -- | -- | -- | -- | 154 | 9 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dfw396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| doh02 | -- | 13 | 17 | 41 | 72 | 145 | 2 | 1 | -- | 4 | -- | -- | -- | 6 | -- | -- | -- | 4 | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| doh03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | 130 | 155 | 10 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4% | 1.8% | 0.1% |
| fra03 | -- | -- | -- | 49 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra04 | -- | -- | -- | 60 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra08 | -- | -- | -- | 7 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra54825 | -- | -- | -- | 16 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hel02 | 2,819 | 8,705 | 9,792 | 5,736 | 6,675 | 3,780 | 2,603 | 1,278 | 1,134 | 1,158 | 121 | 5 | 21 | 20 | 18 | 3 | 9 | 6 | -- | -- | -- | -- | -- | 14.8% | 14.0% | 13.2% | 9.3% | 9.8% | 7.8% | 28.7% | 23.2% | 10.6% | 13.6% | 2.0% | 0.0% | 0.2% | 0.1% | 0.2% | 0.0% | 0.1% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| hel03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 89 | 44 | 70 | 51 | 75 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.9% | 0.5% | 0.7% | 0.6% | 0.8% |
| hel396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 786 | 2,023 | 2,499 | 2,815 | 3,015 | 2,227 | 2,201 | 1,457 | 1,216 | 525 | 1,779 | 3,022 | 2,785 | 2,850 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 9.2% | 33.1% | 19.3% | 22.7% | 21.3% | 20.5% | 19.0% | 17.2% | 27.3% | 17.1% | 22.2% | 32.4% | 31.6% | 31.3% |
| lax04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhe152605 | -- | -- | -- | -- | -- | -- | -- | -- | 1,189 | 5,881 | 3,282 | 9,111 | 7,886 | 9,831 | 7,902 | 8,707 | 6,398 | 2,792 | 1,779 | 3,294 | 379 | 385 | 410 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.1% | 69.0% | 53.7% | 70.5% | 63.6% | 69.3% | 72.6% | 75.0% | 75.6% | 62.6% | 57.9% | 41.2% | 4.1% | 4.4% | 4.5% |
| lhr396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lyp138910 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 466 | 1,891 | 160 | 97 | 119 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 15.2% | 23.6% | 1.7% | 1.1% | 1.3% |
| lyp150697 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 76 | 122 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 1.3% |
| oma396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 97 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.8% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof01 | 2,518 | 8,560 | 12,695 | 17,079 | 19,799 | 16,496 | 842 | 24 | 30 | 62 | 5 | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13.2% | 13.7% | 17.1% | 27.7% | 29.1% | 34.0% | 9.3% | 0.4% | 0.3% | 0.7% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sof02 | 2,571 | 8,708 | 12,375 | 16,739 | 19,720 | 16,622 | 836 | 25 | 33 | 53 | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13.5% | 14.0% | 16.7% | 27.1% | 29.0% | 34.2% | 9.2% | 0.5% | 0.3% | 0.6% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| sxr138800 | -- | -- | 452 | 17,850 | 19,380 | 10,073 | 4,401 | 3,299 | 542 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 510 | 4,898 | 4,460 | 4,927 | 0.0% | 0.0% | 0.6% | 28.9% | 28.5% | 20.7% | 48.6% | 59.8% | 5.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 6.4% | 52.5% | 50.6% | 54.2% |
| tgd01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tlv02 | 348 | 1,265 | 411 | 369 | 1,527 | 1,134 | 232 | 77 | 51 | 173 | 133 | 122 | 163 | 168 | 93 | 39 | 67 | 85 | -- | -- | -- | -- | -- | 1.8% | 2.0% | 0.6% | 0.6% | 2.2% | 2.3% | 2.6% | 1.4% | 0.5% | 2.0% | 2.2% | 0.9% | 1.3% | 1.2% | 0.9% | 0.3% | 0.8% | 1.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| tlv03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 40 | 199 | 193 | 447 | 225 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.3% | 2.5% | 2.1% | 5.1% | 2.5% |
| uln10076 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 208 | 474 | 923 | 770 | 778 | 562 | 606 | 443 | 358 | 175 | 258 | 374 | 324 | 303 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.4% | 7.8% | 7.1% | 6.2% | 5.5% | 5.2% | 5.2% | 5.2% | 8.0% | 5.7% | 3.2% | 4.0% | 3.7% | 3.3% |
| waw02 | 88 | 222 | 173 | 15 | 11 | 5 | -- | 4 | 14 | 3 | 9 | 21 | 54 | 67 | 26 | 4 | 10 | -- | -- | -- | -- | -- | -- | 0.5% | 0.4% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.1% | 0.0% | 0.1% | 0.2% | 0.4% | 0.5% | 0.2% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| waw03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 21 | 112 | 30 | 35 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 1.2% | 0.3% | 0.4% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | 5,172 | 301 | 17,796 | 394 | 25,226 | 457 | 33,972 | 472 | 39,884 | 421 | 33,876 | 356 | 2,166 | 102 | 651 | 176 | 2,154 | 250 | 1,402 | 209 | 750 | 176 | 2,079 | 352 | 1,956 | 242 | 2,509 | 376 | 1,552 | 271 | 2,451 | 375 | 1,848 | 373 | 931 | 274 | 457 | 145 | 1,212 | 351 | 1,319 | 375 | 1,097 | 298 | 1,369 | 384 |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 5,647 | 445 | 18,276 | 702 | 20,305 | 688 | 11,451 | 607 | 13,043 | 500 | 6,683 | 379 | 2,796 | 199 | 1,793 | 330 | 3,271 | 536 | 3,077 | 387 | 2,105 | 289 | 4,279 | 429 | 4,093 | 360 | 4,523 | 470 | 3,293 | 356 | 3,509 | 344 | 2,650 | 307 | 1,466 | 223 | 800 | 149 | 2,654 | 331 | 3,116 | 441 | 2,856 | 372 | 2,891 | 344 |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 2,814 | 129 | 7,894 | 188 | 11,621 | 260 | 6,974 | 207 | 6,283 | 184 | 3,557 | 132 | 1,286 | 112 | 1,170 | 167 | 2,515 | 215 | 1,665 | 156 | 1,033 | 128 | 2,934 | 258 | 2,613 | 236 | 2,752 | 266 | 2,152 | 230 | 1,830 | 234 | 1,041 | 159 | 304 | 58 | 345 | 48 | 986 | 140 | 987 | 145 | 1,147 | 141 | 975 | 131 |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 875 | 30 | 3,137 | 43 | 3,607 | 38 | 1,612 | 41 | 1,751 | 35 | 1,065 | 24 | 814 | 20 | 459 | 29 | 578 | 37 | 345 | 24 | 165 | 20 | 489 | 25 | 453 | 27 | 585 | 36 | 573 | 38 | 554 | 40 | 361 | 30 | 315 | 21 | 372 | 35 | 424 | 36 | 229 | 29 | 194 | 26 | 314 | 25 |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 1,159 | 311 | 3,498 | 596 | 2,468 | 462 | 1,436 | 300 | 1,091 | 210 | 641 | 155 | 176 | 52 | 264 | 172 | 648 | 411 | 577 | 356 | 923 | 505 | 1,074 | 597 | 1,090 | 606 | 1,350 | 779 | 1,511 | 779 | 1,400 | 786 | 863 | 511 | 497 | 297 | 338 | 217 | 766 | 454 | 1,435 | 811 | 1,345 | 788 | 1,103 | 672 |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 624 | 20 | 1,519 | 45 | 2,274 | 69 | 1,003 | 44 | 1,175 | 48 | 380 | 28 | 483 | 41 | 192 | 50 | 27 | 13 | 92 | 12 | 29 | 10 | 52 | 27 | 24 | 16 | 38 | 19 | 130 | 43 | 70 | 43 | 42 | 24 | 16 | 2 | 1 | 1 | 4 | 1 | 110 | 9 | 126 | 16 | 93 | 13 |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 628 | 125 | 2,178 | 280 | 2,083 | 283 | 1,222 | 206 | 1,203 | 149 | 522 | 108 | 244 | 50 | 229 | 101 | 425 | 201 | 301 | 119 | 327 | 118 | 390 | 174 | 401 | 174 | 454 | 211 | 201 | 114 | 274 | 159 | 220 | 141 | 103 | 42 | 125 | 63 | 200 | 126 | 156 | 106 | 177 | 120 | 197 | 119 |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 482 | 15 | 1,350 | 16 | 1,327 | 21 | 818 | 20 | 1,098 | 17 | 324 | 12 | 264 | 6 | 111 | 8 | 189 | 10 | 218 | 15 | 70 | 4 | 101 | 9 | 103 | 8 | 231 | 15 | 64 | 10 | 116 | 9 | 214 | 11 | 100 | 6 | 65 | 5 | 235 | 12 | 320 | 17 | 230 | 11 | 343 | 12 |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 28 | 4 | 1,120 | 20 | 575 | 13 | 637 | 25 | 468 | 4 | 207 | 3 | 167 | 4 | 116 | 3 | 87 | 4 | 104 | 5 | 64 | 3 | 72 | 3 | 41 | 2 | 29 | 1 | 7 | 1 | 8 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 237 | 76 | 785 | 179 | 991 | 154 | 876 | 157 | 646 | 123 | 710 | 148 | 331 | 86 | 295 | 201 | 377 | 239 | 294 | 176 | 401 | 232 | 716 | 383 | 735 | 369 | 822 | 414 | 821 | 412 | 867 | 446 | 530 | 300 | 357 | 158 | 291 | 154 | 428 | 229 | 595 | 385 | 661 | 405 | 694 | 438 |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 215 | 5 | 748 | 8 | 746 | 9 | 274 | 9 | 168 | 7 | 99 | 5 | -- | -- | 17 | 2 | 34 | 3 | 60 | 2 | 35 | 3 | 65 | 4 | 102 | 3 | 81 | 4 | 22 | 2 | 19 | 2 | 20 | 1 | -- | -- | -- | -- | 15 | 2 | 44 | 8 | 69 | 11 | 81 | 7 |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 100 | 6 | 571 | 6 | 440 | 4 | 54 | 3 | 54 | 6 | 14 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 24 | 1 | 8 | 2 | 15 | 2 | 31 | 3 |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 123 | 3 | 233 | 4 | 166 | 3 | 129 | 8 | 359 | 6 | 218 | 3 | 76 | 3 | 15 | 2 | 34 | 2 | 90 | 3 | 70 | 4 | 108 | 6 | 67 | 4 | 80 | 4 | 38 | 4 | 14 | 1 | 170 | 17 | -- | -- | -- | -- | 342 | 12 | 470 | 27 | 314 | 21 | 374 | 24 |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 118 | 17 | 352 | 43 | 287 | 31 | 80 | 23 | 36 | 14 | 14 | 7 | -- | -- | 2 | 1 | 60 | 28 | 64 | 29 | 32 | 15 | 76 | 30 | 57 | 18 | 65 | 19 | 55 | 17 | 29 | 11 | 49 | 18 | 9 | 5 | -- | -- | 29 | 13 | 10 | 6 | 26 | 15 | 36 | 13 |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 50 | 1 | 307 | 2 | 250 | 2 | 53 | 2 | 74 | 2 | 14 | 1 | 69 | 2 | 6 | 1 | -- | -- | 5 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 22 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 40 | 1 | 2 | 2 | 8 | 2 | 14 | 1 |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 61 autonomous systems connected by 181 observed edges, built from 17,980 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 396 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 61 | 181 | 17,980 |
| AS-city | 396 | 1,005 | 18,749 |
- IXP nodes in AS-city graph: **7**

### February 2025

The AS-level graph for this period contains 67 autonomous systems connected by 216 observed edges, built from 59,261 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 448 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 67 | 216 | 59,261 |
| AS-city | 448 | 1,202 | 60,815 |
- IXP nodes in AS-city graph: **7**

### March 2025

The AS-level graph for this period contains 69 autonomous systems connected by 256 observed edges, built from 71,552 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 466 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 69 | 256 | 71,552 |
| AS-city | 466 | 1,470 | 72,842 |
- IXP nodes in AS-city graph: **7**

### April 2025

The AS-level graph for this period contains 60 autonomous systems connected by 175 observed edges, built from 60,961 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 401 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 60 | 175 | 60,961 |
| AS-city | 401 | 1,092 | 61,326 |
- IXP nodes in AS-city graph: **7**

### May 2025

The AS-level graph for this period contains 58 autonomous systems connected by 130 observed edges, built from 67,191 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 373 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 58 | 130 | 67,191 |
| AS-city | 373 | 948 | 67,309 |
- IXP nodes in AS-city graph: **6**

### June 2025

The AS-level graph for this period contains 53 autonomous systems connected by 106 observed edges, built from 47,959 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 315 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 53 | 106 | 47,959 |
| AS-city | 315 | 755 | 47,965 |
- IXP nodes in AS-city graph: **5**

### July 2025

The AS-level graph for this period contains 45 autonomous systems connected by 108 observed edges, built from 8,879 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 265 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 45 | 108 | 8,879 |
| AS-city | 265 | 594 | 8,879 |
- IXP nodes in AS-city graph: **7**

### August 2025

The AS-level graph for this period contains 50 autonomous systems connected by 134 observed edges, built from 5,424 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 442 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 50 | 134 | 5,424 |
| AS-city | 442 | 1,100 | 5,433 |
- IXP nodes in AS-city graph: **7**

### September 2025

The AS-level graph for this period contains 56 autonomous systems connected by 219 observed edges, built from 10,610 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 373 location-specific nodes, of which **9** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 56 | 219 | 10,610 |
| AS-city | 373 | 1,134 | 10,651 |
- IXP nodes in AS-city graph: **9**

### October 2025

The AS-level graph for this period contains 59 autonomous systems connected by 173 observed edges, built from 8,394 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 374 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 59 | 173 | 8,394 |
| AS-city | 374 | 874 | 8,486 |
- IXP nodes in AS-city graph: **6**

### November 2025

The AS-level graph for this period contains 59 autonomous systems connected by 156 observed edges, built from 5,935 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 417 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 59 | 156 | 5,935 |
| AS-city | 417 | 893 | 6,105 |
- IXP nodes in AS-city graph: **8**

### December 2025

The AS-level graph for this period contains 63 autonomous systems connected by 188 observed edges, built from 12,713 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 404 location-specific nodes, of which **9** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 63 | 188 | 12,713 |
| AS-city | 404 | 992 | 12,885 |
- IXP nodes in AS-city graph: **9**

### January 2026

The AS-level graph for this period contains 57 autonomous systems connected by 181 observed edges, built from 11,784 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 618 location-specific nodes, of which **9** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 57 | 181 | 11,784 |
| AS-city | 618 | 1,487 | 12,326 |
- IXP nodes in AS-city graph: **9**

### February 2026

The AS-level graph for this period contains 60 autonomous systems connected by 192 observed edges, built from 13,437 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 623 location-specific nodes, of which **9** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 60 | 192 | 13,437 |
| AS-city | 623 | 1,623 | 14,060 |
- IXP nodes in AS-city graph: **9**

### March 2026

The AS-level graph for this period contains 53 autonomous systems connected by 170 observed edges, built from 10,558 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 637 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 53 | 170 | 10,558 |
| AS-city | 637 | 1,465 | 10,849 |
- IXP nodes in AS-city graph: **6**

### April 2026

The AS-level graph for this period contains 59 autonomous systems connected by 164 observed edges, built from 11,277 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 325 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 59 | 164 | 11,277 |
| AS-city | 325 | 805 | 11,554 |
- IXP nodes in AS-city graph: **8**

### May 2026

The AS-level graph for this period contains 49 autonomous systems connected by 152 observed edges, built from 8,214 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 319 location-specific nodes, of which **7** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 49 | 152 | 8,214 |
| AS-city | 319 | 814 | 8,447 |
- IXP nodes in AS-city graph: **7**

### June 2026

The AS-level graph for this period contains 42 autonomous systems connected by 111 observed edges, built from 4,324 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 252 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 42 | 111 | 4,324 |
| AS-city | 252 | 591 | 4,454 |
- IXP nodes in AS-city graph: **6**

### July 2026

The AS-level graph for this period contains 45 autonomous systems connected by 135 observed edges, built from 3,056 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 392 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 45 | 135 | 3,056 |
| AS-city | 392 | 868 | 3,070 |
- IXP nodes in AS-city graph: **6**

### August 2026

The AS-level graph for this period contains 58 autonomous systems connected by 172 observed edges, built from 7,988 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 482 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 58 | 172 | 7,988 |
| AS-city | 482 | 1,274 | 7,988 |
- IXP nodes in AS-city graph: **8**

### September 2026

The AS-level graph for this period contains 58 autonomous systems connected by 172 observed edges, built from 9,151 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 506 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 58 | 172 | 9,151 |
| AS-city | 506 | 1,468 | 9,255 |
- IXP nodes in AS-city graph: **6**

### October 2026

The AS-level graph for this period contains 65 autonomous systems connected by 211 observed edges, built from 8,089 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 515 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 65 | 211 | 8,089 |
| AS-city | 515 | 1,462 | 8,686 |
- IXP nodes in AS-city graph: **8**

### November 2026

The AS-level graph for this period contains 69 autonomous systems connected by 226 observed edges, built from 9,082 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 560 location-specific nodes, of which **8** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 69 | 226 | 9,082 |
| AS-city | 560 | 1,524 | 9,083 |
- IXP nodes in AS-city graph: **8**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **7.7 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 7,758 km (median 6,007 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.7 / 7.0 | 7.7 / 7.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 7758.0 / 6007.3 | 7758.0 / 6007.3 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **7.8 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 7,784 km (median 5,969 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.8 / 7.0 | 7.8 / 7.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 7784.1 / 5969.3 | 7784.1 / 5969.3 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **7.6 IP hops** and cross **2.7 autonomous systems** on average. The mean geographic path distance is 7,344 km (median 5,625 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.6 / 6.0 | 7.6 / 6.0 |
| **AS Path Length** | 2.7 / 2.0 | 2.7 / 2.0 |
| **Geographic Distance (km)** | 7343.6 / 5625.2 | 7343.6 / 5625.2 |
| **Countries Traversed** | 2.5 / 2.0 | 2.5 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 5,891 km (median 2,676 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 5.0 | 6.8 / 5.0 |
| **AS Path Length** | 2.8 / 2.0 | 2.8 / 2.0 |
| **Geographic Distance (km)** | 5890.9 / 2676.1 | 5890.9 / 2676.1 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.8 autonomous systems** on average. The mean geographic path distance is 5,839 km (median 2,676 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 5.0 | 6.7 / 5.0 |
| **AS Path Length** | 2.8 / 2.0 | 2.8 / 2.0 |
| **Geographic Distance (km)** | 5839.2 / 2676.1 | 5839.2 / 2676.1 |
| **Countries Traversed** | 2.8 / 3.0 | 2.8 / 3.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **5.8 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 4,065 km (median 2,022 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.8 / 4.0 | 5.8 / 4.0 |
| **AS Path Length** | 2.6 / 2.0 | 2.6 / 2.0 |
| **Geographic Distance (km)** | 4064.9 / 2021.7 | 4064.9 / 2021.7 |
| **Countries Traversed** | 1.8 / 1.0 | 1.8 / 1.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **8.2 IP hops** and cross **3.7 autonomous systems** on average. The mean geographic path distance is 8,873 km (median 11,452 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.2 / 8.0 | 8.2 / 8.0 |
| **AS Path Length** | 3.7 / 4.0 | 3.7 / 4.0 |
| **Geographic Distance (km)** | 8873.0 / 11452.1 | 8873.0 / 11452.1 |
| **Countries Traversed** | 3.1 / 4.0 | 3.1 / 4.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **9.6 IP hops** and cross **4.2 autonomous systems** on average. The mean geographic path distance is 12,699 km (median 12,249 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 9.6 / 10.0 | 9.6 / 10.0 |
| **AS Path Length** | 4.2 / 4.0 | 4.2 / 4.0 |
| **Geographic Distance (km)** | 12698.8 / 12249.5 | 12698.8 / 12249.5 |
| **Countries Traversed** | 3.9 / 4.0 | 3.9 / 4.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **11.1 IP hops** and cross **3.8 autonomous systems** on average. The mean geographic path distance is 12,477 km (median 12,422 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.1 / 11.0 | 11.1 / 11.0 |
| **AS Path Length** | 3.8 / 4.0 | 3.8 / 4.0 |
| **Geographic Distance (km)** | 12476.6 / 12422.3 | 12476.6 / 12422.3 |
| **Countries Traversed** | 3.5 / 4.0 | 3.5 / 4.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **13.0 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 10,590 km (median 9,966 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.0 / 13.0 | 13.0 / 13.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 10590.2 / 9966.1 | 10590.2 / 9966.1 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **12.6 IP hops** and cross **4.8 autonomous systems** on average. The mean geographic path distance is 11,405 km (median 9,907 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.6 / 13.0 | 12.6 / 13.0 |
| **AS Path Length** | 4.8 / 5.0 | 4.8 / 5.0 |
| **Geographic Distance (km)** | 11404.9 / 9907.2 | 11404.9 / 9907.2 |
| **Countries Traversed** | 3.2 / 3.0 | 3.2 / 3.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **13.6 IP hops** and cross **5.1 autonomous systems** on average. The mean geographic path distance is 11,814 km (median 11,006 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.6 / 14.0 | 13.6 / 14.0 |
| **AS Path Length** | 5.1 / 5.0 | 5.1 / 5.0 |
| **Geographic Distance (km)** | 11814.2 / 11006.5 | 11814.2 / 11006.5 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **12.8 IP hops** and cross **4.8 autonomous systems** on average. The mean geographic path distance is 11,394 km (median 10,961 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.8 / 13.0 | 12.8 / 13.0 |
| **AS Path Length** | 4.8 / 5.0 | 4.8 / 5.0 |
| **Geographic Distance (km)** | 11393.5 / 10961.2 | 11393.5 / 10961.2 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **13.1 IP hops** and cross **4.9 autonomous systems** on average. The mean geographic path distance is 11,767 km (median 10,971 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.1 / 14.0 | 13.1 / 14.0 |
| **AS Path Length** | 4.9 / 5.0 | 4.9 / 5.0 |
| **Geographic Distance (km)** | 11766.7 / 10970.8 | 11766.7 / 10970.8 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **13.5 IP hops** and cross **5.0 autonomous systems** on average. The mean geographic path distance is 11,338 km (median 10,971 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.5 / 14.0 | 13.5 / 14.0 |
| **AS Path Length** | 5.0 / 5.0 | 5.0 / 5.0 |
| **Geographic Distance (km)** | 11338.2 / 10970.8 | 11338.2 / 10970.8 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **13.8 IP hops** and cross **5.1 autonomous systems** on average. The mean geographic path distance is 12,556 km (median 11,640 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.8 / 14.0 | 13.8 / 14.0 |
| **AS Path Length** | 5.1 / 5.0 | 5.1 / 5.0 |
| **Geographic Distance (km)** | 12556.2 / 11639.7 | 12556.2 / 11639.7 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **13.5 IP hops** and cross **5.1 autonomous systems** on average. The mean geographic path distance is 13,974 km (median 11,640 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.5 / 14.0 | 13.5 / 14.0 |
| **AS Path Length** | 5.1 / 5.0 | 5.1 / 5.0 |
| **Geographic Distance (km)** | 13973.9 / 11639.7 | 13973.9 / 11639.7 |
| **Countries Traversed** | 3.4 / 3.0 | 3.4 / 3.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **12.6 IP hops** and cross **4.5 autonomous systems** on average. The mean geographic path distance is 10,701 km (median 8,557 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.6 / 13.0 | 12.6 / 13.0 |
| **AS Path Length** | 4.5 / 4.0 | 4.5 / 4.0 |
| **Geographic Distance (km)** | 10701.2 / 8557.1 | 10701.2 / 8557.1 |
| **Countries Traversed** | 3.0 / 3.0 | 3.0 / 3.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **12.7 IP hops** and cross **4.8 autonomous systems** on average. The mean geographic path distance is 9,990 km (median 9,052 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.7 / 13.0 | 12.7 / 13.0 |
| **AS Path Length** | 4.8 / 5.0 | 4.8 / 5.0 |
| **Geographic Distance (km)** | 9990.1 / 9051.9 | 9990.1 / 9051.9 |
| **Countries Traversed** | 3.1 / 3.0 | 3.1 / 3.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **13.9 IP hops** and cross **4.7 autonomous systems** on average. The mean geographic path distance is 10,273 km (median 9,358 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 13.9 / 14.0 | 13.9 / 14.0 |
| **AS Path Length** | 4.7 / 5.0 | 4.7 / 5.0 |
| **Geographic Distance (km)** | 10272.9 / 9357.8 | 10272.9 / 9357.8 |
| **Countries Traversed** | 3.3 / 3.0 | 3.3 / 3.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **11.7 IP hops** and cross **4.5 autonomous systems** on average. The mean geographic path distance is 11,932 km (median 11,695 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.7 / 12.0 | 11.7 / 12.0 |
| **AS Path Length** | 4.5 / 4.0 | 4.5 / 4.0 |
| **Geographic Distance (km)** | 11932.0 / 11695.0 | 11932.0 / 11695.0 |
| **Countries Traversed** | 3.5 / 4.0 | 3.5 / 4.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **11.2 IP hops** and cross **4.4 autonomous systems** on average. The mean geographic path distance is 12,562 km (median 11,948 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 11.2 / 11.0 | 11.2 / 11.0 |
| **AS Path Length** | 4.4 / 5.0 | 4.4 / 5.0 |
| **Geographic Distance (km)** | 12561.6 / 11948.4 | 12561.6 / 11948.4 |
| **Countries Traversed** | 3.6 / 4.0 | 3.6 / 4.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **12.1 IP hops** and cross **4.6 autonomous systems** on average. The mean geographic path distance is 11,058 km (median 10,818 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 12.1 / 12.0 | 12.1 / 12.0 |
| **AS Path Length** | 4.6 / 5.0 | 4.6 / 5.0 |
| **Geographic Distance (km)** | 11058.4 / 10817.7 | 11058.4 / 10817.7 |
| **Countries Traversed** | 3.6 / 4.0 | 3.6 / 4.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

The low crossing rate ($f_{\text{IXP}} = 2,804 / 19,091 = 14.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 14.7% of tests cross at least one IXP (2,804 / 19,091)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 21.9% | 0.22 | 5,659 |
| del04 | 11.5% | 0.11 | 3,973 |
| del05 | 3.5% | 0.03 | 1,115 |
| hel02 | 36.6% | 0.37 | 2,819 |
| sof01 | 0.0% | 0.00 | 2,518 |
| sof02 | 0.0% | 0.00 | 2,571 |
| tlv02 | 0.0% | 0.00 | 348 |
| waw02 | 46.6% | 0.47 | 88 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS41007](https://asrank.caida.org/asns/41007) | CTC ASTANA LTD | **100.0%** | 3 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS51878](https://asrank.caida.org/asns/51878) | TOO "IK-Broker" | **100.0%** | 1 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **94.7%** | 624 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (90.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (2.7%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (1.4%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.3%) |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | **73.9%** | 23 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (52.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (21.7%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **71.4%** | 1,159 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (48.3%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (14.2%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (6.0%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (2.9%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **61.4%** | 215 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (61.4%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 49.3% | 152 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (28.3%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (15.8%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (5.3%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 48.6% | 72 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (47.2%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (1.4%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 41.7% | 628 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (31.5%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (10.2%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 41.1% | 875 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (40.1%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.7%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.3%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 38.9% | 18 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (22.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (11.1%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (5.6%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 37.3% | 118 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (29.7%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (6.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.8%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 31.6% | 57 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (21.1%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (10.5%) |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 26.0% | 100 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (16.0%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (10.0%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 25.9% | 85 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (18.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (7.1%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 24.5% | 482 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (22.4%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (2.1%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 23.6% | 237 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (23.6%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 20.3% | 69 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (20.3%) |
| [AS61367](https://asrank.caida.org/asns/61367) | TOO "B-TEL" | 19.6% | 112 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (11.6%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (8.0%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 9.8% | 123 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.7%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (2.4%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.8%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.8%) |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 8.0% | 50 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (8.0%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 3.4% | 2,814 | [NetIX](https://www.peeringdb.com/search?q=NetIX) (2.4%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (1.0%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 1.1% | 5,647 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.3%) |
| [AS8200](https://asrank.caida.org/asns/8200) | Uplink LLC | 0.0% | 56 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 5,172 | -- |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 0.0% | 48 | -- |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 68 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 27 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 28 | -- |
| [AS211160](https://asrank.caida.org/asns/211160) | Dalsvyaz Ltd. | 0.0% | 28 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 1,206 | DE | del02, del04 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 1,123 | RU | del02, del05, hel02, waw02 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 219 | DE | del02, del04 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 131 | DE | del04 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 103 | GB | del04 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 16 | JP | del05 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 6 | JP | del05 |

### February 2025

The low crossing rate ($f_{\text{IXP}} = 8,069 / 62,325 = 12.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 12.9% of tests cross at least one IXP (8,069 / 62,325)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 20.2% | 0.20 | 18,218 |
| del04 | 13.6% | 0.14 | 12,767 |
| del05 | 2.5% | 0.03 | 3,867 |
| doh02 | 0.0% | 0.00 | 13 |
| hel02 | 28.7% | 0.29 | 8,705 |
| sof01 | 0.0% | 0.00 | 8,560 |
| sof02 | 0.0% | 0.00 | 8,708 |
| tlv02 | 0.0% | 0.00 | 1,265 |
| waw02 | 30.2% | 0.30 | 222 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | **100.0%** | 7 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS51878](https://asrank.caida.org/asns/51878) | TOO "IK-Broker" | **100.0%** | 5 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **91.1%** | 1,519 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (78.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (8.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (2.2%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (1.6%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.3%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **73.7%** | 236 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (62.7%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (11.0%) |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | **64.4%** | 118 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (35.6%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (28.8%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **60.3%** | 3,498 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (40.9%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (12.4%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (4.6%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (1.8%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.5%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.1%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | **56.3%** | 2,178 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (51.2%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (5.0%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (0.1%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **54.5%** | 286 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (36.0%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (11.9%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (6.6%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | **53.8%** | 117 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (41.9%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (9.4%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (2.6%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **50.8%** | 748 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (49.9%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.9%) |
| [AS41007](https://asrank.caida.org/asns/41007) | CTC ASTANA LTD | 46.3% | 82 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (43.9%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (2.4%) |
| [AS61367](https://asrank.caida.org/asns/61367) | TOO "B-TEL" | 44.9% | 272 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (44.9%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 44.7% | 246 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (29.3%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (13.0%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (2.4%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 39.7% | 224 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (39.7%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 39.5% | 261 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (20.7%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (18.8%) |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 38.1% | 307 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (36.8%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (1.3%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 37.2% | 352 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (23.9%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (4.8%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (4.8%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (3.7%) |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 35.9% | 571 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (34.2%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (1.8%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 34.8% | 23 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (26.1%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (8.7%) |
| [AS8193](https://asrank.caida.org/asns/8193) | Uzbektelekom Joint Stock Company | 28.6% | 14 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (28.6%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 27.8% | 1,350 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (27.5%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.3%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 24.2% | 785 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (23.1%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (1.1%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 16.7% | 233 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (16.7%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 9.1% | 3,137 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (9.1%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 7.1% | 7,894 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (7.0%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.2%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 1.0% | 198 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (1.0%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 0.6% | 18,276 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.4%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.2%) |
| [AS8200](https://asrank.caida.org/asns/8200) | Uplink LLC | 0.0% | 211 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 17,796 | -- |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 0.0% | 153 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 42 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 1,120 | -- |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | 0.0% | 7 | -- |
| [AS211160](https://asrank.caida.org/asns/211160) | Dalsvyaz Ltd. | 0.0% | 59 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 3,644 | DE | del02, del04, waw02 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 2,618 | RU | del02, del05, hel02, waw02 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 1,161 | DE, GB | del04 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 557 | DE | del02, del04 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 41 | DE | del04 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 27 | JP | del05 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 21 | JP | del05 |

### March 2025

The low crossing rate ($f_{\text{IXP}} = 7,464 / 74,278 = 10.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 10.0% of tests cross at least one IXP (7,464 / 74,278)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 16.5% | 0.16 | 18,274 |
| del04 | 10.6% | 0.11 | 16,562 |
| del05 | 2.8% | 0.03 | 3,527 |
| doh02 | 0.0% | 0.00 | 17 |
| hel02 | 25.3% | 0.25 | 9,792 |
| sof01 | 0.0% | 0.00 | 12,695 |
| sof02 | 0.0% | 0.00 | 12,375 |
| sxr138800 | 13.9% | 0.14 | 452 |
| tlv02 | 0.0% | 0.00 | 411 |
| waw02 | 30.1% | 0.30 | 173 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS50223](https://asrank.caida.org/asns/50223) | Alfa Telecom CJSC | **100.0%** | 4 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS132768](https://asrank.caida.org/asns/132768) | Five network Broadband Solution Pv. | **100.0%** | 3 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **89.3%** | 2,274 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (76.1%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (8.0%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (3.1%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (1.0%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.6%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.5%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **80.8%** | 151 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (54.3%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (26.5%) |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | **62.4%** | 93 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (31.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (21.5%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (9.7%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **61.5%** | 2,468 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (35.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (15.1%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (8.1%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (1.9%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.6%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.2%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | **59.0%** | 271 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (59.0%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **58.6%** | 174 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (58.0%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.6%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | **50.5%** | 111 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (30.6%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (19.8%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 46.4% | 746 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (43.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (2.4%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.1%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 44.3% | 2,083 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (42.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (1.5%) |
| [AS17557](https://asrank.caida.org/asns/17557) | Pakistan Telecommunication Company. | 42.9% | 7 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (42.9%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 41.8% | 287 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (41.8%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 38.5% | 52 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (23.1%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (15.4%) |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 34.1% | 440 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (34.1%) |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 28.4% | 250 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (28.4%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 21.5% | 991 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (21.5%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 16.6% | 1,327 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (16.6%) |
| [AS41007](https://asrank.caida.org/asns/41007) | CTC ASTANA LTD | 16.0% | 81 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (16.0%) |
| [AS55836](https://asrank.caida.org/asns/55836) | Reliance Jio Infocomm Limited | 11.4% | 35 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (11.4%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 10.5% | 238 | [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (10.1%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.4%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 8.2% | 11,621 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (8.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.1%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.0%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 7.8% | 166 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (7.8%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 4.1% | 3,607 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.7%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (0.4%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 0.9% | 20,305 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.1%) |
| [AS8200](https://asrank.caida.org/asns/8200) | Uplink LLC | 0.0% | 71 | -- |
| [AS9829](https://asrank.caida.org/asns/9829) | National Internet Backbone | 0.0% | 22 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 25,226 | -- |
| [AS17917](https://asrank.caida.org/asns/17917) | Quadrant Televentures Limited | 0.0% | 4 | -- |
| [AS23674](https://asrank.caida.org/asns/23674) | Nayatel (Pvt) Ltd | 0.0% | 1 | -- |
| [AS24560](https://asrank.caida.org/asns/24560) | Bharti Airtel Ltd., Telemedia Serv. | 0.0% | 8 | -- |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 0.0% | 184 | -- |
| [AS45609](https://asrank.caida.org/asns/45609) | Bharti Airtel Ltd. AS for GPRS Ser. | 0.0% | 6 | -- |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 205 | -- |
| [AS55824](https://asrank.caida.org/asns/55824) | NKN Core Network | 0.0% | 4 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 38 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 575 | -- |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 0.0% | 1 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 2 | -- |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | 0.0% | 1 | -- |
| [AS211160](https://asrank.caida.org/asns/211160) | Dalsvyaz Ltd. | 0.0% | 145 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 2,949 | DE | del02, sxr138800 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 2,609 | RU | del02, del05, hel02, waw02 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 1,396 | GB | del04 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 465 | DE | del02, del04 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 26 | JP | del05 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 19 | JP | del05 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 2 | RU | sxr138800 |

### April 2025

The low crossing rate ($f_{\text{IXP}} = 4,664 / 61,685 = 7.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 7.6% of tests cross at least one IXP (4,664 / 61,685)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 13.1% | 0.13 | 1,767 |
| del04 | 10.5% | 0.10 | 1,698 |
| del05 | 1.5% | 0.02 | 259 |
| doh02 | 0.0% | 0.00 | 41 |
| fra03 | 0.0% | 0.00 | 49 |
| fra04 | 0.0% | 0.00 | 60 |
| fra08 | 0.0% | 0.00 | 7 |
| fra54825 | 100.0% | 1.00 | 16 |
| hel02 | 28.9% | 0.29 | 5,736 |
| sof01 | 0.0% | 0.00 | 17,079 |
| sof02 | 0.0% | 0.00 | 16,739 |
| sxr138800 | 14.4% | 0.17 | 17,850 |
| tlv02 | 0.0% | 0.00 | 369 |
| waw02 | 0.0% | 0.00 | 15 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS55836](https://asrank.caida.org/asns/55836) | Reliance Jio Infocomm Limited | **100.0%** | 1 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | **100.0%** | 4 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **94.8%** | 1,003 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (77.3%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (16.6%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (1.0%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **91.6%** | 274 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (89.8%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (1.8%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | **91.3%** | 69 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (91.3%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **88.4%** | 86 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (82.6%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (5.8%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **87.0%** | 46 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (87.0%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | **79.1%** | 43 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (79.1%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **71.9%** | 1,436 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (62.3%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (6.7%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (2.4%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.7%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (0.4%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.1%), +1 more |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | **67.2%** | 192 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (65.6%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (1.6%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | **55.9%** | 876 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (55.9%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 46.3% | 147 | [W-IX](https://www.peeringdb.com/search?q=W-IX) (46.3%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (46.3%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 46.2% | 1,222 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (45.9%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.3%) |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 40.7% | 59 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (22.0%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (13.6%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (5.1%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 18.9% | 818 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (18.9%) |
| [AS8200](https://asrank.caida.org/asns/8200) | Uplink LLC | 18.2% | 11 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (18.2%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 14.3% | 7 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (14.3%) |
| [AS16276](https://asrank.caida.org/asns/16276) | OVH SAS | 12.1% | 132 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (12.1%) |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 7.5% | 53 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (7.5%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 6.9% | 6,974 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.2%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (5.0%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (1.8%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 2.4% | 11,451 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (2.4%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.0%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 0.1% | 1,612 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.1%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 33,972 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 129 | -- |
| [AS45609](https://asrank.caida.org/asns/45609) | Bharti Airtel Ltd. AS for GPRS Ser. | 0.0% | 1 | -- |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 82 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 637 | -- |
| [AS211160](https://asrank.caida.org/asns/211160) | Dalsvyaz Ltd. | 0.0% | 214 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 80 | -- |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 0.0% | 54 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 2,787 | DE | del02, fra54825, sxr138800 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 1,669 | RU | del02, del05, hel02, sxr138800 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 429 | RU | sxr138800 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 141 | GB | del04 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 65 | DE | del02, del04 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 1 | JP | del05 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 1 | JP | del05 |

### May 2025

The low crossing rate ($f_{\text{IXP}} = 4,520 / 68,037 = 6.6\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 6.6% of tests cross at least one IXP (4,520 / 68,037)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 1 |
| beg01 | 100.0% | 1.00 | 2 |
| del02 | 10.5% | 0.10 | 449 |
| del04 | 9.8% | 0.10 | 346 |
| del05 | 0.0% | 0.00 | 55 |
| doh02 | 0.0% | 0.00 | 72 |
| hel02 | 22.5% | 0.22 | 6,675 |
| sof01 | 0.0% | 0.00 | 19,799 |
| sof02 | 0.0% | 0.00 | 19,720 |
| sxr138800 | 15.2% | 0.17 | 19,380 |
| tlv02 | 0.0% | 0.00 | 1,527 |
| waw02 | 0.0% | 0.00 | 11 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **100.0%** | 168 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **100.0%** | 90 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **100.0%** | 47 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS51878](https://asrank.caida.org/asns/51878) | TOO "IK-Broker" | **100.0%** | 5 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | **100.0%** | 14 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | **100.0%** | 35 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **98.0%** | 1,175 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (90.7%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (7.3%) |
| [AS41007](https://asrank.caida.org/asns/41007) | CTC ASTANA LTD | **71.8%** | 71 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (71.8%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | **53.4%** | 1,203 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (53.3%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.2%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | **51.5%** | 646 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (51.5%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 44.2% | 52 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (44.2%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (38.5%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 43.5% | 1,091 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (40.1%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.5%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (1.0%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 31.0% | 1,751 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (31.0%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.2%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 29.4% | 17 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (29.4%) |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 28.0% | 75 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (28.0%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 22.9% | 1,098 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (22.9%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 19.3% | 254 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (19.3%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 5.5% | 6,283 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.0%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (4.9%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (0.5%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 2.8% | 36 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (2.8%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 2.0% | 13,043 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (2.0%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.0%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.6% | 359 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 39,884 | [BIX.BG: Main](https://www.peeringdb.com/search?q=BIX.BG%3A%20Main) (0.0%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 44 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 468 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 74 | -- |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 0.0% | 54 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 2,981 | DE | del02, sxr138800 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 1,503 | RU | hel02, sxr138800 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 345 | RU | sxr138800 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 31 | GB | del04 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 3 | DE | del04 |
| [BIX.BG: Main](https://www.peeringdb.com/search?q=BIX.BG%3A%20Main) | 2 | BG | beg01 |

### June 2025

The low crossing rate ($f_{\text{IXP}} = 2,376 / 48,567 = 4.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 4.9% of tests cross at least one IXP (2,376 / 48,567)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 1 |
| del02 | 7.1% | 0.07 | 156 |
| del04 | 11.4% | 0.11 | 132 |
| del05 | 0.0% | 0.00 | 23 |
| doh02 | 0.0% | 0.00 | 145 |
| hel02 | 17.7% | 0.18 | 3,780 |
| sof01 | 0.0% | 0.00 | 16,496 |
| sof02 | 0.0% | 0.00 | 16,622 |
| sxr138800 | 16.7% | 0.19 | 10,073 |
| tlv02 | 0.0% | 0.00 | 1,134 |
| waw02 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **100.0%** | 99 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **100.0%** | 380 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (87.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (12.4%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | **100.0%** | 3 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | **93.8%** | 16 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (93.8%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **63.6%** | 22 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (63.6%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **54.8%** | 641 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (53.4%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.2%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.2%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 43.9% | 522 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (43.9%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 39.0% | 710 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (39.0%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 32.3% | 1,065 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (32.3%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 22.7% | 22 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (22.7%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 7.1% | 14 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (7.1%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 6.5% | 6,683 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (6.5%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 5.9% | 3,557 | [W-IX](https://www.peeringdb.com/search?q=W-IX) (5.5%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.5%), [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (0.4%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 4.3% | 324 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (4.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 33,876 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 218 | -- |
| [AS41007](https://asrank.caida.org/asns/41007) | CTC ASTANA LTD | 0.0% | 7 | -- |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 36 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 207 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 126 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 11 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 14 | -- |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 0.0% | 14 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 1,685 | DE | del02, sxr138800 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 675 | RU | hel02, sxr138800 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 196 | RU | sxr138800 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 15 | GB | del04 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 1 | DE | del02 |

### July 2025

The low crossing rate ($f_{\text{IXP}} = 1,150 / 9,055 = 12.7\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 12.7% of tests cross at least one IXP (1,150 / 9,055)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 15.6% | 0.16 | 64 |
| del04 | 8.5% | 0.08 | 71 |
| del05 | 0.0% | 0.00 | 4 |
| doh02 | 0.0% | 0.00 | 2 |
| hel02 | 20.7% | 0.21 | 2,603 |
| sof01 | 0.0% | 0.00 | 842 |
| sof02 | 0.0% | 0.00 | 836 |
| sxr138800 | 13.5% | 0.16 | 4,401 |
| tlv02 | 0.0% | 0.00 | 232 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **100.0%** | 4 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (75.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (25.0%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | **100.0%** | 27 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (51.9%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (48.1%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (44.4%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | **100.0%** | 13 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (69.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (30.8%) |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | **100.0%** | 4 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **92.8%** | 483 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (58.8%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (34.0%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **52.3%** | 176 | [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) (42.6%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (9.7%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 45.5% | 244 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (25.0%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (20.5%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 10.9% | 2,796 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (10.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.9%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 9.9% | 1,286 | [W-IX](https://www.peeringdb.com/search?q=W-IX) (9.3%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.1%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 4.5% | 331 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.8%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (1.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.9%), [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) (0.3%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 0.5% | 814 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 2,166 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 76 | -- |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 0.0% | 264 | -- |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 40 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 167 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 76 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 16 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 69 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 433 | DE | del02, sxr138800 |
| [MSK-IX Moscow: MSK-IX peering network](https://www.peeringdb.com/search?q=MSK-IX%20Moscow%3A%20MSK-IX%20peering%20network) | 359 | RU | hel02 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 181 | RU | hel02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 171 | DE | del02, sxr138800 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 131 | RU | sxr138800 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 5 | NL | del04 |
| [NL-ix: Main](https://www.peeringdb.com/search?q=NL-ix%3A%20Main) | 1 | NL | del04 |

### August 2025

The low crossing rate ($f_{\text{IXP}} = 705 / 5,515 = 12.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 12.8% of tests cross at least one IXP (705 / 5,515)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 9.2% | 0.09 | 371 |
| del04 | 13.2% | 0.13 | 333 |
| del05 | 4.9% | 0.05 | 103 |
| doh02 | 0.0% | 0.00 | 1 |
| hel02 | 19.7% | 0.20 | 1,278 |
| sof01 | 0.0% | 0.00 | 24 |
| sof02 | 0.0% | 0.00 | 25 |
| sxr138800 | 11.2% | 0.12 | 3,299 |
| tlv02 | 0.0% | 0.00 | 77 |
| waw02 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | **100.0%** | 10 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (70.0%) |
| [AS51878](https://asrank.caida.org/asns/51878) | TOO "IK-Broker" | **100.0%** | 6 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | **100.0%** | 5 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | **100.0%** | 2 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **85.9%** | 192 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (80.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.2%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 44.3% | 264 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (37.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.7%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (2.3%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (1.5%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.4%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 43.2% | 229 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (41.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (1.3%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 29.4% | 17 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (29.4%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 24.0% | 459 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (22.9%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.4%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (0.4%), [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (0.2%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 9.1% | 77 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (5.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.9%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 8.1% | 295 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.8%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (2.4%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 6.3% | 111 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (6.3%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 5.9% | 17 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.9%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 5.0% | 1,793 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.0%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 4.9% | 1,170 | [W-IX](https://www.peeringdb.com/search?q=W-IX) (2.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.9%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (2.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 651 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 15 | -- |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 0.0% | 11 | -- |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 0.0% | 42 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 3 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 116 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 9 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 6 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 15 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 398 | DE | del02, sxr138800 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 257 | RU | del05, hel02, sxr138800 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 42 | RU | del02, sxr138800 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 27 | GB | del04 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 20 | DE, NL | del02, del04 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 2 | JP | del05 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 1 | RU | del05 |

### September 2025

The low crossing rate ($f_{\text{IXP}} = 885 / 10,692 = 8.3\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 8.3% of tests cross at least one IXP (885 / 10,692)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ccu45117 | 0.0% | 0.00 | 3 |
| del02 | 6.6% | 0.07 | 3,702 |
| del04 | 10.0% | 0.10 | 3,223 |
| del05 | 6.3% | 0.06 | 617 |
| del45117 | 0.0% | 0.00 | 154 |
| hel02 | 12.6% | 0.13 | 1,134 |
| lhe152605 | 10.3% | 0.10 | 1,189 |
| sof01 | 0.0% | 0.00 | 30 |
| sof02 | 0.0% | 0.00 | 33 |
| sxr138800 | 2.4% | 0.02 | 542 |
| tlv02 | 5.9% | 0.06 | 51 |
| waw02 | 0.0% | 0.00 | 14 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **74.1%** | 27 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (59.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (11.1%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (3.7%) |
| [AS51878](https://asrank.caida.org/asns/51878) | TOO "IK-Broker" | **61.5%** | 26 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (26.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (26.9%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (7.7%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 50.0% | 6 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (50.0%) |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 45.5% | 11 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (45.5%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 40.9% | 648 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (24.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (7.7%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (5.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.5%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.3%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.3%), +3 more |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 35.3% | 34 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (17.6%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (14.7%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (2.9%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 25.0% | 40 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (17.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.0%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (2.5%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 25.0% | 60 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (25.0%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 20.7% | 111 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (19.8%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.9%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 19.4% | 578 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (12.3%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (5.7%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (1.0%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.3%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 18.6% | 425 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (8.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (5.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.3%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (1.4%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.2%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 14.8% | 189 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (14.8%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 10.9% | 377 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (6.6%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (2.9%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.8%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.5%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 8.8% | 34 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (8.8%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 8.5% | 2,515 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (5.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.7%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (1.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.6%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.2%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 7.4% | 81 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (7.4%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 1.0% | 3,271 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.1%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.1%), [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) (0.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 2,154 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 18 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 87 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 235 | DE | del02, lhe152605, sxr138800, tlv02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 207 | GB | del04 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 205 | RU | del02, del05, hel02 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 130 | DE, NL | del02, del04 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 56 | SG | del05, lhe152605 |
| [Equinix Sydney](https://www.peeringdb.com/search?q=Equinix%20Sydney) | 48 | AU | del02 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 5 | RU | del02 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 2 | JP | del05 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 2 | JP | del05 |

### October 2025

The low crossing rate ($f_{\text{IXP}} = 1,122 / 8,521 = 13.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 13.2% of tests cross at least one IXP (1,122 / 8,521)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 3.6% | 0.04 | 83 |
| del04 | 2.7% | 0.03 | 74 |
| del05 | 0.0% | 0.00 | 26 |
| del45117 | 0.0% | 0.00 | 9 |
| doh02 | 0.0% | 0.00 | 4 |
| hel02 | 13.5% | 0.13 | 1,158 |
| hel396982 | 26.5% | 0.26 | 786 |
| lhe152605 | 12.8% | 0.13 | 5,881 |
| sof01 | 0.0% | 0.00 | 62 |
| sof02 | 0.0% | 0.00 | 53 |
| tgd01 | 0.0% | 0.00 | 1 |
| tlv02 | 0.0% | 0.00 | 173 |
| uln10076 | 0.0% | 0.00 | 208 |
| waw02 | 0.0% | 0.00 | 3 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | **100.0%** | 5 | [W-IX](https://www.peeringdb.com/search?q=W-IX) (100.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **95.7%** | 92 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (95.7%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **55.5%** | 577 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (47.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.9%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.2%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | **50.6%** | 81 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (50.6%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 34.7% | 1,665 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.1%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 19.7% | 345 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (19.7%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 0.7% | 3,077 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.0%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 0.5% | 218 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.5%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 0.3% | 301 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.3%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 60 | -- |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 0.0% | 1,402 | -- |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.0% | 294 | -- |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 0.0% | 16 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 90 | -- |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 0.0% | 9 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 17 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 104 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 78 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 1 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 14 | -- |
| [AS202527](https://asrank.caida.org/asns/202527) | AOREL TECHNOLOGY INVESTMENTS LLC | 0.0% | 10 | -- |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | 0.0% | 1 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 64 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 646 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 364 | RU | hel02, hel396982 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 110 | DE | del02, lhe152605 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 7 | RU | lhe152605 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 1 | DE | del04 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | del04 |

### November 2025

The low crossing rate ($f_{\text{IXP}} = 1,398 / 6,113 = 22.9\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 22.9% of tests cross at least one IXP (1,398 / 6,113)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 39.1% | 0.39 | 23 |
| del04 | 9.1% | 0.09 | 22 |
| del05 | 0.0% | 0.00 | 13 |
| hel02 | 14.0% | 0.14 | 121 |
| hel396982 | 27.1% | 0.27 | 2,023 |
| lhe152605 | 25.0% | 0.25 | 3,282 |
| lhr396982 | 0.0% | 0.00 | 3 |
| sof01 | 0.0% | 0.00 | 5 |
| sof02 | 0.0% | 0.00 | 5 |
| tlv02 | 0.0% | 0.00 | 133 |
| uln10076 | 0.0% | 0.00 | 474 |
| waw02 | 0.0% | 0.00 | 9 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | **100.0%** | 29 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (100.0%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | **66.7%** | 3 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (66.7%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **61.5%** | 923 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (54.3%), [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (3.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.0%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.4%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 37.4% | 1,033 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (36.6%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 23.2% | 750 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (20.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (1.6%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.7%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 16.7% | 12 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (16.7%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 10.3% | 2,105 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (9.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.9%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 5.9% | 17 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.9%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 5.2% | 327 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (4.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.9%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 4.4% | 45 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (4.4%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 35 | -- |
| [AS14061](https://asrank.caida.org/asns/14061) | DigitalOcean, LLC | 0.0% | 3 | -- |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.0% | 401 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 70 | -- |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 0.0% | 70 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 14 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 64 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 7 | -- |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 0.0% | 165 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 6 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 2 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 32 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 582 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 530 | RU | hel02, hel396982 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 215 | DE | del02, lhe152605 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 35 | RU | hel396982 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 17 | DE | lhe152605 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 14 | DE, DK | lhe152605 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 8 | RU | lhe152605 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 5 | FR | del02, del04 |

### December 2025

The low crossing rate ($f_{\text{IXP}} = 2,203 / 12,924 = 17.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 17.0% of tests cross at least one IXP (2,203 / 12,924)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ath03 | 0.0% | 0.00 | 1 |
| del02 | 60.8% | 0.61 | 102 |
| del04 | 27.0% | 0.27 | 111 |
| del05 | 4.3% | 0.04 | 23 |
| hel02 | 0.0% | 0.00 | 5 |
| hel396982 | 22.4% | 0.22 | 2,499 |
| lhe152605 | 17.0% | 0.17 | 9,111 |
| sof01 | 0.0% | 0.00 | 5 |
| sof02 | 0.0% | 0.00 | 1 |
| tlv02 | 0.0% | 0.00 | 122 |
| uln10076 | 0.1% | 0.00 | 923 |
| waw02 | 14.3% | 0.14 | 21 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | **56.1%** | 1,074 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (51.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.5%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.4%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.1%), [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) (0.1%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | **55.8%** | 138 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (44.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (11.6%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 41.7% | 60 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (41.7%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 31.6% | 2,934 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (31.2%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.4%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 30.8% | 52 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (28.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.9%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 28.5% | 390 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (14.9%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (13.3%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.3%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 11.1% | 36 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (11.1%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 8.5% | 4,279 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (7.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 7.9% | 101 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (6.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 2.9% | 2,079 | [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (2.5%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.4%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 1.6% | 489 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.6%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.3% | 716 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.3%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 65 | -- |
| [AS25548](https://asrank.caida.org/asns/25548) | SCS-Telecom Ltd. | 0.0% | 4 | -- |
| [AS28890](https://asrank.caida.org/asns/28890) | INSYS LLC | 0.0% | 3 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 108 | -- |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 0.0% | 10 | -- |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 0.0% | 4 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 9 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 72 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 131 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 34 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 42 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 18 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 76 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 1,291 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 563 | RU | hel396982, waw02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 140 | DE | del02, lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 132 | DE | lhe152605 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 52 | FR | del02, del04 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 12 | GB | del04 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 11 | DE, DK, NL | del04, lhe152605 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 1 | JP | del05 |
| [GNM-IX](https://www.peeringdb.com/search?q=GNM-IX) | 1 | RU | uln10076 |

### January 2026

The low crossing rate ($f_{\text{IXP}} = 2,011 / 12,392 = 16.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 16.2% of tests cross at least one IXP (2,011 / 12,392)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 29.3% | 0.29 | 256 |
| del04 | 11.6% | 0.12 | 258 |
| del05 | 1.4% | 0.01 | 72 |
| hel02 | 0.0% | 0.00 | 21 |
| hel396982 | 16.3% | 0.16 | 2,815 |
| lhe152605 | 18.3% | 0.18 | 7,886 |
| oma396982 | 0.0% | 0.00 | 97 |
| tlv02 | 0.0% | 0.00 | 163 |
| uln10076 | 0.3% | 0.00 | 770 |
| waw02 | 3.7% | 0.04 | 54 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | **70.5%** | 234 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (56.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (14.1%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 46.8% | 1,090 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (42.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.3%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.7%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.5%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 34.5% | 55 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (34.5%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 27.2% | 2,613 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (26.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.7%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.1%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 18.7% | 401 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (8.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (7.7%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (2.7%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 15.2% | 453 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (15.0%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 11.1% | 1,956 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (9.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.3%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.5%), [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) (0.1%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 7.0% | 57 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (7.0%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 5.8% | 103 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.8%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 5.7% | 4,093 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (4.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.1%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.3%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 102 | -- |
| [AS12668](https://asrank.caida.org/asns/12668) | LLC "KomTehCentr" | 0.0% | 4 | -- |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 0.0% | 24 | -- |
| [AS25548](https://asrank.caida.org/asns/25548) | SCS-Telecom Ltd. | 0.0% | 5 | -- |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.0% | 735 | -- |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 0.0% | 43 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 67 | -- |
| [AS41704](https://asrank.caida.org/asns/41704) | OJSC Ufanet | 0.0% | 1 | -- |
| [AS58172](https://asrank.caida.org/asns/58172) | TOO Open WiFi Corporation | 0.0% | 16 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 41 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 123 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 26 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 20 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 114 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 16 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 907 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 654 | RU | hel396982, lhe152605, waw02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 237 | DE | del02, lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 179 | DE | lhe152605 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 17 | GB | del04 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 13 | DE | del04 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 2 | JP | uln10076 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 1 | JP | del05 |
| [DE-CIX Marseille](https://www.peeringdb.com/search?q=DE-CIX%20Marseille) | 1 | FR | del02 |

### February 2026

The low crossing rate ($f_{\text{IXP}} = 2,554 / 14,180 = 18.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 18.0% of tests cross at least one IXP (2,554 / 14,180)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 54.5% | 0.55 | 132 |
| del04 | 11.8% | 0.12 | 127 |
| del05 | 0.0% | 0.00 | 36 |
| doh02 | 0.0% | 0.00 | 6 |
| hel02 | 0.0% | 0.00 | 20 |
| hel396982 | 9.0% | 0.09 | 3,015 |
| lhe152605 | 22.1% | 0.22 | 9,831 |
| tlv02 | 0.0% | 0.00 | 168 |
| uln10076 | 3.5% | 0.03 | 778 |
| waw02 | 3.0% | 0.03 | 67 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | **55.6%** | 585 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (55.0%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.5%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 49.3% | 71 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (49.3%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 35.5% | 2,752 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (35.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 32.8% | 131 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (29.0%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (3.8%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 28.6% | 56 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (26.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.8%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 26.5% | 1,350 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (22.0%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.7%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.5%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 22.9% | 231 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (22.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 22.6% | 2,509 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (16.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.5%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.7%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (1.1%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 20.3% | 454 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (17.0%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.3%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 13.0% | 23 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (13.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 2.6% | 38 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.6%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 1.8% | 4,523 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.3%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.2%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.4% | 822 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.2%), [PITER-IX Frankfurt](https://www.peeringdb.com/search?q=PITER-IX%20Frankfurt) (0.1%), [NetIX](https://www.peeringdb.com/search?q=NetIX) (0.1%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 81 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 80 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 30 | -- |
| [AS58172](https://asrank.caida.org/asns/58172) | TOO Open WiFi Corporation | 0.0% | 5 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 29 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 160 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 19 | -- |
| [AS201179](https://asrank.caida.org/asns/201179) | Vaudevile s.r.o. | 0.0% | 2 | -- |
| [AS202527](https://asrank.caida.org/asns/202527) | AOREL TECHNOLOGY INVESTMENTS LLC | 0.0% | 4 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 65 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 38 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 55 | -- |
| [AS210273](https://asrank.caida.org/asns/210273) | WORLD HOSTING FARM LIMITED | 0.0% | 2 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 65 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 1,101 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 710 | RU | hel396982, lhe152605, waw02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 520 | DE | del02, lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 180 | DE | lhe152605 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 27 | JP | uln10076 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 8 | DE | del04 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 7 | GB | del04 |
| [NetIX](https://www.peeringdb.com/search?q=NetIX) | 1 | BG | del02 |
| [PITER-IX Frankfurt](https://www.peeringdb.com/search?q=PITER-IX%20Frankfurt) | 1 | DE | del02 |

### March 2026

The low crossing rate ($f_{\text{IXP}} = 1,873 / 10,888 = 17.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 17.2% of tests cross at least one IXP (1,873 / 10,888)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 47.6% | 0.48 | 21 |
| del04 | 20.7% | 0.21 | 29 |
| del05 | 0.0% | 0.00 | 10 |
| hel02 | 0.0% | 0.00 | 18 |
| hel396982 | 7.2% | 0.07 | 2,227 |
| lhe152605 | 21.4% | 0.21 | 7,902 |
| tlv02 | 0.0% | 0.00 | 93 |
| uln10076 | 0.4% | 0.00 | 562 |
| waw02 | 0.0% | 0.00 | 26 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | **100.0%** | 6 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (83.3%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (16.7%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | **85.7%** | 7 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (85.7%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **62.5%** | 32 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (56.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (6.2%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | **54.7%** | 201 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (32.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (22.4%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 42.1% | 2,152 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (42.0%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.1%) |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 27.3% | 22 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (27.3%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 23.0% | 152 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (19.7%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.3%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 21.9% | 64 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (21.9%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 21.3% | 573 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (21.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 17.8% | 1,552 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (12.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.8%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (0.2%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.1%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 16.3% | 1,511 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (10.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.8%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.5%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.1%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 14.6% | 130 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (14.6%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 3.2% | 3,293 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (3.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.4% | 821 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 22 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 38 | -- |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | 0.0% | 49 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 8 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 7 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 176 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 12 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 2 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 3 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 55 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 1,030 | SG | lhe152605 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 349 | DE | del02, lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 308 | DE | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 180 | RU | hel396982, lhe152605 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 6 | GB | del04 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 2 | JP | uln10076 |

### April 2026

The low crossing rate ($f_{\text{IXP}} = 1,742 / 11,602 = 15.0\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 15.0% of tests cross at least one IXP (1,742 / 11,602)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 32.1% | 0.32 | 28 |
| del04 | 7.7% | 0.08 | 13 |
| del05 | 0.0% | 0.00 | 1 |
| hel02 | 0.0% | 0.00 | 3 |
| hel396982 | 5.5% | 0.05 | 2,201 |
| lhe152605 | 18.3% | 0.18 | 8,707 |
| tlv02 | 0.0% | 0.00 | 39 |
| uln10076 | 3.3% | 0.03 | 606 |
| waw02 | 0.0% | 0.00 | 4 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **100.0%** | 30 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (96.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.3%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **100.0%** | 3 | [KAZ-GOV-IX Aqtobe](https://www.peeringdb.com/search?q=KAZ-GOV-IX%20Aqtobe) (100.0%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 49.3% | 75 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (49.3%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | 47.4% | 19 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (47.4%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 40.9% | 274 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (36.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.7%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 39.3% | 1,830 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (39.2%), [W-IX](https://www.peeringdb.com/search?q=W-IX) (0.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 25.9% | 116 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (25.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 18.7% | 2,451 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (10.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (6.6%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.0%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 14.3% | 554 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (14.3%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 12.9% | 1,400 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (8.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.8%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.2%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.6%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 2.3% | 3,509 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.2%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 0.8% | 118 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.8%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.1% | 867 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 19 | -- |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 0.0% | 70 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 14 | -- |
| [AS41124](https://asrank.caida.org/asns/41124) | BTcom Infocommunications Ltd. | 0.0% | 2 | -- |
| [AS47237](https://asrank.caida.org/asns/47237) | NUR Telecom LLC | 0.0% | 3 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 12 | -- |
| [AS59443](https://asrank.caida.org/asns/59443) | Baynur and P Ltd. | 0.0% | 8 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 147 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 17 | -- |
| [AS207333](https://asrank.caida.org/asns/207333) | LLP "Kompaniya Hoster.KZ" | 0.0% | 5 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 8 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 10 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 12 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 29 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 856 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 377 | RU | hel396982, lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 298 | DE | lhe152605 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 187 | DE | del02, lhe152605 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 20 | JP | uln10076 |
| [KAZ-GOV-IX Aqtobe](https://www.peeringdb.com/search?q=KAZ-GOV-IX%20Aqtobe) | 3 | KZ | hel396982 |
| [W-IX](https://www.peeringdb.com/search?q=W-IX) | 1 | RU | lhe152605 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 1 | DE | del04 |

### May 2026

The low crossing rate ($f_{\text{IXP}} = 1,421 / 8,466 = 16.8\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 16.8% of tests cross at least one IXP (1,421 / 8,466)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 63.4% | 0.63 | 41 |
| del04 | 26.7% | 0.27 | 30 |
| del05 | 18.2% | 0.18 | 11 |
| hel02 | 0.0% | 0.00 | 9 |
| hel396982 | 6.4% | 0.06 | 1,457 |
| lhe152605 | 19.2% | 0.19 | 6,398 |
| tlv02 | 0.0% | 0.00 | 67 |
| uln10076 | 14.7% | 0.15 | 443 |
| waw02 | 10.0% | 0.10 | 10 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | **62.5%** | 88 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (62.5%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **55.3%** | 38 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (28.9%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (26.3%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | **51.6%** | 31 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (51.6%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | **50.1%** | 1,041 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (50.1%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 46.4% | 220 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (33.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (12.7%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 22.2% | 27 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (22.2%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 19.2% | 214 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (19.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 18.6% | 1,848 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (10.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.5%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (3.4%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.4%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.1%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 17.0% | 863 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (9.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.9%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (1.3%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.0%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 8.3% | 361 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (7.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.3%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.3%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.3%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.3%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 5.1% | 2,650 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (2.5%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.2%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 4.8% | 42 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (4.8%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 1.5% | 66 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (1.5%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 20 | -- |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.0% | 530 | -- |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 0.0% | 170 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 21 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 121 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 16 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 22 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 28 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 49 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 669 | SG | lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 282 | DE | lhe152605 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 237 | DE | del02, lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 157 | RU | hel396982, lhe152605, waw02 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 66 | JP | del05, uln10076 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 9 | DE | del04, lhe152605 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 1 | JP | del05 |

### June 2026

The low crossing rate ($f_{\text{IXP}} = 674 / 4,461 = 15.1\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 15.1% of tests cross at least one IXP (674 / 4,461)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| doh02 | 0.0% | 0.00 | 4 |
| hel02 | 0.0% | 0.00 | 6 |
| hel396982 | 8.6% | 0.09 | 1,216 |
| lhe152605 | 18.2% | 0.18 | 2,792 |
| tlv02 | 0.0% | 0.00 | 85 |
| uln10076 | 16.8% | 0.17 | 358 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | **56.1%** | 82 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (56.1%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | **53.3%** | 15 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (53.3%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 45.7% | 304 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (45.7%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 30.6% | 36 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (30.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 27.9% | 931 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (12.0%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (10.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.9%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.1%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.5%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 23.3% | 30 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (23.3%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 22.9% | 497 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (18.5%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (2.0%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (1.6%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 12.5% | 16 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (12.5%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 9.7% | 103 | [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (5.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.9%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 4.8% | 1,466 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (3.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 1.9% | 315 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.9%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 1.0% | 100 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.0%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 0.0% | 357 | -- |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 0.0% | 157 | -- |
| [AS200218](https://asrank.caida.org/asns/200218) | Tvoy Novy Telecom LLP | 0.0% | 2 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 36 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 5 | -- |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 0.0% | 9 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 237 | SG | lhe152605 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 201 | RU | hel396982, lhe152605 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 135 | DE | lhe152605 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 52 | JP | uln10076 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 41 | DE | lhe152605 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 8 | JP | uln10076 |

### July 2026

The low crossing rate ($f_{\text{IXP}} = 804 / 3,074 = 26.2\%$) means most school traffic does not pass through a recognised IXP. This is not by itself a performance finding: it is equally consistent with traffic being exchanged over private interconnects, with limited local peering, or with gaps in IXP prefix coverage in the dataset.

**Overall:** 26.2% of tests cross at least one IXP (804 / 3,074)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| hel03 | 5.6% | 0.06 | 89 |
| hel396982 | 6.7% | 0.07 | 525 |
| lhe152605 | 19.2% | 0.19 | 1,779 |
| lyp138910 | 85.8% | 0.86 | 466 |
| tlv03 | 0.0% | 0.00 | 40 |
| uln10076 | 13.1% | 0.13 | 175 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | **66.7%** | 6 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (66.7%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | **55.2%** | 96 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (55.2%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 49.6% | 125 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (28.0%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (17.6%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (3.2%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (0.8%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 46.7% | 345 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (46.7%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 38.1% | 291 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (38.1%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 33.0% | 457 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (21.4%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (5.5%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.9%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (2.2%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 29.3% | 338 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (10.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (8.6%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (3.6%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (3.3%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (3.3%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 16.0% | 800 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (8.4%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (7.4%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.2%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 13.8% | 65 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (13.8%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 5.4% | 372 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.4%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 5.0% | 119 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.0%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 0.0% | 1 | -- |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 0.0% | 12 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 31 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 10 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 375 | DE | lhe152605, lyp138910 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 289 | SG | lhe152605, lyp138910 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 66 | RU | hel03, hel396982, lhe152605, lyp138910 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 51 | DE | lhe152605, lyp138910 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 12 | JP | uln10076 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 11 | JP | uln10076 |

### August 2026

With a crossing rate of $f_{\text{IXP}} = 2,566 / 8,002 = 32.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 32.1% of tests cross at least one IXP (2,566 / 8,002)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| del02 | 0.0% | 0.00 | 1 |
| del04 | 50.0% | 0.50 | 2 |
| doh03 | 0.0% | 0.00 | 3 |
| hel03 | 0.0% | 0.00 | 44 |
| hel396982 | 5.2% | 0.05 | 1,779 |
| lhe152605 | 22.7% | 0.23 | 3,294 |
| lyp138910 | 82.4% | 0.82 | 1,891 |
| sxr138800 | 24.9% | 0.25 | 510 |
| tlv03 | 0.0% | 0.00 | 199 |
| uln10076 | 14.7% | 0.15 | 258 |
| waw03 | 0.0% | 0.00 | 21 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | **100.0%** | 1 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **94.6%** | 37 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (94.6%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | **80.7%** | 342 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (80.7%) |
| [AS58289](https://asrank.caida.org/asns/58289) | LTD Luis+Povoljie | **80.0%** | 5 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (80.0%) |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | **70.8%** | 24 | [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (37.5%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (33.3%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | **67.0%** | 200 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (67.0%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | **66.7%** | 6 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (66.7%) |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 50.0% | 40 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (50.0%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 47.4% | 76 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (43.4%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (3.9%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 43.0% | 428 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (38.1%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (4.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.2%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 42.6% | 129 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (42.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 37.0% | 1,212 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (27.6%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (8.4%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (1.0%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 33.6% | 986 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (33.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.1%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 30.2% | 235 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (29.8%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.4%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 30.2% | 766 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (16.1%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (11.7%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (1.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.3%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 24.3% | 2,654 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (19.6%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (4.3%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.3%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 24.1% | 58 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (24.1%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | 20.7% | 29 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (20.7%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 8.7% | 424 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (8.7%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 6.3% | 158 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.1%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (1.3%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 5.9% | 118 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (5.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%) |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 3.2% | 31 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.2%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | 0.0% | 15 | -- |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 0.0% | 4 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 4 | -- |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 0.0% | 18 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1,747 | DE | lhe152605, lyp138910, sxr138800 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 543 | SG | lhe152605, lyp138910 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 206 | RU | hel396982, lhe152605, lyp138910, sxr138800 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 29 | JP | uln10076 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 22 | NL | sxr138800 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 9 | NL | sxr138800 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 9 | JP | uln10076 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | del04 |

### September 2026

With a crossing rate of $f_{\text{IXP}} = 3,241 / 9,338 = 34.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 34.7% of tests cross at least one IXP (3,241 / 9,338)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| doh03 | 0.0% | 0.00 | 130 |
| hel03 | 1.4% | 0.01 | 70 |
| hel396982 | 6.0% | 0.06 | 3,022 |
| lhe152605 | 52.5% | 0.53 | 379 |
| lyp138910 | 81.9% | 0.82 | 160 |
| sxr138800 | 55.2% | 0.55 | 4,898 |
| tlv03 | 0.0% | 0.00 | 193 |
| uln10076 | 5.9% | 0.06 | 374 |
| waw03 | 0.0% | 0.00 | 112 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **100.0%** | 29 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS58172](https://asrank.caida.org/asns/58172) | TOO Open WiFi Corporation | **100.0%** | 3 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | **100.0%** | 10 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **97.7%** | 44 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (97.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **81.3%** | 1,319 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (65.1%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (15.1%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.8%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (0.4%) |
| [AS58289](https://asrank.caida.org/asns/58289) | LTD Luis+Povoljie | **81.2%** | 16 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (81.2%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **69.9%** | 73 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (45.2%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (23.3%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (1.4%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | **57.7%** | 470 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (57.7%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | **57.6%** | 229 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (57.6%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 50.0% | 12 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (50.0%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 42.2% | 320 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (42.2%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 34.3% | 67 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (34.3%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 28.0% | 25 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (28.0%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 27.2% | 595 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (24.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.0%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 26.4% | 148 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (22.3%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (3.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 26.0% | 3,116 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (25.2%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (0.4%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.4%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (0.1%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 25.2% | 1,435 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (13.8%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (5.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (3.9%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (1.6%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 20.5% | 156 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (18.6%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (1.9%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 14.0% | 57 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (14.0%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | 10.7% | 28 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (10.7%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 2.7% | 987 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.7%) |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | 2.4% | 42 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.4%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 1.8% | 110 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.8%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 0.0% | 28 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 2 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 2 | -- |
| [AS202527](https://asrank.caida.org/asns/202527) | AOREL TECHNOLOGY INVESTMENTS LLC | 0.0% | 4 | -- |
| [AS208077](https://asrank.caida.org/asns/208077) | COMPASTELECOM LLP | 0.0% | 3 | -- |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | 0.0% | 8 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2,484 | DE, KZ | lhe152605, lyp138910, sxr138800 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 408 | RU | hel03, hel396982, lhe152605, sxr138800 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 200 | DE, NL | sxr138800 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 78 | NL | sxr138800 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 49 | SG | lhe152605, lyp138910 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 22 | JP | uln10076 |

### October 2026

With a crossing rate of $f_{\text{IXP}} = 3,291 / 8,811 = 37.4\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 37.4% of tests cross at least one IXP (3,291 / 8,811)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| doh03 | 23.9% | 0.24 | 155 |
| fra396982 | 0.0% | 0.00 | 1 |
| hel03 | 5.9% | 0.06 | 51 |
| hel396982 | 7.2% | 0.07 | 2,785 |
| lhe152605 | 48.1% | 0.48 | 385 |
| lyp138910 | 81.4% | 0.81 | 97 |
| lyp150697 | 90.8% | 0.91 | 76 |
| sxr138800 | 56.7% | 0.57 | 4,460 |
| tlv03 | 36.9% | 0.37 | 447 |
| uln10076 | 5.2% | 0.05 | 324 |
| waw03 | 13.3% | 0.13 | 30 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS58172](https://asrank.caida.org/asns/58172) | TOO Open WiFi Corporation | **100.0%** | 2 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **95.0%** | 60 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (95.0%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **94.2%** | 69 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (94.2%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | **84.6%** | 26 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (84.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **78.0%** | 1,097 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (65.2%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (11.8%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (1.6%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (1.1%) |
| [AS58289](https://asrank.caida.org/asns/58289) | LTD Luis+Povoljie | **70.0%** | 10 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (70.0%) |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | **66.7%** | 15 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (60.0%), [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) (6.7%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | **63.3%** | 49 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (63.3%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 41.7% | 230 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (41.7%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 40.1% | 661 | [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (22.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (17.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | 38.1% | 194 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (21.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (17.0%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 36.4% | 2,856 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (36.1%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.2%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.0%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | 33.3% | 60 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (33.3%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 32.5% | 314 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (32.5%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | 27.1% | 177 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (15.8%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (8.5%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (1.7%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.6%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (0.6%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 24.9% | 1,147 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (21.1%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (2.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.3%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.2%) |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 20.0% | 10 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (20.0%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 19.4% | 1,345 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (12.7%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (3.2%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.9%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (1.6%), [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) (0.3%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 18.2% | 11 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (18.2%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 17.9% | 56 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (17.9%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 13.9% | 101 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (6.9%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (6.9%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 13.5% | 37 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (8.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.7%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (2.7%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | 10.5% | 19 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (10.5%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 6.3% | 126 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (5.6%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%) |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | 5.5% | 128 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (4.7%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%) |
| [AS16276](https://asrank.caida.org/asns/16276) | OVH SAS | 0.0% | 1 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 8 | -- |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2,385 | DE, KZ | lhe152605, lyp138910, lyp150697, sxr138800 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 553 | KZ, RU | doh03, hel03, hel396982, lhe152605, sxr138800, tlv03, waw03 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 177 | DE | sxr138800 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 137 | GB | sxr138800 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 41 | SG | lhe152605, lyp138910, lyp150697 |
| [JPNAP Tokyo: Peering](https://www.peeringdb.com/search?q=JPNAP%20Tokyo%3A%20Peering) | 13 | JP | uln10076 |
| [BBIX Tokyo](https://www.peeringdb.com/search?q=BBIX%20Tokyo) | 4 | JP | uln10076 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 3 | NL | hel396982 |

### November 2026

With a crossing rate of $f_{\text{IXP}} = 2,878 / 9,092 = 31.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 31.7% of tests cross at least one IXP (2,878 / 9,092)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| arn04 | 0.0% | 0.00 | 1 |
| dfw02 | 0.0% | 0.00 | 1 |
| dfw08 | 0.0% | 0.00 | 2 |
| dfw15830 | 0.0% | 0.00 | 2 |
| dfw396982 | 0.0% | 0.00 | 1 |
| doh03 | 0.0% | 0.00 | 10 |
| fra03 | 0.0% | 0.00 | 1 |
| fra04 | 0.0% | 0.00 | 2 |
| hel03 | 20.0% | 0.20 | 75 |
| hel396982 | 0.7% | 0.01 | 2,850 |
| lax04 | 0.0% | 0.00 | 2 |
| lax06 | 0.0% | 0.00 | 4 |
| lhe152605 | 42.0% | 0.42 | 410 |
| lyp138910 | 52.1% | 0.52 | 119 |
| lyp150697 | 45.9% | 0.46 | 122 |
| sxr138800 | 51.8% | 0.54 | 4,927 |
| tlv03 | 0.0% | 0.00 | 225 |
| uln10076 | 0.0% | 0.00 | 303 |
| waw03 | 0.0% | 0.00 | 35 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS41419](https://asrank.caida.org/asns/41419) | KazRENA | **100.0%** | 4 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS58289](https://asrank.caida.org/asns/58289) | LTD Luis+Povoljie | **100.0%** | 13 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (100.0%) |
| [AS8393](https://asrank.caida.org/asns/8393) | "ASTEL" JSC | **93.8%** | 81 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (93.8%) |
| [AS39824](https://asrank.caida.org/asns/39824) | JSC Alma Telecommunications | **92.2%** | 51 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (92.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **89.4%** | 1,369 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (74.4%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (15.0%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (7.9%) |
| [AS200590](https://asrank.caida.org/asns/200590) | NLS Kazakhstan LLC | **84.4%** | 314 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (84.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS212999](https://asrank.caida.org/asns/212999) | TOO Kainar-Media | **83.3%** | 36 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (83.3%) |
| [AS214830](https://asrank.caida.org/asns/214830) | TOO Zebra Telecom | **71.0%** | 31 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (67.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (3.2%) |
| [AS208946](https://asrank.caida.org/asns/208946) | Sirius-2014 LLC | **60.0%** | 5 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (60.0%) |
| [AS48503](https://asrank.caida.org/asns/48503) | Tele2 Sverige AB | **57.4%** | 197 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (41.1%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (12.2%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (2.5%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (2.0%), [Netnod Stockholm GREEN -- MTU1500](https://www.peeringdb.com/search?q=Netnod%20Stockholm%20GREEN%20--%20MTU1500) (1.0%) |
| [AS29555](https://asrank.caida.org/asns/29555) | Mobile Telecom-Service LLP | **56.4%** | 78 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (56.4%) |
| [AS35566](https://asrank.caida.org/asns/35566) | Kar-Tel LLC | 40.7% | 27 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (33.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (7.4%) |
| [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | 37.4% | 123 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (26.0%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (10.6%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (1.6%) |
| [AS211028](https://asrank.caida.org/asns/211028) | Spetsavtomatikaservice LLP | 30.9% | 55 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (27.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (3.6%) |
| [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | 26.5% | 343 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (26.5%) |
| [AS60757](https://asrank.caida.org/asns/60757) | Optinet LTD | 23.0% | 61 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (23.0%) |
| [AS29355](https://asrank.caida.org/asns/29355) | Kcell JSC | 22.8% | 694 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (14.8%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (3.5%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (2.4%), [Netnod Helsinki BLUE -- MTU9K](https://www.peeringdb.com/search?q=Netnod%20Helsinki%20BLUE%20--%20MTU9K) (1.6%), [Netnod Stockholm GREEN -- MTU1500](https://www.peeringdb.com/search?q=Netnod%20Stockholm%20GREEN%20--%20MTU1500) (0.4%) |
| [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | 22.6% | 93 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (9.7%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (7.5%), [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (4.3%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (1.1%) |
| [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | 16.9% | 2,891 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (16.6%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.3%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.0%) |
| [AS51997](https://asrank.caida.org/asns/51997) | LLP Asket | 12.7% | 71 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (12.7%) |
| [AS35104](https://asrank.caida.org/asns/35104) | JSC Kaztranscom | 11.2% | 374 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (10.4%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.8%) |
| [AS206026](https://asrank.caida.org/asns/206026) | Kar-Tel LLC | 9.2% | 1,103 | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (6.4%), [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (1.8%), [NL-ix](https://www.peeringdb.com/search?q=NL-ix) (0.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.7%), [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (0.1%) |
| [AS43873](https://asrank.caida.org/asns/43873) | AB GROUP LLC | 4.3% | 23 | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) (4.3%) |
| [AS208448](https://asrank.caida.org/asns/208448) | TTK LLP | 4.3% | 23 | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (4.3%) |
| [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | 3.7% | 975 | [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) (3.7%) |
| [AS16276](https://asrank.caida.org/asns/16276) | OVH SAS | 0.0% | 3 | -- |
| [AS57013](https://asrank.caida.org/asns/57013) | Eurasia Star Ltd. | 0.0% | 35 | -- |
| [AS202293](https://asrank.caida.org/asns/202293) | D-Cloud LLC | 0.0% | 14 | -- |
| [AS214200](https://asrank.caida.org/asns/214200) | FastLine LLP | 0.0% | 5 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2,350 | DE | lhe152605, lyp138910, lyp150697, sxr138800 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 294 | GB | sxr138800 |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 268 | KZ, RU | lhe152605, sxr138800 |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 28 | DE | sxr138800 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 22 | NL | hel03, hel396982 |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 21 | SG | lhe152605, lyp138910, lyp150697 |
| [Netnod Helsinki BLUE -- MTU9K](https://www.peeringdb.com/search?q=Netnod%20Helsinki%20BLUE%20--%20MTU9K) | 11 | FI | hel03, hel396982 |
| [Netnod Stockholm GREEN -- MTU1500](https://www.peeringdb.com/search?q=Netnod%20Stockholm%20GREEN%20--%20MTU1500) | 5 | SE | hel03, hel396982, sxr138800 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **RU** is the most common transit country (36.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 36.3% | 6,928 |
| SG | 21.2% | 4,048 |
| HK | 20.5% | 3,911 |
| DE | 17.2% | 3,284 |
| FR | 10.6% | 2,026 |
| CN | 2.6% | 489 |
| GB | 1.8% | 339 |
| SE | 1.3% | 254 |
| US | 0.4% | 85 |
| BG | 0.4% | 83 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 58.3% **DOMINANT** | 11,121 |
| SG | 20.8% | 3,967 |
| RU | 17.4% | 3,326 |
| GB | 14.8% | 2,823 |
| SE | 13.5% | 2,582 |
| NL | 0.7% | 133 |
| BG | 0.7% | 131 |
| HK | 0.1% | 26 |
| EU | 0.1% | 14 |

### February 2025

By IP geolocation, **RU** is the most common transit country (31.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 31.0% | 19,338 |
| SG | 24.8% | 15,448 |
| HK | 22.4% | 13,934 |
| DE | 14.8% | 9,195 |
| FR | 9.3% | 5,799 |
| GB | 4.0% | 2,492 |
| CN | 2.5% | 1,532 |
| SE | 2.0% | 1,231 |
| BG | 0.8% | 528 |
| US | 0.5% | 291 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 60.7% **DOMINANT** | 37,810 |
| SG | 20.5% | 12,766 |
| RU | 14.5% | 9,045 |
| GB | 14.2% | 8,880 |
| SE | 14.2% | 8,857 |
| NL | 0.4% | 271 |
| BG | 0.1% | 41 |
| HK | 0.0% | 17 |
| UZ | 0.0% | 14 |
| EU | 0.0% | 13 |

### March 2025

By IP geolocation, **RU** is the most common transit country (28.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 28.2% | 20,918 |
| SG | 23.9% | 17,732 |
| HK | 19.9% | 14,788 |
| DE | 14.4% | 10,670 |
| FR | 13.8% | 10,249 |
| GB | 7.6% | 5,670 |
| IT | 2.2% | 1,648 |
| AT | 1.5% | 1,144 |
| SE | 1.1% | 796 |
| CN | 0.7% | 486 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 64.5% **DOMINANT** | 47,937 |
| SG | 22.3% | 16,540 |
| SE | 16.7% | 12,387 |
| GB | 16.0% | 11,904 |
| RU | 12.4% | 9,227 |
| NL | 0.1% | 49 |
| HK | 0.0% | 15 |
| PK | 0.0% | 5 |

### April 2025

By IP geolocation, **RU** is the most common transit country (25.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 25.0% | 15,421 |
| FR | 15.9% | 9,809 |
| HK | 15.7% | 9,680 |
| AL | 14.7% | 9,078 |
| SG | 12.1% | 7,483 |
| GB | 8.1% | 4,979 |
| DE | 7.5% | 4,617 |
| CN | 7.5% | 4,603 |
| IT | 2.3% | 1,425 |
| AT | 1.9% | 1,174 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 78.9% **DOMINANT** | 48,663 |
| SE | 27.2% | 16,783 |
| GB | 13.2% | 8,113 |
| RU | 9.4% | 5,783 |
| SG | 2.7% | 1,696 |
| EU | 0.1% | 49 |
| NL | 0.1% | 40 |
| FR | 0.0% | 23 |
| HK | 0.0% | 6 |

### May 2025

By IP geolocation, **AL** is the most common transit country (25.4% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| AL | 25.4% | 17,306 |
| RU | 22.4% | 15,261 |
| HK | 14.7% | 10,025 |
| FR | 13.9% | 9,473 |
| CN | 11.9% | 8,097 |
| SG | 8.3% | 5,668 |
| DE | 7.8% | 5,337 |
| GB | 7.2% | 4,915 |
| IT | 1.9% | 1,274 |
| CH | 1.4% | 919 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 85.0% **DOMINANT** | 57,825 |
| SE | 29.0% | 19,725 |
| GB | 10.6% | 7,203 |
| RU | 7.4% | 5,061 |
| NL | 1.4% | 957 |
| SG | 0.5% | 346 |
| HK | 0.0% | 2 |

### June 2025

By IP geolocation, **RU** is the most common transit country (13.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 13.9% | 6,765 |
| FR | 12.2% | 5,916 |
| SG | 8.9% | 4,300 |
| HK | 8.7% | 4,203 |
| GB | 6.1% | 2,950 |
| DE | 5.2% | 2,534 |
| CN | 1.9% | 923 |
| BG | 1.6% | 758 |
| SE | 0.7% | 318 |
| PL | 0.3% | 158 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 87.7% **DOMINANT** | 42,585 |
| SE | 34.3% | 16,646 |
| GB | 8.8% | 4,293 |
| RU | 6.0% | 2,910 |
| NL | 0.6% | 311 |
| SG | 0.3% | 132 |
| HK | 0.0% | 5 |
| IT | 0.0% | 1 |

### July 2025

By IP geolocation, **RU** is the most common transit country (45.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 45.8% | 4,145 |
| FR | 36.7% | 3,325 |
| DE | 18.2% | 1,646 |
| GB | 14.0% | 1,272 |
| SG | 12.2% | 1,104 |
| CN | 11.6% | 1,048 |
| HK | 11.5% | 1,043 |
| BG | 5.4% | 486 |
| SE | 4.7% | 423 |
| AT | 4.2% | 382 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 72.0% **DOMINANT** | 6,519 |
| GB | 21.2% | 1,920 |
| RU | 17.9% | 1,619 |
| SE | 14.2% | 1,290 |
| SG | 0.8% | 71 |

### August 2025

By IP geolocation, **FR** is the most common transit country (46.2% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| FR | 46.2% | 2,549 |
| RU | 41.8% | 2,307 |
| SG | 23.9% | 1,319 |
| DE | 23.5% | 1,298 |
| GB | 21.3% | 1,173 |
| HK | 21.2% | 1,171 |
| CN | 12.9% | 712 |
| BG | 10.6% | 585 |
| AT | 9.9% | 544 |
| US | 6.9% | 382 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 62.2% **DOMINANT** | 3,428 |
| GB | 28.1% | 1,547 |
| RU | 19.4% | 1,070 |
| SE | 10.6% | 586 |
| SG | 6.0% | 333 |
| HK | 0.1% | 5 |
| AG | 0.0% | 1 |

### September 2025

By IP geolocation, **RU** is the most common transit country (38.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 38.5% | 4,113 |
| DE | 31.6% | 3,377 |
| SG | 26.5% | 2,832 |
| FR | 24.7% | 2,637 |
| HK | 20.2% | 2,155 |
| BG | 17.3% | 1,849 |
| AT | 15.9% | 1,699 |
| GB | 10.9% | 1,165 |
| US | 5.9% | 634 |
| SE | 4.2% | 453 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 60.5% **DOMINANT** | 6,465 |
| SG | 30.1% | 3,221 |
| RU | 24.3% | 2,598 |
| GB | 19.4% | 2,071 |
| SE | 17.0% | 1,821 |
| HK | 0.2% | 26 |
| IT | 0.1% | 9 |
| BD | 0.1% | 6 |
| DE | 0.0% | 5 |

### October 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 70.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 70.4% **DOMINANT** | 5,997 |
| SE | 17.3% | 1,476 |
| BG | 15.0% | 1,278 |
| IT | 14.6% | 1,244 |
| DE | 11.6% | 988 |
| SG | 8.5% | 722 |
| FR | 4.6% | 393 |
| US | 3.5% | 300 |
| HK | 3.0% | 253 |
| AT | 2.0% | 168 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 58.3% **DOMINANT** | 4,970 |
| RU | 57.7% **DOMINANT** | 4,917 |
| IT | 13.4% | 1,142 |
| SE | 2.8% | 239 |
| GB | 2.2% | 184 |
| SG | 0.9% | 74 |
| HK | 0.8% | 64 |
| HR | 0.0% | 1 |

### November 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 60.7% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 60.7% **DOMINANT** | 3,709 |
| SE | 16.8% | 1,030 |
| DE | 15.8% | 966 |
| BG | 11.3% | 690 |
| HK | 10.1% | 620 |
| SG | 9.9% | 605 |
| US | 8.9% | 542 |
| IT | 7.8% | 479 |
| FR | 5.0% | 304 |
| GB | 2.9% | 177 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 55.2% **DOMINANT** | 3,372 |
| RU | 45.6% | 2,790 |
| DE | 9.6% | 589 |
| IT | 7.8% | 477 |
| HK | 5.7% | 350 |
| GB | 3.6% | 221 |
| SE | 1.0% | 59 |
| AG | 0.6% | 35 |
| SG | 0.4% | 22 |
| JP | 0.2% | 15 |

### December 2025

By IP geolocation, **RU** is the dominant transit country, appearing in 62.9% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 62.9% **DOMINANT** | 8,133 |
| SE | 19.9% | 2,572 |
| DE | 19.5% | 2,518 |
| BG | 15.9% | 2,056 |
| SG | 10.6% | 1,370 |
| AT | 9.3% | 1,205 |
| HK | 8.3% | 1,074 |
| FR | 7.2% | 926 |
| US | 6.4% | 822 |
| IT | 4.5% | 584 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 55.8% **DOMINANT** | 7,206 |
| US | 53.8% **DOMINANT** | 6,952 |
| SE | 9.7% | 1,249 |
| IT | 4.4% | 571 |
| HK | 3.5% | 446 |
| DE | 2.7% | 351 |
| GB | 2.5% | 319 |
| SG | 0.9% | 111 |
| JP | 0.1% | 18 |
| OM | 0.1% | 8 |

### January 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 73.4% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 73.4% **DOMINANT** | 9,097 |
| SE | 16.9% | 2,096 |
| DE | 16.3% | 2,021 |
| SG | 8.0% | 987 |
| HK | 6.4% | 794 |
| FR | 6.4% | 788 |
| US | 5.4% | 673 |
| GB | 3.1% | 388 |
| BG | 1.0% | 128 |
| AT | 1.0% | 126 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 63.8% **DOMINANT** | 7,910 |
| US | 36.6% | 4,535 |
| GB | 4.8% | 593 |
| SE | 2.1% | 264 |
| SG | 2.1% | 257 |
| HK | 1.9% | 231 |
| IT | 0.9% | 114 |
| DE | 0.0% | 1 |

### February 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 78.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 78.6% **DOMINANT** | 11,139 |
| DE | 25.1% | 3,562 |
| SE | 13.8% | 1,951 |
| SG | 8.2% | 1,157 |
| US | 5.8% | 824 |
| FR | 5.3% | 756 |
| HK | 4.7% | 670 |
| GB | 2.3% | 326 |
| CN | 2.2% | 308 |
| AE | 0.9% | 124 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 67.7% **DOMINANT** | 9,600 |
| US | 36.5% | 5,179 |
| GB | 2.8% | 400 |
| SE | 1.4% | 201 |
| SG | 0.9% | 125 |
| OM | 0.9% | 124 |
| HK | 0.9% | 121 |
| IT | 0.5% | 71 |
| AE | 0.0% | 1 |
| BG | 0.0% | 1 |

### March 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 80.2% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 80.2% **DOMINANT** | 8,734 |
| DE | 32.7% | 3,555 |
| SG | 9.7% | 1,054 |
| HK | 6.0% | 648 |
| FR | 5.1% | 559 |
| CN | 4.3% | 467 |
| GB | 3.0% | 327 |
| US | 2.8% | 304 |
| SE | 1.6% | 175 |
| AE | 1.0% | 104 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 70.3% **DOMINANT** | 7,654 |
| US | 39.0% | 4,251 |
| GB | 2.9% | 317 |
| HK | 1.2% | 136 |
| OM | 1.0% | 104 |
| IT | 0.6% | 65 |
| SG | 0.2% | 27 |
| SE | 0.2% | 26 |

### April 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 81.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 81.0% **DOMINANT** | 9,396 |
| DE | 28.8% | 3,338 |
| FR | 9.2% | 1,065 |
| SG | 8.8% | 1,018 |
| US | 6.0% | 697 |
| HK | 5.6% | 653 |
| SE | 4.2% | 488 |
| CN | 3.8% | 439 |
| GB | 2.6% | 298 |
| NL | 1.3% | 154 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 70.7% **DOMINANT** | 8,202 |
| US | 34.9% | 4,047 |
| GB | 2.9% | 339 |
| OM | 1.3% | 153 |
| SE | 1.0% | 113 |
| HK | 0.8% | 92 |
| IT | 0.4% | 43 |
| SG | 0.1% | 13 |
| KG | 0.0% | 3 |

### May 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 81.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 81.8% **DOMINANT** | 6,927 |
| DE | 26.5% | 2,240 |
| FR | 13.2% | 1,114 |
| US | 12.1% | 1,021 |
| SG | 8.3% | 699 |
| HK | 6.2% | 521 |
| GB | 2.8% | 237 |
| SE | 1.6% | 138 |
| AE | 1.3% | 112 |
| NL | 1.3% | 112 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 75.0% **DOMINANT** | 6,351 |
| US | 30.4% | 2,575 |
| HK | 3.5% | 298 |
| GB | 3.0% | 255 |
| IT | 1.5% | 125 |
| OM | 1.3% | 112 |
| SE | 1.0% | 86 |
| SG | 0.3% | 28 |

### June 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 67.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 67.8% **DOMINANT** | 3,024 |
| DE | 23.8% | 1,061 |
| FR | 8.7% | 389 |
| US | 6.8% | 303 |
| HK | 6.4% | 284 |
| SG | 5.4% | 243 |
| SE | 4.2% | 189 |
| CN | 3.6% | 159 |
| JP | 1.4% | 64 |
| GB | 0.8% | 34 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 59.7% **DOMINANT** | 2,665 |
| US | 31.1% | 1,387 |
| GB | 2.0% | 91 |
| HK | 1.8% | 79 |
| SE | 1.7% | 74 |
| IT | 0.6% | 25 |
| OM | 0.3% | 15 |

### July 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 68.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 68.6% **DOMINANT** | 2,109 |
| DE | 33.1% | 1,018 |
| FR | 12.8% | 395 |
| SG | 9.7% | 297 |
| SE | 5.0% | 154 |
| HK | 4.7% | 143 |
| CN | 2.8% | 87 |
| US | 1.6% | 48 |
| JP | 1.0% | 32 |
| NL | 0.8% | 24 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 61.9% **DOMINANT** | 1,903 |
| US | 30.6% | 942 |
| HK | 2.8% | 85 |
| GB | 2.0% | 60 |
| SE | 1.1% | 33 |
| OM | 0.7% | 23 |
| IT | 0.1% | 2 |

### August 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 72.0% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 72.0% **DOMINANT** | 5,758 |
| DE | 40.1% | 3,209 |
| FR | 13.2% | 1,058 |
| SG | 9.1% | 729 |
| SE | 9.1% | 727 |
| HK | 4.1% | 326 |
| US | 2.6% | 211 |
| GB | 2.1% | 169 |
| NL | 2.1% | 165 |
| OM | 0.8% | 63 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 54.7% **DOMINANT** | 4,377 |
| US | 46.6% | 3,731 |
| GB | 6.1% | 487 |
| IT | 1.6% | 130 |
| HK | 1.4% | 110 |
| OM | 1.0% | 83 |
| SE | 1.0% | 77 |
| SG | 0.0% | 2 |

### September 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 62.6% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 62.6% **DOMINANT** | 5,850 |
| DE | 46.6% | 4,348 |
| FR | 30.8% | 2,876 |
| GB | 11.7% | 1,089 |
| NL | 8.4% | 780 |
| US | 8.3% | 774 |
| SE | 6.5% | 609 |
| HK | 4.3% | 400 |
| DK | 2.3% | 217 |
| SG | 2.3% | 216 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 47.0% | 4,391 |
| RU | 38.2% | 3,571 |
| GB | 21.6% | 2,015 |
| SE | 0.9% | 87 |
| HK | 0.1% | 14 |
| IT | 0.1% | 9 |
| OM | 0.1% | 8 |
| DE | 0.0% | 3 |

### October 2026

By IP geolocation, **RU** is the dominant transit country, appearing in 68.8% of international tests. A single dominant transit country means that a large share of the country's outbound school traffic is physically routed through foreign infrastructure before reaching its destination.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| RU | 68.8% **DOMINANT** | 6,060 |
| DE | 46.0% | 4,056 |
| FR | 27.8% | 2,452 |
| GB | 12.1% | 1,069 |
| US | 10.6% | 930 |
| SE | 8.9% | 786 |
| HK | 5.2% | 455 |
| NL | 4.5% | 398 |
| SG | 3.3% | 295 |
| PL | 3.3% | 290 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 44.6% | 3,934 |
| RU | 42.4% | 3,732 |
| GB | 21.5% | 1,898 |
| SE | 0.9% | 83 |
| IT | 0.3% | 25 |
| HK | 0.2% | 18 |
| DE | 0.2% | 14 |
| OM | 0.1% | 10 |
| AG | 0.1% | 9 |
| FR | 0.0% | 1 |

### November 2026

By IP geolocation, **DE** is the most common transit country (47.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| DE | 47.5% | 4,319 |
| RU | 44.6% | 4,056 |
| GB | 21.4% | 1,949 |
| FR | 14.4% | 1,312 |
| HK | 13.5% | 1,228 |
| SG | 11.8% | 1,069 |
| SE | 9.5% | 861 |
| PL | 7.0% | 638 |
| NL | 4.9% | 441 |
| EE | 3.2% | 295 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 56.0% **DOMINANT** | 5,088 |
| RU | 37.3% | 3,388 |
| GB | 26.6% | 2,421 |
| HK | 1.2% | 110 |
| IT | 1.0% | 94 |
| SE | 0.8% | 71 |
| IL | 0.4% | 37 |
| AG | 0.4% | 36 |
| DE | 0.1% | 6 |
| FR | 0.0% | 3 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from KZ is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

19,091 of 19,091 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> BG` | 26.7% | 5,089 |
| `KZ -> HK -> SG -> IN` | 14.5% | 2,769 |
| `KZ -> RU -> FI` | 9.3% | 1,785 |
| `KZ -> RU -> DE -> IN` | 8.7% | 1,660 |
| `KZ -> RU -> FR -> IN` | 8.6% | 1,645 |
| `KZ -> IN` | 6.5% | 1,248 |
| `KZ -> HK -> IN` | 4.8% | 916 |
| `KZ -> DE -> FI` | 3.1% | 587 |
| `KZ -> RU -> DE -> SG -> IN` | 2.2% | 415 |
| `KZ -> SG -> IN` | 2.1% | 407 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 35.4% | 6,761 |
| KZ → BG | 27.1% | 5,172 |
| KZ → HK | 20.5% | 3,911 |
| SG → IN | 19.6% | 3,745 |
| HK → SG | 14.5% | 2,769 |
| RU → DE | 13.1% | 2,500 |
| FR → IN | 10.5% | 2,007 |
| RU → FR | 9.4% | 1,793 |
| RU → FI | 9.3% | 1,785 |
| DE → IN | 9.2% | 1,754 |
| KZ → IN | 6.5% | 1,248 |
| HK → IN | 4.8% | 916 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 10,747 | 13 | SG (35%) | -- |
| RU | 6,928 | 2 | KZ (98%) *(first hop)* | -- |
| BG | 5,172 | 1 | KZ (100%) *(first hop)* | -- |
| SG | 4,048 | 5 | HK (68%) | -- |
| HK | 3,911 | 1 | KZ (100%) *(first hop)* | -- |
| DE | 3,284 | 6 | RU (76%) | -- |
| FI | 2,819 | 5 | RU (63%) | -- |
| FR | 2,026 | 4 | RU (88%) **gated** | -- |
| CN | 489 | 4 | SG (62%) | -- |
| IL | 348 | 6 | HK (30%) | -- |
| GB | 339 | 4 | KZ (60%) *(first hop)* | -- |
| SE | 254 | 2 | RU (82%) **gated** | -- |

Gated relationships found: **FR** behind **RU** (88%), **SE** behind **RU** (82%), **JP** behind **RU** (100%), **IT** behind **BE** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

62,325 of 62,325 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> BG` | 27.7% | 17,250 |
| `KZ -> HK -> SG -> IN` | 16.8% | 10,472 |
| `KZ -> RU -> FR -> IN` | 7.8% | 4,876 |
| `KZ -> RU -> FI` | 7.1% | 4,400 |
| `KZ -> RU -> DE -> IN` | 6.0% | 3,718 |
| `KZ -> IN` | 5.1% | 3,193 |
| `KZ -> HK -> IN` | 4.7% | 2,931 |
| `KZ -> DE -> FI` | 3.4% | 2,131 |
| `KZ -> SG -> IN` | 2.4% | 1,507 |
| `KZ -> FI` | 2.4% | 1,471 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 29.4% | 18,329 |
| KZ → BG | 28.5% | 17,778 |
| SG → IN | 23.5% | 14,617 |
| KZ → HK | 22.4% | 13,934 |
| HK → SG | 16.8% | 10,472 |
| RU → DE | 9.6% | 6,010 |
| FR → IN | 9.1% | 5,657 |
| RU → FR | 8.9% | 5,526 |
| RU → FI | 7.1% | 4,400 |
| DE → IN | 6.6% | 4,091 |
| KZ → IN | 5.1% | 3,193 |
| HK → IN | 4.7% | 2,931 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 34,852 | 11 | SG (42%) | -- |
| RU | 19,338 | 3 | KZ (95%) *(first hop)* | -- |
| BG | 17,796 | 2 | KZ (100%) *(first hop)* | -- |
| SG | 15,448 | 5 | HK (68%) | -- |
| HK | 13,934 | 1 | KZ (100%) *(first hop)* | -- |
| DE | 9,195 | 8 | RU (65%) | -- |
| FI | 8,705 | 5 | RU (51%) | -- |
| FR | 5,799 | 5 | RU (95%) **gated** | -- |
| GB | 2,492 | 4 | KZ (82%) *(first hop)* | -- |
| CN | 1,532 | 6 | SG (54%) | -- |
| IL | 1,265 | 6 | BG (41%) | -- |
| SE | 1,231 | 2 | RU (81%) **gated** | -- |

Gated relationships found: **FR** behind **RU** (95%), **SE** behind **RU** (81%), **NL** behind **DE** (85%), **JP** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

74,278 of 74,278 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> BG` | 33.6% | 24,925 |
| `KZ -> HK -> SG -> IN` | 15.6% | 11,610 |
| `KZ -> RU -> FI` | 6.9% | 5,094 |
| `KZ -> IN` | 4.9% | 3,615 |
| `KZ -> DE -> FI` | 4.4% | 3,265 |
| `KZ -> HK -> IN` | 3.7% | 2,746 |
| `KZ -> RU -> FR -> IN` | 3.6% | 2,670 |
| `KZ -> SG -> IN` | 3.4% | 2,530 |
| `KZ -> RU -> GB -> FR -> IN` | 2.6% | 1,935 |
| `KZ -> RU -> DE -> SG -> IN` | 2.6% | 1,895 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → BG | 33.8% | 25,081 |
| KZ → RU | 27.4% | 20,388 |
| SG → IN | 23.5% | 17,477 |
| KZ → HK | 19.9% | 14,783 |
| HK → SG | 15.6% | 11,610 |
| FR → IN | 10.8% | 8,032 |
| RU → DE | 8.5% | 6,292 |
| RU → FI | 6.9% | 5,096 |
| KZ → DE | 5.5% | 4,102 |
| RU → GB | 5.2% | 3,877 |
| KZ → IN | 4.9% | 3,615 |
| GB → FR | 4.9% | 3,611 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 38,815 | 15 | SG (45%) | -- |
| BG | 25,226 | 2 | KZ (99%) *(first hop)* | -- |
| RU | 20,918 | 5 | KZ (97%) *(first hop)* | -- |
| SG | 17,732 | 9 | HK (65%) | -- |
| HK | 14,788 | 2 | KZ (100%) *(first hop)* | -- |
| DE | 10,670 | 7 | RU (59%) | -- |
| FR | 10,249 | 6 | GB (35%) | -- |
| FI | 9,948 | 5 | RU (51%) | -- |
| GB | 5,670 | 4 | RU (68%) | -- |
| IT | 1,648 | 4 | FR (64%) | -- |
| AT | 1,144 | 5 | FR (65%) | -- |
| SE | 796 | 2 | RU (97%) **gated** | -- |

Gated relationships found: **SE** behind **RU** (97%), **NL** behind **DE** (85%), **JP** behind **RU** (100%), **CZ** behind **HK** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

61,685 of 61,685 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> BG` | 39.8% | 24,532 |
| `KZ -> AL -> BG` | 14.7% | 9,078 |
| `KZ -> HK -> SG -> IN` | 6.8% | 4,176 |
| `KZ -> RU -> FI` | 6.2% | 3,799 |
| `KZ -> RU -> GB -> FR -> IN` | 5.2% | 3,236 |
| `KZ -> HK -> CN -> SG -> IN` | 4.3% | 2,653 |
| `KZ -> RU -> FR -> IN` | 3.8% | 2,374 |
| `KZ -> HK -> CN -> IN` | 3.2% | 1,945 |
| `KZ -> RU -> DE -> FR -> IN` | 2.5% | 1,520 |
| `KZ -> DE -> FI` | 1.7% | 1,031 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → BG | 40.0% | 24,686 |
| KZ → RU | 24.9% | 15,385 |
| KZ → HK | 15.7% | 9,675 |
| KZ → AL | 14.7% | 9,078 |
| AL → BG | 14.7% | 9,078 |
| FR → IN | 13.0% | 8,031 |
| SG → IN | 12.1% | 7,483 |
| GB → FR | 7.7% | 4,719 |
| HK → CN | 7.5% | 4,603 |
| RU → GB | 6.9% | 4,287 |
| HK → SG | 6.8% | 4,176 |
| RU → FI | 6.2% | 3,842 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 33,972 | 4 | KZ (73%) *(first hop)* | -- |
| IN | 21,574 | 13 | FR (37%) | -- |
| RU | 15,421 | 4 | KZ (100%) *(first hop)* | -- |
| FR | 9,809 | 5 | GB (48%) | -- |
| HK | 9,680 | 2 | KZ (100%) *(first hop)* | -- |
| AL | 9,078 | 1 | KZ (100%) *(first hop)* | -- |
| SG | 7,483 | 9 | HK (56%) | -- |
| FI | 5,847 | 8 | RU (66%) | -- |
| GB | 4,979 | 6 | RU (86%) **gated** | -- |
| DE | 4,749 | 8 | RU (69%) | -- |
| CN | 4,603 | 1 | HK (100%) **gated** | HK |
| IT | 1,425 | 4 | FR (71%) | -- |

Gated relationships found: **GB** behind **RU** (86%), **CN** behind **HK** (100%), **SE** behind **RU** (98%), **US** behind **RU** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

68,037 of 68,037 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> BG` | 32.6% | 22,213 |
| `KZ -> AL -> BG` | 25.4% | 17,294 |
| `KZ -> HK -> CN -> SG -> IN` | 6.7% | 4,557 |
| `KZ -> RU -> FI` | 6.0% | 4,116 |
| `KZ -> HK -> CN -> IN` | 5.2% | 3,518 |
| `KZ -> RU -> GB -> FR -> IN` | 4.4% | 3,009 |
| `KZ -> RU -> FR -> IN` | 2.6% | 1,790 |
| `KZ -> RU -> DE -> FR -> IN` | 2.3% | 1,555 |
| `KZ -> DE -> FI` | 1.8% | 1,257 |
| `KZ -> GB -> FR -> IN` | 1.4% | 964 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → BG | 33.2% | 22,578 |
| AL → BG | 25.4% | 17,301 |
| KZ → AL | 25.4% | 17,299 |
| KZ → RU | 20.4% | 13,861 |
| KZ → HK | 14.7% | 10,000 |
| FR → IN | 12.1% | 8,265 |
| HK → CN | 11.9% | 8,093 |
| SG → IN | 8.3% | 5,668 |
| GB → FR | 7.0% | 4,743 |
| RU → FI | 6.7% | 4,571 |
| CN → SG | 6.7% | 4,569 |
| RU → GB | 5.4% | 3,691 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 39,884 | 3 | KZ (57%) *(first hop)* | -- |
| IN | 20,230 | 12 | FR (41%) | -- |
| AL | 17,306 | 3 | KZ (100%) *(first hop)* | -- |
| RU | 15,261 | 5 | KZ (91%) *(first hop)* | -- |
| HK | 10,025 | 2 | KZ (100%) *(first hop)* | -- |
| FR | 9,473 | 5 | GB (50%) | -- |
| CN | 8,097 | 2 | HK (100%) **gated** | -- |
| FI | 6,732 | 10 | RU (68%) | -- |
| SG | 5,668 | 7 | CN (81%) **gated** | -- |
| DE | 5,337 | 7 | RU (63%) | -- |
| GB | 4,915 | 3 | RU (75%) | -- |
| IL | 1,527 | 5 | HK (46%) | -- |

Gated relationships found: **CN** behind **HK** (100%), **SG** behind **CN** (81%), **SE** behind **RU** (97%), **PL** behind **RU** (85%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

48,567 of 48,567 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> BG` | 68.1% | 33,076 |
| `KZ -> RU -> FI` | 6.9% | 3,343 |
| `KZ -> HK -> SG -> IN` | 6.7% | 3,275 |
| `KZ -> GB -> FR -> IN` | 5.9% | 2,853 |
| `KZ -> RU -> DE -> FR -> IN` | 2.9% | 1,418 |
| `KZ -> RU -> FR -> IN` | 2.6% | 1,287 |
| `KZ -> CN -> HK -> SG -> IN` | 1.9% | 923 |
| `KZ -> BG -> IL` | 1.3% | 612 |
| `KZ -> DE -> IL` | 0.8% | 385 |
| `KZ -> DE -> FI` | 0.7% | 361 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → BG | 69.7% | 33,834 |
| KZ → RU | 13.9% | 6,729 |
| FR → IN | 12.2% | 5,916 |
| SG → IN | 8.9% | 4,300 |
| HK → SG | 8.6% | 4,198 |
| RU → FI | 6.9% | 3,356 |
| KZ → HK | 6.8% | 3,280 |
| KZ → GB | 6.0% | 2,916 |
| GB → FR | 5.9% | 2,866 |
| DE → FR | 3.3% | 1,620 |
| RU → DE | 3.2% | 1,561 |
| RU → FR | 2.6% | 1,287 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| BG | 33,876 | 2 | KZ (100%) *(first hop)* | -- |
| IN | 10,384 | 7 | FR (57%) | -- |
| RU | 6,765 | 2 | KZ (99%) *(first hop)* | -- |
| FR | 5,916 | 5 | GB (48%) | -- |
| SG | 4,300 | 4 | HK (98%) **gated** | -- |
| HK | 4,203 | 2 | KZ (78%) *(first hop)* | -- |
| FI | 3,780 | 4 | RU (89%) **gated** | -- |
| GB | 2,950 | 2 | KZ (99%) *(first hop)* | -- |
| DE | 2,534 | 4 | RU (62%) | -- |
| IL | 1,134 | 5 | BG (54%) | -- |
| CN | 923 | 1 | KZ (100%) *(first hop)* | -- |
| SE | 318 | 3 | RU (92%) **gated** | RU |

Gated relationships found: **SG** behind **HK** (98%), **FI** behind **RU** (89%), **SE** behind **RU** (92%), **PL** behind **RU** (94%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

9,055 of 9,055 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> FI` | 25.6% | 2,315 |
| `KZ -> BG` | 17.7% | 1,602 |
| `KZ -> GB -> FR -> IN` | 13.6% | 1,229 |
| `KZ -> CN -> HK -> SG -> IN` | 11.5% | 1,037 |
| `KZ -> RU -> FR -> IN` | 6.8% | 615 |
| `KZ -> RU -> DE -> FR -> IN` | 5.3% | 479 |
| `KZ -> RU -> SE -> FR -> IN` | 3.2% | 287 |
| `KZ -> DE -> FI` | 2.8% | 256 |
| `KZ -> BG -> AT -> DE -> FR -> IN` | 2.6% | 238 |
| `KZ -> RU -> PL -> DE -> FR -> IN` | 2.0% | 180 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 45.8% | 4,144 |
| FR → IN | 36.6% | 3,315 |
| RU → FI | 25.6% | 2,315 |
| KZ → BG | 21.2% | 1,921 |
| KZ → GB | 13.9% | 1,257 |
| GB → FR | 13.7% | 1,244 |
| DE → FR | 12.8% | 1,155 |
| SG → IN | 12.2% | 1,104 |
| KZ → CN | 11.6% | 1,048 |
| HK → SG | 11.5% | 1,039 |
| CN → HK | 11.5% | 1,037 |
| RU → FR | 6.8% | 615 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 4,540 | 8 | FR (73%) | -- |
| RU | 4,145 | 2 | KZ (100%) *(first hop)* | -- |
| FR | 3,325 | 7 | GB (37%) | -- |
| FI | 2,603 | 4 | RU (89%) **gated** | -- |
| BG | 2,164 | 2 | KZ (89%) *(first hop)* | -- |
| DE | 1,646 | 8 | RU (33%) | -- |
| GB | 1,272 | 2 | KZ (99%) *(first hop)* | -- |
| SG | 1,104 | 6 | HK (94%) **gated** | -- |
| CN | 1,048 | 1 | KZ (100%) *(first hop)* | -- |
| HK | 1,043 | 2 | CN (99%) **gated** | -- |
| SE | 423 | 2 | RU (100%) **gated** | -- |
| AT | 382 | 2 | BG (93%) **gated** | BG |

Gated relationships found: **FI** behind **RU** (89%), **SG** behind **HK** (94%), **HK** behind **CN** (99%), **SE** behind **RU** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

5,515 of 5,515 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> FI` | 20.8% | 1,148 |
| `KZ -> GB -> FR -> IN` | 19.1% | 1,056 |
| `KZ -> CN -> HK -> SG -> IN` | 10.5% | 579 |
| `KZ -> RU -> DE -> FR -> IN` | 8.0% | 441 |
| `KZ -> HK -> SG -> IN` | 7.7% | 422 |
| `KZ -> RU -> FR -> IN` | 5.9% | 325 |
| `KZ -> BG -> AT -> DE -> FR -> IN` | 4.6% | 252 |
| `KZ -> BG -> US -> AT -> DE -> FR -> IN` | 2.8% | 155 |
| `KZ -> HK -> CN -> SG -> IN` | 2.4% | 133 |
| `KZ -> US -> BG -> AT -> DE -> FR -> IN` | 2.0% | 108 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| FR → IN | 45.2% | 2,495 |
| KZ → RU | 40.9% | 2,258 |
| SG → IN | 23.9% | 1,319 |
| RU → FI | 21.2% | 1,171 |
| KZ → GB | 20.1% | 1,110 |
| GB → FR | 19.6% | 1,081 |
| DE → FR | 19.0% | 1,049 |
| HK → SG | 18.2% | 1,001 |
| KZ → HK | 10.7% | 592 |
| KZ → CN | 10.5% | 579 |
| CN → HK | 10.5% | 579 |
| RU → DE | 10.2% | 565 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 4,106 | 13 | FR (61%) | -- |
| FR | 2,549 | 9 | GB (42%) | -- |
| RU | 2,307 | 3 | KZ (98%) *(first hop)* | -- |
| SG | 1,319 | 8 | HK (76%) | -- |
| DE | 1,298 | 7 | RU (44%) | -- |
| FI | 1,279 | 4 | RU (92%) **gated** | -- |
| GB | 1,173 | 4 | KZ (95%) *(first hop)* | -- |
| HK | 1,171 | 2 | KZ (51%) *(first hop)* | -- |
| CN | 712 | 2 | KZ (81%) *(first hop)* | -- |
| BG | 634 | 3 | KZ (74%) *(first hop)* | -- |
| AT | 544 | 2 | BG (71%) | -- |
| US | 382 | 4 | KZ (56%) *(first hop)* | -- |

Gated relationships found: **FI** behind **RU** (92%), **SE** behind **RU** (95%), **JP** behind **RU** (100%), **DK** behind **SE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

10,692 of 10,692 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> HK -> SG -> IN` | 18.2% | 1,941 |
| `KZ -> BG -> AT -> DE -> FR -> IN` | 10.5% | 1,126 |
| `KZ -> RU -> FI` | 7.7% | 825 |
| `KZ -> RU -> DE -> IN` | 7.0% | 750 |
| `KZ -> RU -> PK` | 6.9% | 736 |
| `KZ -> GB -> FR -> IN` | 6.2% | 663 |
| `KZ -> IN` | 5.8% | 620 |
| `KZ -> SG -> IN` | 3.0% | 319 |
| `KZ -> DE -> IN` | 2.9% | 312 |
| `KZ -> RU -> IN` | 2.5% | 272 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 35.7% | 3,822 |
| SG → IN | 25.9% | 2,770 |
| FR → IN | 20.8% | 2,229 |
| KZ → HK | 20.1% | 2,148 |
| HK → SG | 18.2% | 1,943 |
| KZ → BG | 17.9% | 1,910 |
| BG → AT | 15.9% | 1,696 |
| AT → DE | 15.8% | 1,694 |
| DE → FR | 15.0% | 1,603 |
| DE → IN | 10.3% | 1,097 |
| RU → DE | 9.1% | 973 |
| RU → FI | 8.7% | 927 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 8,241 | 14 | SG (34%) | -- |
| RU | 4,113 | 3 | KZ (93%) *(first hop)* | -- |
| DE | 3,377 | 9 | AT (50%) | -- |
| SG | 2,832 | 11 | HK (69%) | -- |
| FR | 2,637 | 9 | DE (61%) | -- |
| HK | 2,155 | 2 | KZ (100%) *(first hop)* | -- |
| BG | 1,912 | 3 | KZ (100%) *(first hop)* | -- |
| AT | 1,699 | 2 | BG (100%) **gated** | -- |
| PK | 1,189 | 7 | RU (62%) | -- |
| GB | 1,165 | 4 | KZ (72%) *(first hop)* | -- |
| FI | 1,139 | 4 | RU (81%) **gated** | -- |
| US | 634 | 7 | FR (46%) | -- |

Gated relationships found: **AT** behind **BG** (100%), **FI** behind **RU** (81%), **SE** behind **RU** (88%), **IT** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2025

8,521 of 8,521 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 33.4% | 2,842 |
| `KZ -> RU -> FI` | 15.2% | 1,291 |
| `KZ -> BG -> IT -> PK` | 11.9% | 1,018 |
| `KZ -> RU -> SE -> PK` | 6.7% | 573 |
| `KZ -> RU -> SE -> SG -> PK` | 4.9% | 421 |
| `KZ -> DE -> FI` | 4.0% | 341 |
| `KZ -> RU -> SE -> FR -> PK` | 1.7% | 143 |
| `KZ -> FI` | 1.6% | 134 |
| `KZ -> RU -> DE -> PK` | 1.5% | 125 |
| `KZ -> RU -> SE -> FR -> SG -> PK` | 1.4% | 117 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 69.1% | 5,886 |
| RU → PK | 33.4% | 2,842 |
| RU → SE | 17.3% | 1,476 |
| RU → FI | 16.0% | 1,365 |
| KZ → BG | 14.3% | 1,222 |
| IT → PK | 13.9% | 1,183 |
| BG → IT | 12.9% | 1,102 |
| SG → PK | 7.6% | 646 |
| SE → PK | 6.7% | 573 |
| KZ → DE | 6.5% | 551 |
| SE → SG | 4.9% | 421 |
| DE → FI | 4.3% | 366 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 5,997 | 2 | KZ (98%) *(first hop)* | -- |
| PK | 5,881 | 8 | RU (48%) | -- |
| FI | 1,953 | 5 | RU (70%) | -- |
| SE | 1,476 | 1 | RU (100%) **gated** | RU |
| BG | 1,393 | 4 | KZ (88%) *(first hop)* | -- |
| IT | 1,244 | 4 | BG (89%) **gated** | -- |
| DE | 988 | 6 | KZ (56%) *(first hop)* | -- |
| SG | 722 | 10 | SE (58%) | -- |
| FR | 393 | 7 | SE (66%) | -- |
| US | 300 | 2 | KZ (97%) *(first hop)* | -- |
| HK | 253 | 4 | KZ (62%) *(first hop)* | -- |
| MN | 208 | 4 | HK (59%) | -- |

Gated relationships found: **SE** behind **RU** (100%), **IT** behind **BG** (89%), **AT** behind **BG** (88%), **DK** behind **SE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

6,113 of 6,113 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> FI` | 20.0% | 1,220 |
| `KZ -> RU -> PK` | 19.7% | 1,204 |
| `KZ -> RU -> SE -> PK` | 6.8% | 413 |
| `KZ -> FI` | 6.3% | 384 |
| `KZ -> DE -> FI` | 4.8% | 293 |
| `KZ -> RU -> SE -> SG -> PK` | 4.5% | 277 |
| `KZ -> HK -> MN` | 3.3% | 204 |
| `KZ -> HK -> SG -> PK` | 3.2% | 196 |
| `KZ -> BG -> US -> IT -> PK` | 2.7% | 162 |
| `KZ -> BG -> IT -> PK` | 2.3% | 140 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 60.7% | 3,709 |
| RU → FI | 20.0% | 1,221 |
| RU → PK | 19.7% | 1,204 |
| RU → SE | 16.8% | 1,029 |
| SG → PK | 9.5% | 582 |
| KZ → DE | 8.1% | 498 |
| KZ → BG | 7.9% | 485 |
| KZ → HK | 7.8% | 475 |
| IT → PK | 7.8% | 474 |
| SE → PK | 6.8% | 414 |
| KZ → FI | 6.3% | 384 |
| DE → PK | 5.8% | 355 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 3,709 | 1 | KZ (100%) *(first hop)* | -- |
| PK | 3,282 | 8 | RU (37%) | -- |
| FI | 2,145 | 6 | RU (57%) | -- |
| SE | 1,030 | 2 | RU (100%) **gated** | -- |
| DE | 966 | 10 | KZ (52%) *(first hop)* | -- |
| BG | 700 | 4 | KZ (69%) *(first hop)* | -- |
| HK | 620 | 4 | KZ (77%) *(first hop)* | -- |
| SG | 605 | 6 | SE (46%) | -- |
| US | 542 | 4 | KZ (53%) *(first hop)* | -- |
| IT | 479 | 6 | BG (56%) | -- |
| MN | 474 | 5 | HK (74%) | -- |
| FR | 304 | 8 | SE (75%) | -- |

Gated relationships found: **SE** behind **RU** (100%), **DK** behind **NL** (100%), **AE** behind **DK** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### December 2025

12,922 of 12,924 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 28.6% | 3,696 |
| `KZ -> RU -> FI` | 10.1% | 1,310 |
| `KZ -> RU -> SE -> PK` | 9.0% | 1,167 |
| `KZ -> BG -> AT -> DE -> PK` | 7.4% | 954 |
| `KZ -> RU -> SE -> SG -> PK` | 5.6% | 722 |
| `KZ -> FI` | 3.7% | 479 |
| `KZ -> RU -> SE -> FR -> PK` | 2.9% | 372 |
| `KZ -> US -> FI` | 2.6% | 338 |
| `KZ -> HK -> SG -> PK` | 2.5% | 329 |
| `KZ -> HK -> MN` | 2.2% | 283 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 62.9% | 8,123 |
| RU → PK | 28.6% | 3,696 |
| RU → SE | 19.9% | 2,571 |
| KZ → BG | 13.1% | 1,699 |
| DE → PK | 13.1% | 1,688 |
| RU → FI | 10.5% | 1,363 |
| SG → PK | 10.0% | 1,291 |
| AT → DE | 9.3% | 1,202 |
| BG → AT | 9.2% | 1,191 |
| SE → PK | 9.0% | 1,167 |
| KZ → HK | 5.9% | 761 |
| KZ → US | 5.6% | 723 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| PK | 9,111 | 8 | RU (41%) | -- |
| RU | 8,133 | 2 | KZ (100%) *(first hop)* | -- |
| SE | 2,572 | 2 | RU (100%) **gated** | -- |
| FI | 2,555 | 7 | RU (53%) | -- |
| DE | 2,518 | 9 | AT (48%) | -- |
| BG | 2,062 | 3 | KZ (82%) *(first hop)* | -- |
| SG | 1,370 | 8 | SE (53%) | -- |
| AT | 1,205 | 2 | BG (99%) **gated** | BG |
| HK | 1,074 | 6 | KZ (71%) *(first hop)* | -- |
| FR | 926 | 10 | SE (62%) | -- |
| MN | 923 | 6 | HK (64%) | -- |
| US | 822 | 5 | KZ (88%) *(first hop)* | -- |

Gated relationships found: **SE** behind **RU** (100%), **AT** behind **BG** (99%), **HU** behind **BG** (93%), **PL** behind **DE** (86%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

12,387 of 12,392 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 38.0% | 4,712 |
| `KZ -> RU -> FI` | 8.4% | 1,043 |
| `KZ -> RU -> SE -> PK` | 7.7% | 957 |
| `KZ -> DE -> FI` | 5.6% | 693 |
| `KZ -> FI` | 5.4% | 668 |
| `KZ -> RU -> SE -> SG -> PK` | 4.4% | 548 |
| `KZ -> HK -> MN` | 4.1% | 512 |
| `KZ -> US -> FI` | 2.6% | 316 |
| `KZ -> RU -> DE -> PK` | 2.5% | 314 |
| `KZ -> RU -> SE -> FR -> PK` | 2.4% | 301 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 70.4% | 8,721 |
| RU → PK | 38.0% | 4,712 |
| RU → SE | 16.9% | 2,095 |
| RU → FI | 8.9% | 1,100 |
| SE → PK | 7.7% | 957 |
| SG → PK | 7.3% | 907 |
| KZ → DE | 7.3% | 899 |
| KZ → HK | 6.3% | 785 |
| DE → PK | 6.2% | 772 |
| KZ → US | 6.2% | 770 |
| RU → DE | 5.8% | 722 |
| DE → FI | 5.6% | 693 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 9,097 | 3 | KZ (96%) *(first hop)* | -- |
| PK | 7,886 | 8 | RU (60%) | -- |
| FI | 2,887 | 6 | RU (38%) | -- |
| SE | 2,096 | 2 | RU (100%) **gated** | -- |
| DE | 2,021 | 10 | KZ (44%) *(first hop)* | -- |
| SG | 987 | 7 | SE (56%) | -- |
| HK | 794 | 3 | KZ (99%) *(first hop)* | -- |
| FR | 788 | 7 | SE (59%) | -- |
| MN | 770 | 5 | HK (67%) | -- |
| US | 770 | 1 | KZ (100%) *(first hop)* | -- |
| IN | 586 | 12 | FR (45%) | -- |
| GB | 388 | 3 | KZ (59%) *(first hop)* | -- |

Gated relationships found: **SE** behind **RU** (100%), **AT** behind **BG** (100%), **PT** behind **RU** (89%), **CZ** behind **HK** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

14,137 of 14,180 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 40.8% | 5,770 |
| `KZ -> RU -> FI` | 8.0% | 1,136 |
| `KZ -> RU -> DE -> PK` | 6.8% | 967 |
| `KZ -> DE -> FI` | 6.4% | 911 |
| `KZ -> RU -> SE -> PK` | 4.1% | 579 |
| `KZ -> FI` | 3.7% | 529 |
| `KZ -> RU -> SE -> SG -> PK` | 3.2% | 454 |
| `KZ -> US -> RU -> SE -> DE -> PK` | 2.7% | 375 |
| `KZ -> RU -> DE -> SG -> PK` | 2.1% | 301 |
| `KZ -> HK -> CN -> MN` | 1.8% | 248 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 74.2% | 10,492 |
| RU → PK | 40.8% | 5,770 |
| RU → DE | 13.2% | 1,867 |
| RU → SE | 13.0% | 1,838 |
| DE → PK | 11.5% | 1,622 |
| RU → FI | 8.6% | 1,222 |
| KZ → DE | 7.8% | 1,101 |
| SG → PK | 7.8% | 1,101 |
| DE → FI | 6.4% | 911 |
| KZ → US | 5.7% | 804 |
| US → RU | 4.4% | 625 |
| KZ → HK | 4.3% | 610 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 11,139 | 5 | KZ (94%) *(first hop)* | -- |
| PK | 9,831 | 9 | RU (59%) | -- |
| DE | 3,562 | 8 | RU (52%) | -- |
| FI | 3,074 | 7 | RU (40%) | -- |
| SE | 1,951 | 3 | RU (94%) **gated** | -- |
| SG | 1,157 | 8 | SE (39%) | -- |
| US | 824 | 2 | KZ (98%) *(first hop)* | -- |
| MN | 778 | 6 | HK (35%) | -- |
| FR | 756 | 7 | SE (47%) | -- |
| HK | 670 | 2 | KZ (91%) *(first hop)* | -- |
| GB | 326 | 3 | KZ (69%) *(first hop)* | -- |
| CN | 308 | 2 | HK (81%) **gated** | -- |

Gated relationships found: **SE** behind **RU** (94%), **CN** behind **HK** (81%), **IT** behind **DE** (83%), **NL** behind **SE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2026

10,881 of 10,888 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 42.1% | 4,576 |
| `KZ -> RU -> DE -> PK` | 11.1% | 1,207 |
| `KZ -> RU -> FI` | 10.5% | 1,142 |
| `KZ -> RU -> DE -> SG -> PK` | 5.8% | 634 |
| `KZ -> DE -> FI` | 5.4% | 585 |
| `KZ -> HK -> CN -> MN` | 4.3% | 467 |
| `KZ -> US -> RU -> DE -> PK` | 2.4% | 259 |
| `KZ -> RU -> DE -> FR -> PK` | 2.4% | 257 |
| `KZ -> RU -> DE -> FR -> SG -> PK` | 2.3% | 252 |
| `KZ -> FI` | 2.2% | 239 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 77.8% | 8,461 |
| RU → PK | 42.1% | 4,576 |
| RU → DE | 24.3% | 2,640 |
| DE → PK | 15.1% | 1,642 |
| RU → FI | 11.5% | 1,247 |
| SG → PK | 9.5% | 1,030 |
| KZ → DE | 6.7% | 734 |
| KZ → HK | 5.9% | 646 |
| DE → SG | 5.8% | 634 |
| DE → FI | 5.4% | 585 |
| DE → FR | 4.7% | 516 |
| HK → CN | 4.3% | 467 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 8,734 | 3 | KZ (97%) *(first hop)* | -- |
| PK | 7,902 | 9 | RU (58%) | -- |
| DE | 3,555 | 6 | RU (74%) | -- |
| FI | 2,342 | 7 | RU (53%) | -- |
| SG | 1,054 | 7 | DE (60%) | -- |
| HK | 648 | 3 | KZ (100%) *(first hop)* | -- |
| MN | 562 | 6 | CN (83%) **gated** | -- |
| FR | 559 | 5 | DE (92%) **gated** | -- |
| CN | 467 | 1 | HK (100%) **gated** | HK |
| GB | 327 | 5 | KZ (70%) *(first hop)* | -- |
| US | 304 | 2 | KZ (97%) *(first hop)* | -- |
| SE | 175 | 4 | KZ (52%) *(first hop)* | -- |

Gated relationships found: **MN** behind **CN** (83%), **FR** behind **DE** (92%), **CN** behind **HK** (100%), **NL** behind **SE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

11,586 of 11,602 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 47.4% | 5,486 |
| `KZ -> RU -> FI` | 8.1% | 943 |
| `KZ -> RU -> DE -> PK` | 5.8% | 674 |
| `KZ -> DE -> FI` | 4.2% | 492 |
| `KZ -> HK -> CN -> MN` | 3.8% | 439 |
| `KZ -> RU -> DE -> FR -> SG -> PK` | 3.6% | 412 |
| `KZ -> RU -> DE -> FR -> PK` | 3.5% | 400 |
| `KZ -> RU -> DE -> SG -> PK` | 3.4% | 394 |
| `KZ -> FI` | 2.7% | 316 |
| `KZ -> US -> RU -> SE -> DE -> PK` | 2.2% | 257 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 76.9% | 8,913 |
| RU → PK | 47.4% | 5,486 |
| RU → DE | 19.9% | 2,304 |
| DE → PK | 10.9% | 1,266 |
| RU → FI | 9.2% | 1,065 |
| SG → PK | 8.7% | 1,006 |
| DE → FR | 7.1% | 820 |
| KZ → HK | 5.6% | 653 |
| KZ → DE | 5.1% | 592 |
| FR → SG | 4.5% | 523 |
| FR → PK | 4.4% | 512 |
| KZ → US | 4.4% | 507 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 9,396 | 3 | KZ (95%) *(first hop)* | -- |
| PK | 8,707 | 10 | RU (63%) | -- |
| DE | 3,338 | 6 | RU (69%) | -- |
| FI | 2,295 | 8 | RU (46%) | -- |
| FR | 1,065 | 5 | DE (77%) | -- |
| SG | 1,018 | 7 | FR (51%) | -- |
| US | 697 | 4 | KZ (73%) *(first hop)* | -- |
| HK | 653 | 1 | KZ (100%) *(first hop)* | -- |
| MN | 606 | 6 | CN (72%) | -- |
| SE | 488 | 3 | RU (61%) | -- |
| CN | 439 | 1 | HK (100%) **gated** | HK |
| GB | 298 | 3 | KZ (74%) *(first hop)* | -- |

Gated relationships found: **CN** behind **HK** (100%), **NL** behind **SE** (99%), **AE** behind **NL** (81%), **OM** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

8,460 of 8,466 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 51.4% | 4,346 |
| `KZ -> RU -> FI` | 6.8% | 573 |
| `KZ -> DE -> FI` | 3.7% | 314 |
| `KZ -> RU -> DE -> FR -> SG -> PK` | 3.2% | 270 |
| `KZ -> FI` | 3.2% | 270 |
| `KZ -> US -> RU -> DE -> PK` | 3.0% | 253 |
| `KZ -> RU -> DE -> US -> FR -> SG -> PK` | 3.0% | 250 |
| `KZ -> RU -> DE -> PK` | 2.7% | 232 |
| `KZ -> RU -> DE -> FR -> PK` | 2.7% | 227 |
| `KZ -> RU -> DE -> US -> FR -> PK` | 2.3% | 193 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 77.8% | 6,578 |
| RU → PK | 51.4% | 4,346 |
| RU → DE | 18.8% | 1,593 |
| SG → PK | 7.9% | 669 |
| RU → FI | 7.0% | 594 |
| DE → PK | 6.9% | 587 |
| DE → FR | 6.8% | 575 |
| FR → SG | 6.7% | 567 |
| FR → PK | 6.3% | 529 |
| KZ → HK | 6.1% | 516 |
| US → FR | 6.1% | 513 |
| DE → US | 5.8% | 494 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 6,927 | 4 | KZ (95%) *(first hop)* | -- |
| PK | 6,398 | 9 | RU (68%) | -- |
| DE | 2,240 | 7 | RU (71%) | -- |
| FI | 1,460 | 6 | RU (41%) | -- |
| FR | 1,114 | 6 | DE (52%) | -- |
| US | 1,021 | 3 | DE (48%) | -- |
| SG | 699 | 7 | FR (81%) **gated** | -- |
| HK | 521 | 2 | KZ (99%) *(first hop)* | -- |
| MN | 443 | 5 | HK (45%) | -- |
| GB | 237 | 3 | KZ (79%) *(first hop)* | -- |
| SE | 138 | 2 | RU (77%) | -- |
| NL | 112 | 3 | DK (48%) | -- |

Gated relationships found: **SG** behind **FR** (81%), **DK** behind **US** (100%), **IT** behind **DE** (100%), **JP** behind **RU** (94%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

4,458 of 4,461 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 38.3% | 1,706 |
| `KZ -> RU -> FI` | 9.9% | 441 |
| `KZ -> FI` | 9.6% | 430 |
| `KZ -> PK` | 7.0% | 313 |
| `KZ -> DE -> FI` | 6.1% | 270 |
| `KZ -> RU -> DE -> FR -> SG -> PK` | 3.2% | 143 |
| `KZ -> US -> RU -> DE -> PK` | 3.1% | 139 |
| `KZ -> CN -> HK -> MN` | 3.1% | 136 |
| `KZ -> RU -> DE -> FR -> PK` | 2.6% | 117 |
| `KZ -> US -> RU -> SE -> DE -> PK` | 2.2% | 96 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 62.1% | 2,769 |
| RU → PK | 38.3% | 1,708 |
| RU → DE | 12.7% | 564 |
| RU → FI | 10.1% | 449 |
| KZ → FI | 9.6% | 430 |
| KZ → DE | 7.8% | 348 |
| DE → PK | 7.0% | 314 |
| KZ → PK | 7.0% | 313 |
| DE → FR | 6.5% | 288 |
| DE → FI | 6.1% | 270 |
| KZ → US | 5.8% | 260 |
| US → RU | 5.7% | 255 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 3,024 | 2 | KZ (92%) *(first hop)* | -- |
| PK | 2,792 | 10 | RU (61%) | -- |
| FI | 1,219 | 6 | RU (37%) | -- |
| DE | 1,061 | 6 | RU (53%) | -- |
| FR | 389 | 5 | DE (74%) | -- |
| MN | 358 | 5 | HK (48%) | -- |
| US | 303 | 2 | KZ (86%) *(first hop)* | -- |
| HK | 284 | 4 | CN (52%) | -- |
| SG | 243 | 6 | FR (74%) | -- |
| SE | 189 | 3 | RU (90%) **gated** | -- |
| CN | 159 | 2 | KZ (93%) *(first hop)* | -- |
| IL | 85 | 3 | FR (40%) | -- |

Gated relationships found: **SE** behind **RU** (90%), **JP** behind **RU** (81%), **IT** behind **DE** (100%), **DK** behind **SE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

3,074 of 3,074 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 31.4% | 964 |
| `KZ -> RU -> DE -> PK` | 13.2% | 407 |
| `KZ -> PK` | 9.2% | 282 |
| `KZ -> RU -> FI` | 8.1% | 249 |
| `KZ -> FI` | 7.2% | 222 |
| `KZ -> RU -> DE -> FR -> SG -> PK` | 4.8% | 149 |
| `KZ -> DE -> FI` | 4.2% | 129 |
| `KZ -> RU -> DE -> FR -> PK` | 3.7% | 114 |
| `KZ -> DE -> PK` | 1.8% | 56 |
| `KZ -> RU -> SE -> FR -> PK` | 1.8% | 55 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 67.4% | 2,072 |
| RU → PK | 31.4% | 965 |
| RU → DE | 23.6% | 726 |
| DE → PK | 16.2% | 497 |
| DE → FR | 9.4% | 289 |
| SG → PK | 9.4% | 289 |
| KZ → PK | 9.2% | 282 |
| KZ → DE | 8.4% | 257 |
| RU → FI | 8.3% | 254 |
| KZ → FI | 7.2% | 222 |
| FR → SG | 6.6% | 203 |
| FR → PK | 6.0% | 183 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| PK | 2,245 | 9 | RU (43%) | -- |
| RU | 2,109 | 4 | KZ (98%) *(first hop)* | -- |
| DE | 1,018 | 5 | RU (71%) | -- |
| FI | 614 | 6 | RU (41%) | -- |
| FR | 395 | 5 | DE (73%) | -- |
| SG | 297 | 6 | FR (68%) | -- |
| MN | 175 | 4 | HK (45%) | -- |
| SE | 154 | 2 | RU (72%) | -- |
| HK | 143 | 3 | CN (60%) | -- |
| CN | 87 | 3 | KZ (98%) *(first hop)* | -- |
| US | 48 | 3 | KZ (83%) *(first hop)* | -- |
| IL | 40 | 1 | DE (100%) **gated** | DE |

Gated relationships found: **IL** behind **DE** (100%), **AE** behind **NL** (100%), **DK** behind **SE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

8,002 of 8,002 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> PK` | 23.6% | 1,888 |
| `KZ -> RU -> DE -> PK` | 18.7% | 1,495 |
| `KZ -> RU -> FI` | 14.9% | 1,191 |
| `KZ -> DE -> FI` | 7.2% | 579 |
| `KZ -> PK` | 3.8% | 308 |
| `KZ -> RU -> DE -> FR -> PK` | 2.7% | 220 |
| `KZ -> SE -> FR -> SG -> PK` | 2.5% | 200 |
| `KZ -> HK -> SG -> IN` | 2.2% | 176 |
| `KZ -> DE -> PK` | 2.1% | 166 |
| `KZ -> RU -> DE -> FR -> SG -> PK` | 1.9% | 150 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 68.2% | 5,461 |
| RU → DE | 25.8% | 2,067 |
| RU → PK | 23.6% | 1,888 |
| DE → PK | 23.4% | 1,872 |
| RU → FI | 14.9% | 1,194 |
| KZ → DE | 12.7% | 1,020 |
| DE → FI | 7.2% | 579 |
| SG → PK | 6.8% | 543 |
| KZ → SE | 5.8% | 462 |
| DE → FR | 5.5% | 443 |
| SE → FR | 5.4% | 435 |
| FR → PK | 5.2% | 416 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 5,758 | 3 | KZ (95%) *(first hop)* | -- |
| PK | 5,185 | 9 | RU (36%) | -- |
| DE | 3,209 | 8 | RU (64%) | -- |
| FI | 1,825 | 7 | RU (65%) | -- |
| FR | 1,058 | 6 | DE (42%) | -- |
| SG | 729 | 6 | FR (57%) | -- |
| SE | 727 | 5 | KZ (64%) *(first hop)* | -- |
| IN | 513 | 8 | FR (44%) | -- |
| HK | 326 | 3 | KZ (98%) *(first hop)* | -- |
| MN | 258 | 4 | HK (55%) | -- |
| US | 211 | 1 | KZ (100%) *(first hop)* | -- |
| IL | 199 | 4 | DE (51%) | -- |

Gated relationships found: **OM** behind **NL** (100%), **DK** behind **SE** (100%), **IT** behind **DE** (98%), **AE** behind **NL** (90%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

9,338 of 9,338 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> FI` | 19.7% | 1,840 |
| `KZ -> DE -> FR -> IN` | 8.4% | 782 |
| `KZ -> DE -> FI` | 8.0% | 749 |
| `KZ -> RU -> FR -> IN` | 6.6% | 620 |
| `KZ -> RU -> DE -> FR -> IN` | 6.2% | 578 |
| `KZ -> RU -> DE -> IN` | 5.7% | 535 |
| `KZ -> FI` | 4.9% | 456 |
| `KZ -> GB -> RU -> FR -> IN` | 3.4% | 317 |
| `KZ -> DE -> IN` | 2.8% | 265 |
| `KZ -> RU -> DE -> PK` | 2.6% | 241 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 52.9% | 4,940 |
| FR → IN | 29.7% | 2,773 |
| KZ → DE | 23.5% | 2,193 |
| RU → FI | 19.7% | 1,840 |
| RU → DE | 19.3% | 1,798 |
| DE → FR | 18.2% | 1,700 |
| DE → IN | 11.8% | 1,103 |
| RU → FR | 10.3% | 964 |
| DE → FI | 8.0% | 749 |
| KZ → US | 8.0% | 747 |
| GB → IN | 7.0% | 653 |
| US → RU | 6.0% | 557 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 5,850 | 6 | KZ (84%) *(first hop)* | -- |
| IN | 4,898 | 9 | FR (57%) | -- |
| DE | 4,348 | 6 | KZ (50%) *(first hop)* | -- |
| FI | 3,092 | 7 | RU (60%) | -- |
| FR | 2,876 | 8 | DE (59%) | -- |
| GB | 1,089 | 9 | NL (47%) | -- |
| NL | 780 | 7 | SE (32%) | -- |
| US | 774 | 4 | KZ (97%) *(first hop)* | -- |
| SE | 609 | 4 | RU (61%) | -- |
| PK | 539 | 9 | DE (53%) | -- |
| HK | 400 | 5 | KZ (68%) *(first hop)* | -- |
| MN | 374 | 6 | HK (62%) | -- |

Gated relationships found: **DK** behind **SE** (99%), **QA** behind **RU** (98%), **JP** behind **RU** (100%), **OM** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

8,811 of 8,811 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> FI` | 14.6% | 1,286 |
| `KZ -> RU -> DE -> IN` | 9.1% | 801 |
| `KZ -> DE -> FI` | 9.0% | 792 |
| `KZ -> RU -> DE -> FR -> IN` | 8.2% | 720 |
| `KZ -> RU -> FR -> IN` | 7.3% | 647 |
| `KZ -> FI` | 5.4% | 480 |
| `KZ -> HK -> SG -> IN` | 2.7% | 237 |
| `KZ -> US -> RU -> DE -> IN` | 2.6% | 225 |
| `KZ -> US -> RU -> DE -> FR -> IN` | 2.4% | 215 |
| `KZ -> RU -> SE -> FI` | 2.3% | 199 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 57.5% | 5,067 |
| FR → IN | 26.8% | 2,361 |
| RU → DE | 25.5% | 2,247 |
| KZ → DE | 16.4% | 1,444 |
| RU → FI | 15.0% | 1,323 |
| DE → FR | 14.9% | 1,317 |
| DE → IN | 13.5% | 1,186 |
| RU → FR | 11.3% | 995 |
| KZ → US | 9.1% | 804 |
| DE → FI | 9.0% | 792 |
| US → RU | 7.3% | 639 |
| GB → IN | 7.2% | 632 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| RU | 6,060 | 7 | KZ (84%) *(first hop)* | -- |
| IN | 4,460 | 9 | FR (53%) | -- |
| DE | 4,057 | 10 | RU (55%) | -- |
| FI | 2,836 | 9 | RU (47%) | -- |
| FR | 2,452 | 8 | DE (54%) | -- |
| GB | 1,069 | 10 | NL (35%) | -- |
| US | 930 | 5 | KZ (86%) *(first hop)* | -- |
| SE | 786 | 5 | RU (69%) | -- |
| PK | 558 | 8 | DE (54%) | -- |
| HK | 455 | 4 | KZ (62%) *(first hop)* | -- |
| IL | 447 | 6 | RU (40%) | -- |
| NL | 398 | 7 | DK (58%) | -- |

Gated relationships found: **PL** behind **RU** (92%), **SG** behind **HK** (81%), **DK** behind **SE** (98%), **OM** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

9,091 of 9,092 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `KZ -> RU -> DE -> IN` | 22.1% | 2,008 |
| `KZ -> DE -> FI` | 15.1% | 1,370 |
| `KZ -> HK -> SG -> IN` | 10.4% | 946 |
| `KZ -> GB -> FI` | 6.3% | 577 |
| `KZ -> RU -> PL -> FR -> IN` | 3.7% | 332 |
| `KZ -> SE -> FI` | 3.3% | 297 |
| `KZ -> PK` | 2.6% | 237 |
| `KZ -> GB -> FR -> IN` | 2.6% | 233 |
| `KZ -> RU -> GB -> FI` | 2.3% | 212 |
| `KZ -> DE -> PK` | 2.2% | 198 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| KZ → RU | 42.6% | 3,869 |
| RU → DE | 25.3% | 2,304 |
| DE → IN | 23.3% | 2,114 |
| KZ → DE | 20.0% | 1,817 |
| DE → FI | 15.1% | 1,370 |
| KZ → HK | 13.4% | 1,222 |
| FR → IN | 12.6% | 1,143 |
| KZ → GB | 11.6% | 1,051 |
| SG → IN | 11.5% | 1,047 |
| HK → SG | 10.4% | 949 |
| GB → FI | 8.7% | 789 |
| PL → FR | 6.4% | 586 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| IN | 4,927 | 9 | DE (43%) | -- |
| DE | 4,322 | 10 | RU (53%) | -- |
| RU | 4,056 | 4 | KZ (95%) *(first hop)* | -- |
| FI | 2,925 | 8 | DE (47%) | -- |
| GB | 1,949 | 8 | KZ (54%) *(first hop)* | -- |
| FR | 1,312 | 7 | PL (45%) | -- |
| HK | 1,228 | 5 | KZ (100%) *(first hop)* | -- |
| SG | 1,069 | 5 | HK (89%) **gated** | -- |
| SE | 862 | 6 | KZ (41%) *(first hop)* | -- |
| PL | 673 | 4 | RU (74%) | -- |
| PK | 651 | 8 | DE (41%) | -- |
| NL | 441 | 8 | DK (42%) | -- |

Gated relationships found: **SG** behind **HK** (89%), **DK** behind **SE** (95%), **IT** behind **DE** (100%), **OM** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **20.8%** of international tests traverse the single most-used transit AS (AS64049), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.178$, top operator AS64049 carries 32.5% of tests (6,874 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.193$, top operator AS64049 carries 34.4% of tests (7,544 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.244$, top operator AS64049 carries 39.7% of tests (9,089 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 3,967 | 20.8% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 2,769 | 14.5% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 2,227 | 11.7% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 2,095 | 11.0% |
| 5 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 1,545 | 8.1% |
| 6 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 1,092 | 5.7% |
| 7 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 917 | 4.8% |
| 8 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 890 | 4.7% |
| 9 | [AS43727](https://asrank.caida.org/asns/43727) | KVANT-TELECOM | RU | 824 | 4.3% |
| 10 | [AS41095](https://asrank.caida.org/asns/41095) | IPTP Networks | GB | 728 | 3.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8200](https://asrank.caida.org/asns/8200) (Uplink LLC) | 56 | 0.50 | [AS35168](https://asrank.caida.org/asns/35168) (54%) |
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 215 | 0.38 | [AS20485](https://asrank.caida.org/asns/20485) (51%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 5,647 | 0.36 | [AS3356](https://asrank.caida.org/asns/3356) (32%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 5,172 | 0.00 | direct |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 624 | 0.89 | [AS35168](https://asrank.caida.org/asns/35168) (94%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 237 | 0.33 | [AS9198](https://asrank.caida.org/asns/9198) (51%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 72 | 0.37 | [AS31133](https://asrank.caida.org/asns/31133) (47%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 123 | 0.45 | [AS35168](https://asrank.caida.org/asns/35168) (63%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 48 | 0.57 | [AS9002](https://asrank.caida.org/asns/9002) (27%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 152 | 0.27 | [AS41798](https://asrank.caida.org/asns/41798) (34%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 2,814 | 0.50 | [AS9002](https://asrank.caida.org/asns/9002) (57%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 628 | 0.24 | [AS3216](https://asrank.caida.org/asns/3216) (29%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 482 | 0.25 | [AS9198](https://asrank.caida.org/asns/9198) (34%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 68 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 27 | 0.93 | [AS41798](https://asrank.caida.org/asns/41798) (96%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 28 | 0.93 | [AS3216](https://asrank.caida.org/asns/3216) (96%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 85 | 0.31 | [AS64049](https://asrank.caida.org/asns/64049) (46%) |
| [AS61367](https://asrank.caida.org/asns/61367) (TOO "B-TEL") | 112 | 0.37 | [AS9002](https://asrank.caida.org/asns/9002) (47%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 69 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (46%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 875 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 23 | 0.39 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 50 | 0.37 | [AS9002](https://asrank.caida.org/asns/9002) (46%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,159 | 0.37 | [AS35168](https://asrank.caida.org/asns/35168) (57%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 18 | 0.40 | [AS9002](https://asrank.caida.org/asns/9002) (56%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 57 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (47%) |
| [AS211160](https://asrank.caida.org/asns/211160) (Dalsvyaz Ltd.) | 28 | 0.45 | [AS20485](https://asrank.caida.org/asns/20485) (54%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 118 | 0.39 | [AS64049](https://asrank.caida.org/asns/64049) (44%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 100 | 0.35 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |


### February 2025

Chokepoint coverage: **20.5%** of international tests traverse the single most-used transit AS (AS64049), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.184$, top operator AS64049 carries 33.0% of tests (23,695 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.213$, top operator AS64049 carries 36.5% of tests (27,367 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.254$, top operator AS64049 carries 40.4% of tests (30,748 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 12,766 | 20.5% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 10,472 | 16.8% |
| 3 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 7,240 | 11.6% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 6,820 | 10.9% |
| 5 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 4,311 | 6.9% |
| 6 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 3,355 | 5.4% |
| 7 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 2,942 | 4.7% |
| 8 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 2,876 | 4.6% |
| 9 | [AS43727](https://asrank.caida.org/asns/43727) | KVANT-TELECOM | RU | 2,711 | 4.3% |
| 10 | [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | KZ | 2,693 | 4.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8193](https://asrank.caida.org/asns/8193) (Uzbektelekom Joint Stock.) | 14 | 0.59 | [AS64049](https://asrank.caida.org/asns/64049) (71%) |
| [AS8200](https://asrank.caida.org/asns/8200) (Uplink LLC) | 211 | 0.48 | [AS41798](https://asrank.caida.org/asns/41798) (56%) |
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 748 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (43%) |
| [AS9009](https://asrank.caida.org/asns/9009) (M247 Ltd) | 7 | 0.00 | direct |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 18,276 | 0.44 | [AS3356](https://asrank.caida.org/asns/3356) (37%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 17,796 | 0.56 | [AS3257](https://asrank.caida.org/asns/3257) (0%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 1,519 | 0.71 | [AS35168](https://asrank.caida.org/asns/35168) (83%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 785 | 0.41 | [AS9198](https://asrank.caida.org/asns/9198) (57%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 236 | 0.46 | [AS31133](https://asrank.caida.org/asns/31133) (57%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 233 | 0.61 | [AS35168](https://asrank.caida.org/asns/35168) (76%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 153 | 0.42 | [AS21299](https://asrank.caida.org/asns/21299) (19%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 286 | 0.35 | [AS64049](https://asrank.caida.org/asns/64049) (55%) |
| [AS41007](https://asrank.caida.org/asns/41007) (CTC ASTANA LTD) | 82 | 0.39 | [AS64049](https://asrank.caida.org/asns/64049) (54%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 7,894 | 0.47 | [AS9002](https://asrank.caida.org/asns/9002) (51%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 2,178 | 0.35 | [AS31133](https://asrank.caida.org/asns/31133) (48%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 1,350 | 0.24 | [AS9198](https://asrank.caida.org/asns/9198) (34%) |
| [AS51878](https://asrank.caida.org/asns/51878) (TOO "IK-Broker") | 5 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 198 | 0.98 | [AS41798](https://asrank.caida.org/asns/41798) (99%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 42 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 1,120 | 0.49 | [AS35168](https://asrank.caida.org/asns/35168) (66%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 261 | 0.26 | [AS64049](https://asrank.caida.org/asns/64049) (35%) |
| [AS61367](https://asrank.caida.org/asns/61367) (TOO "B-TEL") | 272 | 0.40 | [AS64049](https://asrank.caida.org/asns/64049) (45%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 23 | 0.36 | [AS9002](https://asrank.caida.org/asns/9002) (48%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 224 | 0.32 | [AS20485](https://asrank.caida.org/asns/20485) (40%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 3,137 | 0.25 | [AS64049](https://asrank.caida.org/asns/64049) (37%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 118 | 0.34 | [AS20485](https://asrank.caida.org/asns/20485) (36%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 307 | 0.37 | [AS9002](https://asrank.caida.org/asns/9002) (44%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 3,498 | 0.37 | [AS35168](https://asrank.caida.org/asns/35168) (58%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 117 | 0.28 | [AS64049](https://asrank.caida.org/asns/64049) (35%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 246 | 0.26 | [AS20485](https://asrank.caida.org/asns/20485) (29%) |
| [AS211028](https://asrank.caida.org/asns/211028) (Spetsavtomatikaservice) | 7 | 0.59 | [AS3216](https://asrank.caida.org/asns/3216) (71%) |
| [AS211160](https://asrank.caida.org/asns/211160) (Dalsvyaz Ltd.) | 59 | 0.39 | [AS20485](https://asrank.caida.org/asns/20485) (47%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 352 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 571 | 0.36 | [AS9002](https://asrank.caida.org/asns/9002) (42%) |


### March 2025

Chokepoint coverage: **22.3%** of international tests traverse the single most-used transit AS (AS64049), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.217$, top operator AS64049 carries 38.6% of tests (31,440 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.235$, top operator AS64049 carries 40.5% of tests (33,417 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.282$, top operator AS64049 carries 44.9% of tests (37,412 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 16,536 | 22.3% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 11,688 | 15.7% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 8,925 | 12.0% |
| 4 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 6,075 | 8.2% |
| 5 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 4,408 | 5.9% |
| 6 | [AS43727](https://asrank.caida.org/asns/43727) | KVANT-TELECOM | RU | 3,486 | 4.7% |
| 7 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 3,050 | 4.1% |
| 8 | [AS41095](https://asrank.caida.org/asns/41095) | IPTP Networks | GB | 2,979 | 4.0% |
| 9 | [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | KZ | 2,707 | 3.6% |
| 10 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 2,600 | 3.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8200](https://asrank.caida.org/asns/8200) (Uplink LLC) | 71 | 0.78 | [AS41798](https://asrank.caida.org/asns/41798) (87%) |
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 746 | 0.31 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 20,305 | 0.41 | [AS3356](https://asrank.caida.org/asns/3356) (33%) |
| [AS9829](https://asrank.caida.org/asns/9829) (National Internet Backbo.) | 22 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 25,226 | 0.93 | [AS3257](https://asrank.caida.org/asns/3257) (1%) |
| [AS17557](https://asrank.caida.org/asns/17557) (PTCL) | 7 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 2,274 | 0.67 | [AS35168](https://asrank.caida.org/asns/35168) (81%) |
| [AS24560](https://asrank.caida.org/asns/24560) (Bharti Airtel Ltd., Tele.) | 8 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 991 | 0.36 | [AS9198](https://asrank.caida.org/asns/9198) (48%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 174 | 0.48 | [AS31133](https://asrank.caida.org/asns/31133) (55%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 166 | 0.44 | [AS41798](https://asrank.caida.org/asns/41798) (63%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 184 | 0.49 | [AS21299](https://asrank.caida.org/asns/21299) (14%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 151 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (45%) |
| [AS41007](https://asrank.caida.org/asns/41007) (CTC ASTANA LTD) | 81 | 0.44 | [AS64049](https://asrank.caida.org/asns/64049) (63%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 11,621 | 0.48 | [AS64049](https://asrank.caida.org/asns/64049) (48%) |
| [AS45609](https://asrank.caida.org/asns/45609) (Bharti Airtel Ltd. AS fo.) | 6 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 2,083 | 0.34 | [AS31133](https://asrank.caida.org/asns/31133) (45%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 1,327 | 0.31 | [AS9198](https://asrank.caida.org/asns/9198) (45%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 205 | 0.99 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS55836](https://asrank.caida.org/asns/55836) (Reliance Jio Infocomm NL.) | 35 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 38 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 575 | 0.41 | [AS35168](https://asrank.caida.org/asns/35168) (47%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 238 | 0.34 | [AS9002](https://asrank.caida.org/asns/9002) (39%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 271 | 0.34 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 3,607 | 0.30 | [AS64049](https://asrank.caida.org/asns/64049) (45%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 93 | 0.33 | [AS64049](https://asrank.caida.org/asns/64049) (41%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 250 | 0.39 | [AS9002](https://asrank.caida.org/asns/9002) (53%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 2,468 | 0.32 | [AS35168](https://asrank.caida.org/asns/35168) (52%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 52 | 0.37 | [AS64049](https://asrank.caida.org/asns/64049) (52%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 111 | 0.26 | [AS20485](https://asrank.caida.org/asns/20485) (31%) |
| [AS211160](https://asrank.caida.org/asns/211160) (Dalsvyaz Ltd.) | 145 | 0.50 | [AS3216](https://asrank.caida.org/asns/3216) (62%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 287 | 0.39 | [AS64049](https://asrank.caida.org/asns/64049) (48%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 440 | 0.40 | [AS9002](https://asrank.caida.org/asns/9002) (51%) |


### April 2025

Chokepoint coverage: **28.9%** of international tests traverse the single most-used transit AS (AS9498), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.478$, top operator AS9498 carries 68.0% of tests (35,453 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.490$, top operator AS9498 carries 69.0% of tests (35,825 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.595$, top operator AS9498 carries 76.5% of tests (38,344 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 17,850 | 28.9% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 8,792 | 14.3% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 7,759 | 12.6% |
| 4 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 4,011 | 6.5% |
| 5 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,765 | 4.5% |
| 6 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 2,530 | 4.1% |
| 7 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 2,162 | 3.5% |
| 8 | [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | KZ | 1,865 | 3.0% |
| 9 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 1,715 | 2.8% |
| 10 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 1,696 | 2.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8200](https://asrank.caida.org/asns/8200) (Uplink LLC) | 11 | 0.60 | [AS9498](https://asrank.caida.org/asns/9498) (73%) |
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 274 | 0.76 | [AS9498](https://asrank.caida.org/asns/9498) (86%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 11,451 | 0.69 | [AS9498](https://asrank.caida.org/asns/9498) (72%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 33,972 | 0.69 | [AS3257](https://asrank.caida.org/asns/3257) (0%) |
| [AS16276](https://asrank.caida.org/asns/16276) (OVH SAS) | 132 | 1.00 | [AS15830](https://asrank.caida.org/asns/15830) (5%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 1,003 | 0.70 | [AS35168](https://asrank.caida.org/asns/35168) (81%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 876 | 0.43 | [AS9498](https://asrank.caida.org/asns/9498) (52%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 46 | 0.69 | [AS9498](https://asrank.caida.org/asns/9498) (80%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 129 | 0.65 | [AS41798](https://asrank.caida.org/asns/41798) (78%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 147 | 0.99 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 86 | 0.68 | [AS9498](https://asrank.caida.org/asns/9498) (81%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 6,974 | 0.67 | [AS9498](https://asrank.caida.org/asns/9498) (81%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 1,222 | 0.34 | [AS9498](https://asrank.caida.org/asns/9498) (43%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 818 | 0.40 | [AS9198](https://asrank.caida.org/asns/9198) (44%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 82 | 0.54 | [AS9498](https://asrank.caida.org/asns/9498) (65%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 637 | 0.34 | [AS3216](https://asrank.caida.org/asns/3216) (40%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 192 | 0.81 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 69 | 0.82 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 1,612 | 0.63 | [AS9498](https://asrank.caida.org/asns/9498) (78%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 59 | 0.70 | [AS9498](https://asrank.caida.org/asns/9498) (81%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 53 | 0.60 | [AS9498](https://asrank.caida.org/asns/9498) (75%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,436 | 0.49 | [AS35168](https://asrank.caida.org/asns/35168) (67%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 7 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 43 | 0.62 | [AS9498](https://asrank.caida.org/asns/9498) (77%) |
| [AS211160](https://asrank.caida.org/asns/211160) (Dalsvyaz Ltd.) | 214 | 0.55 | [AS3216](https://asrank.caida.org/asns/3216) (70%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 80 | 0.59 | [AS9498](https://asrank.caida.org/asns/9498) (75%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 54 | 0.52 | [AS9498](https://asrank.caida.org/asns/9498) (67%) |


### May 2025

Chokepoint coverage: **28.5%** of international tests traverse the single most-used transit AS (AS9498), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.633$, top operator AS9498 carries 79.1% of tests (43,544 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.653$, top operator AS9498 carries 80.4% of tests (43,927 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.811$, top operator AS9498 carries 90.0% of tests (46,494 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 19,380 | 28.5% |
| 2 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 9,055 | 13.3% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 7,124 | 10.5% |
| 4 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 3,315 | 4.9% |
| 5 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 3,095 | 4.5% |
| 6 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,936 | 4.3% |
| 7 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 2,203 | 3.2% |
| 8 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 1,570 | 2.3% |
| 9 | [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | KZ | 1,067 | 1.6% |
| 10 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,011 | 1.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 168 | 0.99 | [AS9498](https://asrank.caida.org/asns/9498) (99%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 13,043 | 0.84 | [AS9498](https://asrank.caida.org/asns/9498) (72%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 39,884 | 0.72 | [AS1299](https://asrank.caida.org/asns/1299) (0%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 1,175 | 0.85 | [AS35168](https://asrank.caida.org/asns/35168) (91%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 646 | 0.49 | [AS9498](https://asrank.caida.org/asns/9498) (52%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 90 | 0.98 | [AS9498](https://asrank.caida.org/asns/9498) (99%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 359 | 0.45 | [AS41798](https://asrank.caida.org/asns/41798) (21%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 52 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 47 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS41007](https://asrank.caida.org/asns/41007) (CTC ASTANA LTD) | 71 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 6,283 | 0.90 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 1,203 | 0.44 | [AS9498](https://asrank.caida.org/asns/9498) (54%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 1,098 | 0.52 | [AS9198](https://asrank.caida.org/asns/9198) (57%) |
| [AS51878](https://asrank.caida.org/asns/51878) (TOO "IK-Broker") | 5 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 44 | 0.91 | [AS9498](https://asrank.caida.org/asns/9498) (95%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 14 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 468 | 0.95 | [AS20485](https://asrank.caida.org/asns/20485) (97%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 254 | 0.95 | [AS9498](https://asrank.caida.org/asns/9498) (97%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 35 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 1,751 | 0.91 | [AS9498](https://asrank.caida.org/asns/9498) (95%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 75 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 74 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,091 | 0.36 | [AS35168](https://asrank.caida.org/asns/35168) (46%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 17 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 36 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 54 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### June 2025

Chokepoint coverage: **20.7%** of international tests traverse the single most-used transit AS (AS9498), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.593$, top operator AS9498 carries 76.4% of tests (35,386 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.625$, top operator AS9498 carries 78.6% of tests (35,752 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.774$, top operator AS9498 carries 87.8% of tests (37,096 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 10,073 | 20.7% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 4,244 | 8.7% |
| 3 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 4,198 | 8.6% |
| 4 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 2,912 | 6.0% |
| 5 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 1,552 | 3.2% |
| 6 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,501 | 3.1% |
| 7 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 1,307 | 2.7% |
| 8 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 753 | 1.6% |
| 9 | [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | KZ | 731 | 1.5% |
| 10 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 595 | 1.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 99 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 6,683 | 0.74 | [AS9498](https://asrank.caida.org/asns/9498) (68%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 33,876 | 0.48 | [AS1299](https://asrank.caida.org/asns/1299) (0%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 380 | 0.78 | [AS35168](https://asrank.caida.org/asns/35168) (88%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 710 | 0.38 | [AS3216](https://asrank.caida.org/asns/3216) (44%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 22 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 218 | 1.00 | [AS31133](https://asrank.caida.org/asns/31133) (33%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 22 | 0.57 | [AS9498](https://asrank.caida.org/asns/9498) (68%) |
| [AS41007](https://asrank.caida.org/asns/41007) (CTC ASTANA LTD) | 7 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 3,557 | 0.90 | [AS9498](https://asrank.caida.org/asns/9498) (94%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 522 | 0.42 | [AS9498](https://asrank.caida.org/asns/9498) (44%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 324 | 0.60 | [AS9198](https://asrank.caida.org/asns/9198) (73%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 36 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 16 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 207 | 0.94 | [AS20485](https://asrank.caida.org/asns/20485) (97%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 126 | 0.97 | [AS9498](https://asrank.caida.org/asns/9498) (98%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 1,065 | 0.91 | [AS9498](https://asrank.caida.org/asns/9498) (95%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 11 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 14 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 641 | 0.44 | [AS35168](https://asrank.caida.org/asns/35168) (60%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 14 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 14 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |


### July 2025

Chokepoint coverage: **48.6%** of international tests traverse the single most-used transit AS (AS9498), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.446$, top operator AS9498 carries 64.5% of tests (2,227 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.480$, top operator AS9498 carries 67.1% of tests (2,497 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.764$, top operator AS9498 carries 87.2% of tests (4,006 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 4,401 | 48.6% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,900 | 21.0% |
| 3 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 1,870 | 20.7% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,050 | 11.6% |
| 5 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 915 | 10.1% |
| 6 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 835 | 9.2% |
| 7 | [AS41798](https://asrank.caida.org/asns/41798) | JSC Transtelecom | KZ | 606 | 6.7% |
| 8 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 535 | 5.9% |
| 9 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 498 | 5.5% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 454 | 5.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 2,796 | 0.49 | [AS9498](https://asrank.caida.org/asns/9498) (48%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,166 | 0.90 | [AS9498](https://asrank.caida.org/asns/9498) (20%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 483 | 0.94 | [AS35168](https://asrank.caida.org/asns/35168) (96%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 331 | 0.36 | [AS9498](https://asrank.caida.org/asns/9498) (49%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 76 | 1.00 | [AS3216](https://asrank.caida.org/asns/3216) (5%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 27 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,286 | 0.97 | [AS9498](https://asrank.caida.org/asns/9498) (99%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 244 | 0.47 | [AS3216](https://asrank.caida.org/asns/3216) (52%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 264 | 0.77 | [AS9198](https://asrank.caida.org/asns/9198) (87%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 40 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 167 | 0.73 | [AS20485](https://asrank.caida.org/asns/20485) (84%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 76 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 13 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 814 | 0.85 | [AS9498](https://asrank.caida.org/asns/9498) (92%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 16 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 69 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 176 | 0.47 | [AS35168](https://asrank.caida.org/asns/35168) (62%) |


### August 2025

Chokepoint coverage: **59.8%** of international tests traverse the single most-used transit AS (AS9498), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.433$, top operator AS9498 carries 64.6% of tests (411 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.449$, top operator AS9498 carries 65.9% of tests (511 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.568$, top operator AS9498 carries 74.6% of tests (1,092 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 3,299 | 59.8% |
| 2 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,481 | 26.9% |
| 3 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 1,399 | 25.4% |
| 4 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,135 | 20.6% |
| 5 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 751 | 13.6% |
| 6 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 676 | 12.3% |
| 7 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 561 | 10.2% |
| 8 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 400 | 7.3% |
| 9 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 374 | 6.8% |
| 10 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 333 | 6.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 17 | 0.56 | [AS20485](https://asrank.caida.org/asns/20485) (59%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 1,793 | 0.48 | [AS9498](https://asrank.caida.org/asns/9498) (56%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 651 | 0.63 | [AS9498](https://asrank.caida.org/asns/9498) (69%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 192 | 0.69 | [AS35168](https://asrank.caida.org/asns/35168) (81%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 295 | 0.32 | [AS3216](https://asrank.caida.org/asns/3216) (37%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 17 | 0.71 | [AS9498](https://asrank.caida.org/asns/9498) (82%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 15 | 0.00 | direct |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 10 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 11 | 0.50 | [AS41798](https://asrank.caida.org/asns/41798) (55%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,170 | 0.68 | [AS9498](https://asrank.caida.org/asns/9498) (79%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 229 | 0.39 | [AS9498](https://asrank.caida.org/asns/9498) (54%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 111 | 0.45 | [AS9198](https://asrank.caida.org/asns/9198) (49%) |
| [AS51878](https://asrank.caida.org/asns/51878) (TOO "IK-Broker") | 6 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 42 | 0.79 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 116 | 0.98 | [AS20485](https://asrank.caida.org/asns/20485) (96%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 77 | 0.77 | [AS9498](https://asrank.caida.org/asns/9498) (87%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 5 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 459 | 0.69 | [AS9498](https://asrank.caida.org/asns/9498) (83%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 9 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 6 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 264 | 0.34 | [AS35168](https://asrank.caida.org/asns/35168) (46%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 15 | 1.00 | [AS9198](https://asrank.caida.org/asns/9198) (100%) |


### September 2025

Chokepoint coverage: **30.1%** of international tests traverse the single most-used transit AS (AS64049), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.156$, top operator AS64049 carries 32.7% of tests (839 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.167$, top operator AS64049 carries 33.9% of tests (1,192 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.177$, top operator AS64049 carries 35.0% of tests (1,488 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS64049](https://asrank.caida.org/asns/64049) | Reliance Jio Infocomm Singapo. | SG | 3,221 | 30.1% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 2,143 | 20.0% |
| 3 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 1,905 | 17.8% |
| 4 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,788 | 16.7% |
| 5 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,368 | 12.8% |
| 6 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 1,189 | 11.1% |
| 7 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1,113 | 10.4% |
| 8 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 967 | 9.0% |
| 9 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 941 | 8.8% |
| 10 | [AS41095](https://asrank.caida.org/asns/41095) | IPTP Networks | GB | 703 | 6.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 34 | 0.22 | [AS20485](https://asrank.caida.org/asns/20485) (38%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 3,271 | 0.26 | [AS64049](https://asrank.caida.org/asns/64049) (32%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,154 | 0.34 | [AS1299](https://asrank.caida.org/asns/1299) (41%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 27 | 0.43 | [AS35168](https://asrank.caida.org/asns/35168) (63%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 377 | 0.21 | [AS3216](https://asrank.caida.org/asns/3216) (30%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 40 | 0.19 | [AS64049](https://asrank.caida.org/asns/64049) (28%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 34 | 0.63 | [AS3216](https://asrank.caida.org/asns/3216) (59%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 6 | 0.50 | [AS41798](https://asrank.caida.org/asns/41798) (50%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 2,515 | 0.24 | [AS64049](https://asrank.caida.org/asns/64049) (34%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 425 | 0.19 | [AS6939](https://asrank.caida.org/asns/6939) (27%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 189 | 0.22 | [AS64049](https://asrank.caida.org/asns/64049) (38%) |
| [AS51878](https://asrank.caida.org/asns/51878) (TOO "IK-Broker") | 26 | 0.31 | [AS64049](https://asrank.caida.org/asns/64049) (46%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 81 | 0.52 | [AS41798](https://asrank.caida.org/asns/41798) (65%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 18 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 87 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 111 | 0.21 | [AS64049](https://asrank.caida.org/asns/64049) (32%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 578 | 0.19 | [AS64049](https://asrank.caida.org/asns/64049) (34%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 11 | 0.29 | [AS64049](https://asrank.caida.org/asns/64049) (45%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 648 | 0.17 | [AS35168](https://asrank.caida.org/asns/35168) (28%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 60 | 0.26 | [AS64049](https://asrank.caida.org/asns/64049) (38%) |


### October 2025

Chokepoint coverage: **69.0%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.562$, top operator AS38193 carries 74.4% of tests (618 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.645$, top operator AS38193 carries 80.0% of tests (1,171 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.746$, top operator AS38193 carries 86.2% of tests (1,701 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 5,879 | 69.0% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 3,397 | 39.9% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 3,006 | 35.3% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,447 | 17.0% |
| 5 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 1,395 | 16.4% |
| 6 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 1,327 | 15.6% |
| 7 | [AS6762](https://asrank.caida.org/asns/6762) | Telecom Italia Sparkle | IT | 1,142 | 13.4% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 1,102 | 12.9% |
| 9 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 1,091 | 12.8% |
| 10 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 982 | 11.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 60 | 0.70 | [AS20485](https://asrank.caida.org/asns/20485) (82%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 3,077 | 0.58 | [AS38193](https://asrank.caida.org/asns/38193) (66%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,402 | 0.90 | [AS38193](https://asrank.caida.org/asns/38193) (86%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 92 | 1.00 | [AS35168](https://asrank.caida.org/asns/35168) (99%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 294 | 0.47 | [AS38193](https://asrank.caida.org/asns/38193) (53%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 16 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 90 | 0.49 | [AS3216](https://asrank.caida.org/asns/3216) (51%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 9 | 0.80 | [AS45204](https://asrank.caida.org/asns/45204) (89%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,665 | 0.92 | [AS38193](https://asrank.caida.org/asns/38193) (90%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 301 | 0.34 | [AS38193](https://asrank.caida.org/asns/38193) (45%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 218 | 0.47 | [AS38193](https://asrank.caida.org/asns/38193) (63%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 81 | 0.98 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 17 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 104 | 0.98 | [AS20485](https://asrank.caida.org/asns/20485) (99%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 78 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 345 | 0.93 | [AS38193](https://asrank.caida.org/asns/38193) (96%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 14 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 5 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS202527](https://asrank.caida.org/asns/202527) (AOREL TECHNOLOGY INVESTM.) | 10 | 0.56 | [AS3216](https://asrank.caida.org/asns/3216) (40%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 577 | 0.34 | [AS35168](https://asrank.caida.org/asns/35168) (51%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 64 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### November 2025

Chokepoint coverage: **53.7%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.359$, top operator AS38193 carries 57.5% of tests (409 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.426$, top operator AS38193 carries 63.3% of tests (927 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.584$, top operator AS38193 carries 75.4% of tests (1,759 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 3,282 | 53.7% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 2,185 | 35.7% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1,406 | 23.0% |
| 4 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,239 | 20.3% |
| 5 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 1,024 | 16.8% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 956 | 15.6% |
| 7 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 931 | 15.2% |
| 8 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 920 | 15.0% |
| 9 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 790 | 12.9% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 699 | 11.4% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 35 | 0.50 | [AS20485](https://asrank.caida.org/asns/20485) (54%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 2,105 | 0.40 | [AS38193](https://asrank.caida.org/asns/38193) (46%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 750 | 0.88 | [AS38193](https://asrank.caida.org/asns/38193) (92%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 29 | 1.00 | [AS35168](https://asrank.caida.org/asns/35168) (100%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 401 | 0.58 | [AS9198](https://asrank.caida.org/asns/9198) (70%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 17 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 70 | 0.43 | [AS31133](https://asrank.caida.org/asns/31133) (49%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,033 | 0.91 | [AS38193](https://asrank.caida.org/asns/38193) (89%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 327 | 0.28 | [AS3216](https://asrank.caida.org/asns/3216) (37%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 70 | 0.65 | [AS38193](https://asrank.caida.org/asns/38193) (77%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 12 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 14 | 0.87 | [AS41798](https://asrank.caida.org/asns/41798) (93%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 64 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 45 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 7 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 165 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 6 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 923 | 0.37 | [AS35168](https://asrank.caida.org/asns/35168) (57%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 32 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### December 2025

Chokepoint coverage: **70.5%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.569$, top operator AS38193 carries 74.7% of tests (731 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.625$, top operator AS38193 carries 78.4% of tests (1,305 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.729$, top operator AS38193 carries 84.9% of tests (2,194 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 9,111 | 70.5% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 4,599 | 35.6% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 3,984 | 30.8% |
| 4 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,638 | 20.4% |
| 5 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 2,614 | 20.2% |
| 6 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 2,405 | 18.6% |
| 7 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,677 | 13.0% |
| 8 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1,468 | 11.4% |
| 9 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 1,454 | 11.3% |
| 10 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1,248 | 9.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 65 | 0.57 | [AS38193](https://asrank.caida.org/asns/38193) (69%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 4,279 | 0.52 | [AS38193](https://asrank.caida.org/asns/38193) (64%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,079 | 0.81 | [AS38193](https://asrank.caida.org/asns/38193) (89%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 52 | 0.59 | [AS38193](https://asrank.caida.org/asns/38193) (71%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 716 | 0.50 | [AS38193](https://asrank.caida.org/asns/38193) (57%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 36 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 108 | 0.90 | [AS31133](https://asrank.caida.org/asns/31133) (81%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 10 | 1.00 | [AS45204](https://asrank.caida.org/asns/45204) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 2,934 | 0.91 | [AS38193](https://asrank.caida.org/asns/38193) (84%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 390 | 0.38 | [AS38193](https://asrank.caida.org/asns/38193) (55%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 101 | 0.85 | [AS38193](https://asrank.caida.org/asns/38193) (92%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 60 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 9 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 72 | 0.95 | [AS20485](https://asrank.caida.org/asns/20485) (97%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 131 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 138 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 34 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 489 | 0.91 | [AS38193](https://asrank.caida.org/asns/38193) (95%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 42 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,074 | 0.37 | [AS35168](https://asrank.caida.org/asns/35168) (53%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 18 | 1.00 | [AS9198](https://asrank.caida.org/asns/9198) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 76 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### January 2026

Chokepoint coverage: **63.6%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.495$, top operator AS38193 carries 69.4% of tests (1,038 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.575$, top operator AS38193 carries 75.2% of tests (1,903 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.662$, top operator AS38193 carries 80.8% of tests (2,634 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 7,885 | 63.6% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 5,510 | 44.5% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 4,973 | 40.1% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,777 | 22.4% |
| 5 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 2,228 | 18.0% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,132 | 17.2% |
| 7 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 1,986 | 16.0% |
| 8 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,804 | 14.6% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,081 | 8.7% |
| 10 | [AS45204](https://asrank.caida.org/asns/45204) | Gemnet | MN | 770 | 6.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 102 | 0.52 | [AS38193](https://asrank.caida.org/asns/38193) (59%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 4,093 | 0.45 | [AS38193](https://asrank.caida.org/asns/38193) (55%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,956 | 0.75 | [AS38193](https://asrank.caida.org/asns/38193) (86%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 24 | 0.92 | [AS38193](https://asrank.caida.org/asns/38193) (96%) |
| [AS25548](https://asrank.caida.org/asns/25548) (SCS-Telecom Ltd.) | 5 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 735 | 0.50 | [AS38193](https://asrank.caida.org/asns/38193) (62%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 43 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 67 | 0.79 | [AS31133](https://asrank.caida.org/asns/31133) (55%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 2,613 | 0.78 | [AS38193](https://asrank.caida.org/asns/38193) (73%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 401 | 0.38 | [AS38193](https://asrank.caida.org/asns/38193) (56%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 103 | 0.60 | [AS9198](https://asrank.caida.org/asns/9198) (73%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 55 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS58172](https://asrank.caida.org/asns/58172) (TOO Open WiFi Corporation) | 16 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 41 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 123 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 234 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 26 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 453 | 0.81 | [AS38193](https://asrank.caida.org/asns/38193) (90%) |
| [AS201179](https://asrank.caida.org/asns/201179) (Vaudevile s.r.o.) | 20 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,090 | 0.32 | [AS35168](https://asrank.caida.org/asns/35168) (49%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 114 | 1.00 | [AS9198](https://asrank.caida.org/asns/9198) (100%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 16 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 57 | 0.87 | [AS38193](https://asrank.caida.org/asns/38193) (93%) |


### February 2026

Chokepoint coverage: **69.3%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.566$, top operator AS38193 carries 74.6% of tests (1,008 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.661$, top operator AS38193 carries 80.9% of tests (2,029 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.742$, top operator AS38193 carries 85.8% of tests (2,727 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 9,831 | 69.3% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 6,606 | 46.6% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 6,048 | 42.7% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 3,689 | 26.0% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,997 | 21.1% |
| 6 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 2,626 | 18.5% |
| 7 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 2,413 | 17.0% |
| 8 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,789 | 12.6% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,301 | 9.2% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 968 | 6.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 81 | 0.51 | [AS38193](https://asrank.caida.org/asns/38193) (57%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 4,523 | 0.52 | [AS38193](https://asrank.caida.org/asns/38193) (61%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,509 | 0.87 | [AS38193](https://asrank.caida.org/asns/38193) (93%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 38 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 822 | 0.51 | [AS38193](https://asrank.caida.org/asns/38193) (60%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 56 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 80 | 0.00 | direct |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 23 | 0.58 | [AS38193](https://asrank.caida.org/asns/38193) (70%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 2,752 | 0.88 | [AS38193](https://asrank.caida.org/asns/38193) (82%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 454 | 0.38 | [AS38193](https://asrank.caida.org/asns/38193) (58%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 231 | 0.49 | [AS9198](https://asrank.caida.org/asns/9198) (56%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 71 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 30 | 0.94 | [AS41798](https://asrank.caida.org/asns/41798) (97%) |
| [AS58172](https://asrank.caida.org/asns/58172) (TOO Open WiFi Corporation) | 5 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 29 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 160 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 131 | 0.98 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 19 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 585 | 0.89 | [AS38193](https://asrank.caida.org/asns/38193) (94%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,350 | 0.32 | [AS35168](https://asrank.caida.org/asns/35168) (46%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 65 | 0.48 | [AS9198](https://asrank.caida.org/asns/9198) (58%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 38 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 55 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 65 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### March 2026

Chokepoint coverage: **72.6%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.580$, top operator AS38193 carries 75.4% of tests (411 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.713$, top operator AS38193 carries 84.1% of tests (1,495 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.798$, top operator AS38193 carries 89.1% of tests (2,018 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 7,902 | 72.6% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 5,012 | 46.0% |
| 3 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 4,623 | 42.5% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,709 | 24.9% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,340 | 21.5% |
| 6 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 2,178 | 20.0% |
| 7 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 2,168 | 19.9% |
| 8 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 2,026 | 18.6% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,497 | 13.7% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 944 | 8.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 22 | 0.76 | [AS38193](https://asrank.caida.org/asns/38193) (86%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 3,293 | 0.53 | [AS38193](https://asrank.caida.org/asns/38193) (63%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,552 | 0.99 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 130 | 0.50 | [AS35168](https://asrank.caida.org/asns/35168) (48%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 821 | 0.54 | [AS38193](https://asrank.caida.org/asns/38193) (65%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 32 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 38 | 0.44 | [AS3216](https://asrank.caida.org/asns/3216) (37%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 49 | 0.35 | [AS41798](https://asrank.caida.org/asns/41798) (49%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 2,152 | 0.97 | [AS38193](https://asrank.caida.org/asns/38193) (96%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 6 | 0.72 | [AS38193](https://asrank.caida.org/asns/38193) (83%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 201 | 0.80 | [AS38193](https://asrank.caida.org/asns/38193) (90%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 64 | 0.60 | [AS38193](https://asrank.caida.org/asns/38193) (73%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 7 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 8 | 0.78 | [AS41798](https://asrank.caida.org/asns/41798) (88%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 7 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 176 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 152 | 0.84 | [AS38193](https://asrank.caida.org/asns/38193) (91%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 573 | 0.99 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 22 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,511 | 0.29 | [AS35168](https://asrank.caida.org/asns/35168) (46%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 12 | 0.62 | [AS31133](https://asrank.caida.org/asns/31133) (75%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 55 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### April 2026

Chokepoint coverage: **74.5%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.600$, top operator AS38193 carries 76.9% of tests (364 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.722$, top operator AS38193 carries 84.7% of tests (1,400 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.785$, top operator AS38193 carries 88.3% of tests (1,821 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 8,640 | 74.5% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 5,819 | 50.2% |
| 3 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 5,728 | 49.4% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 3,490 | 30.1% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2,403 | 20.7% |
| 6 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 1,981 | 17.1% |
| 7 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 1,893 | 16.3% |
| 8 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,849 | 15.9% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,384 | 11.9% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 982 | 8.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 19 | 0.61 | [AS20485](https://asrank.caida.org/asns/20485) (74%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 3,509 | 0.55 | [AS38193](https://asrank.caida.org/asns/38193) (66%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 2,451 | 0.95 | [AS38193](https://asrank.caida.org/asns/38193) (98%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 70 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (94%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 867 | 0.55 | [AS38193](https://asrank.caida.org/asns/38193) (66%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 30 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 14 | 0.00 | direct |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,830 | 0.95 | [AS38193](https://asrank.caida.org/asns/38193) (94%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 19 | 0.90 | [AS38193](https://asrank.caida.org/asns/38193) (95%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 274 | 0.40 | [AS38193](https://asrank.caida.org/asns/38193) (60%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 116 | 0.48 | [AS9198](https://asrank.caida.org/asns/9198) (51%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 75 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 12 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS59443](https://asrank.caida.org/asns/59443) (Baynur and P Ltd.) | 8 | 1.00 | [AS20485](https://asrank.caida.org/asns/20485) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 147 | 0.99 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 118 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 17 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 554 | 0.97 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,400 | 0.31 | [AS35168](https://asrank.caida.org/asns/35168) (46%) |
| [AS207333](https://asrank.caida.org/asns/207333) (LLP "Kompaniya Hoster.KZ") | 5 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 8 | 0.47 | [AS1299](https://asrank.caida.org/asns/1299) (62%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 10 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 12 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 29 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### May 2026

Chokepoint coverage: **75.5%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.615$, top operator AS38193 carries 77.9% of tests (256 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.742$, top operator AS38193 carries 85.9% of tests (1,021 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.793$, top operator AS38193 carries 88.8% of tests (1,264 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 6,394 | 75.5% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 4,789 | 56.6% |
| 3 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 3,603 | 42.6% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 3,115 | 36.8% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,331 | 15.7% |
| 6 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 1,310 | 15.5% |
| 7 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 1,128 | 13.3% |
| 8 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 926 | 10.9% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 819 | 9.7% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 573 | 6.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 20 | 0.39 | [AS3216](https://asrank.caida.org/asns/3216) (45%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 2,650 | 0.56 | [AS38193](https://asrank.caida.org/asns/38193) (67%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,848 | 0.93 | [AS38193](https://asrank.caida.org/asns/38193) (96%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 42 | 0.76 | [AS38193](https://asrank.caida.org/asns/38193) (29%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 530 | 0.56 | [AS38193](https://asrank.caida.org/asns/38193) (68%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 38 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 170 | 0.67 | [AS38193](https://asrank.caida.org/asns/38193) (81%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 27 | 1.00 | [AS35168](https://asrank.caida.org/asns/35168) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,041 | 0.92 | [AS38193](https://asrank.caida.org/asns/38193) (95%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 31 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 220 | 0.53 | [AS38193](https://asrank.caida.org/asns/38193) (71%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 214 | 0.50 | [AS9198](https://asrank.caida.org/asns/9198) (50%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 88 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 21 | 1.00 | [AS41798](https://asrank.caida.org/asns/41798) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 121 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 66 | 0.97 | [AS38193](https://asrank.caida.org/asns/38193) (98%) |
| [AS200218](https://asrank.caida.org/asns/200218) (Tvoy Novy Telecom LLP) | 16 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 361 | 0.93 | [AS38193](https://asrank.caida.org/asns/38193) (96%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 863 | 0.30 | [AS35168](https://asrank.caida.org/asns/35168) (41%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 22 | 0.65 | [AS31133](https://asrank.caida.org/asns/31133) (77%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 28 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 49 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### June 2026

Chokepoint coverage: **62.6%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.445$, top operator AS38193 carries 64.8% of tests (150 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.634$, top operator AS38193 carries 78.8% of tests (920 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.715$, top operator AS38193 carries 83.8% of tests (1,131 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 2,792 | 62.6% |
| 2 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 2,071 | 46.4% |
| 3 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 1,522 | 34.1% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 1,401 | 31.4% |
| 5 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 776 | 17.4% |
| 6 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 554 | 12.4% |
| 7 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 520 | 11.7% |
| 8 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 513 | 11.5% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 490 | 11.0% |
| 10 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 382 | 8.6% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 1,466 | 0.36 | [AS38193](https://asrank.caida.org/asns/38193) (43%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 931 | 0.97 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 16 | 1.00 | [AS35168](https://asrank.caida.org/asns/35168) (12%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 357 | 0.53 | [AS38193](https://asrank.caida.org/asns/38193) (63%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 30 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 36 | 1.00 | [AS35168](https://asrank.caida.org/asns/35168) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 304 | 0.85 | [AS38193](https://asrank.caida.org/asns/38193) (89%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 15 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 103 | 0.37 | [AS45204](https://asrank.caida.org/asns/45204) (52%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 100 | 0.84 | [AS9198](https://asrank.caida.org/asns/9198) (91%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 82 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 157 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 315 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 497 | 0.37 | [AS35168](https://asrank.caida.org/asns/35168) (55%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 36 | 0.58 | [AS31133](https://asrank.caida.org/asns/31133) (69%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 5 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 9 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### July 2026

Chokepoint coverage: **59.5%** of international tests traverse the single most-used transit AS (AS38193), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.364$, top operator AS38193 carries 58.2% of tests (16 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.481$, top operator AS38193 carries 67.9% of tests (453 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.517$, top operator AS38193 carries 70.5% of tests (549 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 1,829 | 59.5% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 1,414 | 46.0% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1,369 | 44.5% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 954 | 31.0% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 495 | 16.1% |
| 6 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 464 | 15.1% |
| 7 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 380 | 12.4% |
| 8 | [AS60299](https://asrank.caida.org/asns/60299) | Mezhdugorodnyaya Mezhdunarodn. | RU | 332 | 10.8% |
| 9 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 320 | 10.4% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 240 | 7.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 800 | 0.36 | [AS38193](https://asrank.caida.org/asns/38193) (49%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 457 | 0.68 | [AS38193](https://asrank.caida.org/asns/38193) (81%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 291 | 0.34 | [AS3216](https://asrank.caida.org/asns/3216) (42%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 12 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 345 | 0.53 | [AS38193](https://asrank.caida.org/asns/38193) (69%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 125 | 0.17 | [AS38193](https://asrank.caida.org/asns/38193) (23%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 65 | 0.54 | [AS9198](https://asrank.caida.org/asns/9198) (71%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 96 | 0.98 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 119 | 0.98 | [AS38193](https://asrank.caida.org/asns/38193) (99%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 6 | 0.56 | [AS35168](https://asrank.caida.org/asns/35168) (67%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 372 | 0.95 | [AS38193](https://asrank.caida.org/asns/38193) (98%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 338 | 0.26 | [AS35168](https://asrank.caida.org/asns/35168) (43%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 31 | 0.87 | [AS31133](https://asrank.caida.org/asns/31133) (84%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 10 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 6 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |


### August 2026

Chokepoint coverage: **47.6%** of international tests traverse the single most-used transit AS (AS50482), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.242$, top operator AS38193 carries 44.1% of tests (524 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.348$, top operator AS38193 carries 54.8% of tests (1,631 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.326$, top operator AS38193 carries 52.5% of tests (1,725 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 3,807 | 47.6% |
| 2 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 3,564 | 44.5% |
| 3 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 3,496 | 43.7% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,145 | 26.8% |
| 5 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1,067 | 13.3% |
| 6 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 957 | 12.0% |
| 7 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 717 | 9.0% |
| 8 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 510 | 6.4% |
| 9 | [AS12389](https://asrank.caida.org/asns/12389) | Rostelecom | RU | 498 | 6.2% |
| 10 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 487 | 6.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 15 | 0.88 | [AS38193](https://asrank.caida.org/asns/38193) (93%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 2,654 | 0.24 | [AS38193](https://asrank.caida.org/asns/38193) (30%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,212 | 0.61 | [AS38193](https://asrank.caida.org/asns/38193) (77%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 428 | 0.26 | [AS3216](https://asrank.caida.org/asns/3216) (40%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 76 | 0.68 | [AS38193](https://asrank.caida.org/asns/38193) (82%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 342 | 0.55 | [AS3216](https://asrank.caida.org/asns/3216) (72%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 58 | 0.48 | [AS35168](https://asrank.caida.org/asns/35168) (60%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 37 | 0.95 | [AS3216](https://asrank.caida.org/asns/3216) (97%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 986 | 0.40 | [AS38193](https://asrank.caida.org/asns/38193) (35%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 6 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 200 | 0.17 | [AS131471](https://asrank.caida.org/asns/131471) (28%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 235 | 0.31 | [AS38193](https://asrank.caida.org/asns/38193) (47%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 129 | 0.83 | [AS38193](https://asrank.caida.org/asns/38193) (91%) |
| [AS58289](https://asrank.caida.org/asns/58289) (LTD Luis+Povoljie) | 5 | 0.68 | [AS9498](https://asrank.caida.org/asns/9498) (80%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 158 | 0.80 | [AS38193](https://asrank.caida.org/asns/38193) (89%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 118 | 0.38 | [AS131471](https://asrank.caida.org/asns/131471) (57%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 424 | 0.80 | [AS38193](https://asrank.caida.org/asns/38193) (89%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 40 | 0.77 | [AS38193](https://asrank.caida.org/asns/38193) (88%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 766 | 0.20 | [AS35168](https://asrank.caida.org/asns/35168) (38%) |
| [AS208077](https://asrank.caida.org/asns/208077) (AS) | 31 | 0.49 | [AS31133](https://asrank.caida.org/asns/31133) (58%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 18 | 1.00 | [AS38193](https://asrank.caida.org/asns/38193) (100%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 29 | 0.66 | [AS38193](https://asrank.caida.org/asns/38193) (79%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 24 | 0.48 | [AS38193](https://asrank.caida.org/asns/38193) (58%) |


### September 2026

Chokepoint coverage: **52.4%** of international tests traverse the single most-used transit AS (AS9498), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.352$, top operator AS9498 carries 56.8% of tests (721 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.549$, top operator AS9498 carries 73.3% of tests (2,659 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.574$, top operator AS9498 carries 75.0% of tests (2,809 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 4,896 | 52.4% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 4,131 | 44.2% |
| 3 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,182 | 23.4% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 2,015 | 21.6% |
| 5 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 1,744 | 18.7% |
| 6 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,419 | 15.2% |
| 7 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,338 | 14.3% |
| 8 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 866 | 9.3% |
| 9 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 834 | 8.9% |
| 10 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 808 | 8.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 44 | 0.91 | [AS9498](https://asrank.caida.org/asns/9498) (95%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 3,116 | 0.39 | [AS9498](https://asrank.caida.org/asns/9498) (46%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,319 | 0.77 | [AS9498](https://asrank.caida.org/asns/9498) (87%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 110 | 0.72 | [AS9498](https://asrank.caida.org/asns/9498) (5%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 595 | 0.24 | [AS9498](https://asrank.caida.org/asns/9498) (36%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 73 | 0.76 | [AS9498](https://asrank.caida.org/asns/9498) (86%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 470 | 0.42 | [AS9498](https://asrank.caida.org/asns/9498) (57%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 28 | 0.81 | [AS9498](https://asrank.caida.org/asns/9498) (89%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 29 | 0.71 | [AS9498](https://asrank.caida.org/asns/9498) (83%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 987 | 0.73 | [AS9498](https://asrank.caida.org/asns/9498) (57%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 28 | 0.71 | [AS9498](https://asrank.caida.org/asns/9498) (82%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 156 | 0.27 | [AS9498](https://asrank.caida.org/asns/9498) (42%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 320 | 0.43 | [AS9498](https://asrank.caida.org/asns/9498) (47%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 57 | 0.69 | [AS9498](https://asrank.caida.org/asns/9498) (81%) |
| [AS58289](https://asrank.caida.org/asns/58289) (LTD Luis+Povoljie) | 16 | 0.78 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 67 | 0.89 | [AS9498](https://asrank.caida.org/asns/9498) (94%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 148 | 0.55 | [AS9498](https://asrank.caida.org/asns/9498) (61%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 229 | 0.82 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,435 | 0.31 | [AS35168](https://asrank.caida.org/asns/35168) (47%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 25 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 12 | 0.85 | [AS9498](https://asrank.caida.org/asns/9498) (92%) |
| [AS211028](https://asrank.caida.org/asns/211028) (Spetsavtomatikaservice) | 42 | 0.51 | [AS9498](https://asrank.caida.org/asns/9498) (57%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 10 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 8 | 0.62 | [AS9498](https://asrank.caida.org/asns/9498) (75%) |


### October 2026

Chokepoint coverage: **50.6%** of international tests traverse the single most-used transit AS (AS9498), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.354$, top operator AS9498 carries 57.4% of tests (1,047 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.482$, top operator AS9498 carries 68.2% of tests (2,271 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.491$, top operator AS9498 carries 68.7% of tests (2,318 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 4,458 | 50.6% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 3,467 | 39.3% |
| 3 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 1,898 | 21.5% |
| 4 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 1,896 | 21.5% |
| 5 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 1,427 | 16.2% |
| 6 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 1,220 | 13.8% |
| 7 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 1,206 | 13.7% |
| 8 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1,149 | 13.0% |
| 9 | [AS31133](https://asrank.caida.org/asns/31133) | MegaFon | RU | 1,024 | 11.6% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 921 | 10.5% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 69 | 0.82 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 2,856 | 0.42 | [AS9498](https://asrank.caida.org/asns/9498) (46%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,097 | 0.77 | [AS9498](https://asrank.caida.org/asns/9498) (87%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 126 | 0.52 | [AS9002](https://asrank.caida.org/asns/9002) (37%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 661 | 0.28 | [AS9498](https://asrank.caida.org/asns/9498) (45%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 60 | 0.72 | [AS9498](https://asrank.caida.org/asns/9498) (83%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 314 | 0.36 | [AS9498](https://asrank.caida.org/asns/9498) (52%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 37 | 0.60 | [AS9498](https://asrank.caida.org/asns/9498) (76%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 60 | 0.73 | [AS9498](https://asrank.caida.org/asns/9498) (85%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 1,147 | 0.46 | [AS9498](https://asrank.caida.org/asns/9498) (46%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 19 | 0.73 | [AS9498](https://asrank.caida.org/asns/9498) (84%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 177 | 0.38 | [AS9498](https://asrank.caida.org/asns/9498) (58%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 230 | 0.46 | [AS9498](https://asrank.caida.org/asns/9498) (52%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 56 | 0.68 | [AS9498](https://asrank.caida.org/asns/9498) (80%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 10 | 0.58 | [AS9498](https://asrank.caida.org/asns/9498) (70%) |
| [AS58289](https://asrank.caida.org/asns/58289) (LTD Luis+Povoljie) | 10 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 49 | 0.68 | [AS9498](https://asrank.caida.org/asns/9498) (80%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 101 | 0.60 | [AS9498](https://asrank.caida.org/asns/9498) (76%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 194 | 0.81 | [AS9498](https://asrank.caida.org/asns/9498) (89%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 8 | 0.78 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,345 | 0.27 | [AS35168](https://asrank.caida.org/asns/35168) (42%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 11 | 0.54 | [AS9498](https://asrank.caida.org/asns/9498) (64%) |
| [AS211028](https://asrank.caida.org/asns/211028) (Spetsavtomatikaservice) | 128 | 0.79 | [AS3216](https://asrank.caida.org/asns/3216) (88%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 26 | 0.64 | [AS9498](https://asrank.caida.org/asns/9498) (77%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 15 | 0.88 | [AS9498](https://asrank.caida.org/asns/9498) (93%) |


### November 2026

Chokepoint coverage: **54.2%** of international tests traverse the single most-used transit AS (AS9498), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.375$, top operator AS9498 carries 58.8% of tests (716 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.423$, top operator AS9498 carries 62.4% of tests (1,589 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.464$, top operator AS9498 carries 65.8% of tests (1,609 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS9498](https://asrank.caida.org/asns/9498) | Bharti Airtel Limited | IN | 4,924 | 54.2% |
| 2 | [AS50482](https://asrank.caida.org/asns/50482) | JSC Kazakhtelecom | KZ | 3,699 | 40.7% |
| 3 | [AS9198](https://asrank.caida.org/asns/9198) | JSC Kazakhtelecom | KZ | 2,671 | 29.4% |
| 4 | [AS9002](https://asrank.caida.org/asns/9002) | RETN | GB | 2,421 | 26.6% |
| 5 | [AS20485](https://asrank.caida.org/asns/20485) | TransTelecom | RU | 1,575 | 17.3% |
| 6 | [AS35168](https://asrank.caida.org/asns/35168) | TNS-Plus Core | KZ | 998 | 11.0% |
| 7 | [AS197556](https://asrank.caida.org/asns/197556) | TNS-Plus LLP | KZ | 979 | 10.8% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 924 | 10.2% |
| 9 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 817 | 9.0% |
| 10 | [AS21299](https://asrank.caida.org/asns/21299) | Kar-Tel LLC | KZ | 652 | 7.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8393](https://asrank.caida.org/asns/8393) ("ASTEL" JSC) | 81 | 0.86 | [AS9498](https://asrank.caida.org/asns/9498) (91%) |
| [AS9198](https://asrank.caida.org/asns/9198) (JSC Kazakhtelecom) | 2,891 | 0.44 | [AS9498](https://asrank.caida.org/asns/9498) (47%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 1,369 | 0.73 | [AS9498](https://asrank.caida.org/asns/9498) (84%) |
| [AS21299](https://asrank.caida.org/asns/21299) (Kar-Tel LLC) | 93 | 0.47 | [AS9002](https://asrank.caida.org/asns/9002) (62%) |
| [AS29355](https://asrank.caida.org/asns/29355) (Kcell JSC) | 694 | 0.26 | [AS9498](https://asrank.caida.org/asns/9498) (40%) |
| [AS29555](https://asrank.caida.org/asns/29555) (Mobile Telecom-Service L.) | 78 | 0.79 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS35104](https://asrank.caida.org/asns/35104) (JSC Kaztranscom) | 374 | 0.33 | [AS9498](https://asrank.caida.org/asns/9498) (42%) |
| [AS35566](https://asrank.caida.org/asns/35566) (Kar-Tel LLC) | 27 | 0.86 | [AS9498](https://asrank.caida.org/asns/9498) (93%) |
| [AS39824](https://asrank.caida.org/asns/39824) (JSC Alma Telecommunicati.) | 51 | 0.82 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |
| [AS41798](https://asrank.caida.org/asns/41798) (JSC Transtelecom) | 975 | 0.48 | [AS9498](https://asrank.caida.org/asns/9498) (64%) |
| [AS43873](https://asrank.caida.org/asns/43873) (AB GROUP LLC) | 23 | 0.84 | [AS9498](https://asrank.caida.org/asns/9498) (91%) |
| [AS48503](https://asrank.caida.org/asns/48503) (Tele2 Sverige AB) | 197 | 0.36 | [AS9498](https://asrank.caida.org/asns/9498) (57%) |
| [AS50482](https://asrank.caida.org/asns/50482) (JSC Kazakhtelecom) | 343 | 0.57 | [AS9198](https://asrank.caida.org/asns/9198) (71%) |
| [AS51997](https://asrank.caida.org/asns/51997) (LLP Asket) | 71 | 0.76 | [AS9498](https://asrank.caida.org/asns/9498) (86%) |
| [AS57013](https://asrank.caida.org/asns/57013) (Eurasia Star Ltd.) | 35 | 0.60 | [AS9498](https://asrank.caida.org/asns/9498) (74%) |
| [AS58289](https://asrank.caida.org/asns/58289) (LTD Luis+Povoljie) | 13 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS60757](https://asrank.caida.org/asns/60757) (Optinet LTD) | 61 | 0.80 | [AS9498](https://asrank.caida.org/asns/9498) (89%) |
| [AS197556](https://asrank.caida.org/asns/197556) (TNS-Plus LLP) | 123 | 0.57 | [AS9498](https://asrank.caida.org/asns/9498) (74%) |
| [AS200590](https://asrank.caida.org/asns/200590) (NLS Kazakhstan LLC) | 314 | 0.79 | [AS9498](https://asrank.caida.org/asns/9498) (88%) |
| [AS202293](https://asrank.caida.org/asns/202293) (D-Cloud LLC) | 14 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS206026](https://asrank.caida.org/asns/206026) (Kar-Tel LLC) | 1,103 | 0.43 | [AS9002](https://asrank.caida.org/asns/9002) (61%) |
| [AS208448](https://asrank.caida.org/asns/208448) (ttk-temirtau) | 23 | 0.66 | [AS9498](https://asrank.caida.org/asns/9498) (78%) |
| [AS208946](https://asrank.caida.org/asns/208946) (Sirius-2014 LLC) | 5 | 1.00 | [AS9498](https://asrank.caida.org/asns/9498) (100%) |
| [AS211028](https://asrank.caida.org/asns/211028) (Spetsavtomatikaservice) | 55 | 0.83 | [AS9498](https://asrank.caida.org/asns/9498) (91%) |
| [AS212999](https://asrank.caida.org/asns/212999) (Kainar-Media) | 36 | 0.62 | [AS9498](https://asrank.caida.org/asns/9498) (75%) |
| [AS214200](https://asrank.caida.org/asns/214200) (FastLine LLP) | 5 | 0.52 | [AS3216](https://asrank.caida.org/asns/3216) (60%) |
| [AS214830](https://asrank.caida.org/asns/214830) (ZEBRA TELECOM) | 31 | 0.82 | [AS9498](https://asrank.caida.org/asns/9498) (90%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.0851), and lowest for **7 AS hops** (mean loss 0.0379). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 482 | 0.0082 | 0.0851 | [0.0000, 0.1657] |
| 2 | 6,497 | 0.0202 | 0.0577 | [0.0005, 0.0894] |
| 3 | 3,417 | 0.0000 | 0.0480 | [0.0000, 0.0510] |
| 4 | 1,244 | 0.0000 | 0.0605 | [0.0000, 0.0392] |
| 5 | 778 | 0.0021 | 0.0645 | [0.0000, 0.1046] |
| 6 | 277 | 0.0000 | 0.0382 | [0.0000, 0.0000] |
| 7 | 45 | 0.0002 | 0.0379 | [0.0000, 0.0442] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0783), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2,680 | 7 | 0.0226 | 0.0509 |
| 200–1,000 km | 17 | 866 | 0.0773 | 0.0783 |
| 1,000–5,000 km | 5,865 | 2,818 | 0.0285 | 0.0741 |
| $>5{,}000$ km | 10,473 | 12,879 | 0.0001 | 0.0639 |

### February 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.0873), and lowest for **7 AS hops** (mean loss 0.0059). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 1,554 | 0.0481 | 0.0873 | [0.0000, 0.1656] |
| 2 | 21,727 | 0.0225 | 0.0578 | [0.0007, 0.0890] |
| 3 | 10,633 | 0.0000 | 0.0530 | [0.0000, 0.0749] |
| 4 | 5,495 | 0.0000 | 0.0412 | [0.0000, 0.0247] |
| 5 | 2,841 | 0.0000 | 0.0510 | [0.0000, 0.0617] |
| 6 | 605 | 0.0000 | 0.0387 | [0.0000, 0.0001] |
| 7 | 84 | 0.0002 | 0.0059 | [0.0000, 0.0021] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.1026), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 8,525 | 7 | 0.0260 | 0.0524 |
| 200–1,000 km | 163 | 866 | 0.1382 | 0.1026 |
| 1,000–5,000 km | 19,946 | 2,036 | 0.0269 | 0.0719 |
| $>5{,}000$ km | 33,534 | 12,857 | 0.0000 | 0.0621 |

### March 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.0869), and lowest for **8+ AS hops** (mean loss 0.0023). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 1,545 | 0.0571 | 0.0869 | [0.0000, 0.1524] |
| 2 | 29,553 | 0.0258 | 0.0632 | [0.0009, 0.1004] |
| 3 | 12,110 | 0.0000 | 0.0529 | [0.0000, 0.0747] |
| 4 | 6,796 | 0.0000 | 0.0346 | [0.0000, 0.0041] |
| 5 | 3,106 | 0.0002 | 0.0567 | [0.0000, 0.0983] |
| 6 | 594 | 0.0000 | 0.0389 | [0.0000, 0.0276] |
| 7 | 60 | 0.0000 | 0.0247 | [0.0000, 0.0483] |
| 8+ | 7 | 0.0015 | 0.0023 | [0.0015, 0.0032] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0836), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 13,474 | 7 | 0.0313 | 0.0646 |
| 200–1,000 km | 98 | 697 | 0.0028 | 0.0836 |
| 1,000–5,000 km | 20,616 | 2,036 | 0.0339 | 0.0710 |
| $>5{,}000$ km | 40,002 | 12,541 | 0.0001 | 0.0632 |

### April 2025

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.2188), and lowest for **3 AS hops** (mean loss 0.0392). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 357 | 0.1035 | 0.1036 | [0.0402, 0.1536] |
| 2 | 34,971 | 0.0391 | 0.0710 | [0.0034, 0.1092] |
| 3 | 2,130 | 0.0000 | 0.0392 | [0.0000, 0.0307] |
| 4 | 13,010 | 0.0005 | 0.0622 | [0.0000, 0.0961] |
| 5 | 2,803 | 0.0010 | 0.0594 | [0.0000, 0.0900] |
| 6 | 973 | 0.0000 | 0.0631 | [0.0000, 0.1087] |
| 7 | 32 | 0.0000 | 0.0470 | [0.0000, 0.1082] |
| 8+ | 65 | 0.2174 | 0.2188 | [0.1158, 0.2935] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0788), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 12,020 | 21 | 0.0345 | 0.0674 |
| 200–1,000 km | 4,226 | 661 | 0.0464 | 0.0788 |
| 1,000–5,000 km | 20,475 | 2,036 | 0.0377 | 0.0707 |
| $>5{,}000$ km | 24,817 | 12,561 | 0.0012 | 0.0630 |

### May 2025

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.1290), and lowest for **7 AS hops** (mean loss 0.0296). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 42,698 | 0.0517 | 0.0795 | [0.0040, 0.1255] |
| 3 | 1,572 | 0.0000 | 0.0396 | [0.0000, 0.0585] |
| 4 | 12,410 | 0.0008 | 0.0618 | [0.0000, 0.0932] |
| 5 | 2,809 | 0.0000 | 0.0381 | [0.0000, 0.0158] |
| 6 | 1,752 | 0.0000 | 0.0485 | [0.0000, 0.0344] |
| 7 | 195 | 0.0033 | 0.0296 | [0.0000, 0.0186] |
| 8+ | 20 | 0.1236 | 0.1290 | [0.0679, 0.1845] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0827), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 10,700 | 21 | 0.0533 | 0.0794 |
| 200–1,000 km | 8,475 | 661 | 0.0528 | 0.0827 |
| 1,000–5,000 km | 22,245 | 2,036 | 0.0566 | 0.0823 |
| $>5{,}000$ km | 26,393 | 12,597 | 0.0003 | 0.0555 |

### June 2025

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.1116), and lowest for **7 AS hops** (mean loss 0.0327). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 34,778 | 0.0630 | 0.0852 | [0.0055, 0.1333] |
| 3 | 652 | 0.0168 | 0.0580 | [0.0000, 0.0958] |
| 4 | 6,473 | 0.0005 | 0.0563 | [0.0000, 0.0836] |
| 5 | 1,083 | 0.0000 | 0.0401 | [0.0000, 0.0185] |
| 6 | 1,366 | 0.0001 | 0.0695 | [0.0000, 0.1009] |
| 7 | 306 | 0.0078 | 0.0327 | [0.0000, 0.0433] |
| 8+ | 6 | 0.1250 | 0.1116 | [0.1189, 0.1444] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0871), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 15,026 | 7 | 0.0564 | 0.0831 |
| 1,000–5,000 km | 20,712 | 2,022 | 0.0659 | 0.0871 |
| $>5{,}000$ km | 12,469 | 12,552 | 0.0006 | 0.0583 |

### July 2025

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.0814), and lowest for **8+ AS hops** (mean loss 0.0417). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,051 | 0.0408 | 0.0760 | [0.0013, 0.1247] |
| 3 | 695 | 0.0533 | 0.0730 | [0.0158, 0.1068] |
| 4 | 2,761 | 0.0060 | 0.0704 | [0.0000, 0.1092] |
| 5 | 388 | 0.0048 | 0.0661 | [0.0000, 0.1267] |
| 6 | 891 | 0.0398 | 0.0754 | [0.0000, 0.1043] |
| 7 | 39 | 0.0606 | 0.0814 | [0.0064, 0.1451] |
| 8+ | 154 | 0.0125 | 0.0417 | [0.0002, 0.0749] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0837), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 814 | 7 | 0.0379 | 0.0837 |
| 1,000–5,000 km | 2,516 | 2,022 | 0.0553 | 0.0744 |
| $>5{,}000$ km | 5,713 | 12,678 | 0.0058 | 0.0717 |

### August 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.0791), and lowest for **8+ AS hops** (mean loss 0.0379). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 6 | 0.1033 | 0.0791 | [0.0471, 0.1049] |
| 2 | 320 | 0.0392 | 0.0750 | [0.0000, 0.1333] |
| 3 | 424 | 0.0169 | 0.0513 | [0.0000, 0.0815] |
| 4 | 2,079 | 0.0022 | 0.0587 | [0.0000, 0.0780] |
| 5 | 369 | 0.0000 | 0.0435 | [0.0000, 0.0451] |
| 6 | 533 | 0.0000 | 0.0532 | [0.0000, 0.0375] |
| 7 | 67 | 0.0207 | 0.0474 | [0.0000, 0.0753] |
| 8+ | 116 | 0.0071 | 0.0379 | [0.0000, 0.0495] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.1232), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 31 | 7 | 0.1283 | 0.1232 |
| 1,000–5,000 km | 608 | 3,167 | 0.0441 | 0.0718 |
| $>5{,}000$ km | 4,828 | 12,586 | 0.0027 | 0.0593 |

### September 2025

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.0734), and lowest for **6 AS hops** (mean loss 0.0351). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 757 | 0.0053 | 0.0635 | [0.0000, 0.1014] |
| 3 | 2,205 | 0.0005 | 0.0494 | [0.0000, 0.0712] |
| 4 | 2,306 | 0.0002 | 0.0581 | [0.0000, 0.0880] |
| 5 | 1,283 | 0.0009 | 0.0524 | [0.0000, 0.0761] |
| 6 | 705 | 0.0000 | 0.0351 | [0.0000, 0.0099] |
| 7 | 85 | 0.0000 | 0.0409 | [0.0000, 0.0636] |
| 8+ | 40 | 0.0327 | 0.0734 | [0.0001, 0.0842] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0848), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 67 | 9 | 0.0489 | 0.0848 |
| 1,000–5,000 km | 1,065 | 4,141 | 0.0209 | 0.0713 |
| $>5{,}000$ km | 9,286 | 12,840 | 0.0009 | 0.0573 |

### October 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0741), and lowest for **8+ AS hops** (mean loss 0.0310). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 77 | 0.0064 | 0.0462 | [0.0000, 0.0811] |
| 2 | 522 | 0.0582 | 0.0741 | [0.0001, 0.1196] |
| 3 | 259 | 0.0011 | 0.0475 | [0.0000, 0.0765] |
| 4 | 696 | 0.0002 | 0.0643 | [0.0000, 0.0830] |
| 5 | 2,830 | 0.0184 | 0.0635 | [0.0000, 0.0904] |
| 6 | 1,984 | 0.0000 | 0.0514 | [0.0000, 0.0675] |
| 7 | 361 | 0.0000 | 0.0413 | [0.0000, 0.0478] |
| 8+ | 179 | 0.0031 | 0.0310 | [0.0000, 0.0367] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0993), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 73 | 9 | 0.0877 | 0.0993 |
| 200–1,000 km | 1 | 849 | 0.0265 | 0.0265 |
| 1,000–5,000 km | 447 | 3,450 | 0.0011 | 0.0465 |
| $>5{,}000$ km | 7,974 | 10,114 | 0.0029 | 0.0598 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0831), and lowest for **3 AS hops** (mean loss 0.0286). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 175 | 0.0382 | 0.0773 | [0.0000, 0.1207] |
| 2 | 292 | 0.0606 | 0.0831 | [0.0000, 0.1353] |
| 3 | 248 | 0.0000 | 0.0286 | [0.0000, 0.0316] |
| 4 | 900 | 0.0134 | 0.0708 | [0.0000, 0.1047] |
| 5 | 938 | 0.0004 | 0.0392 | [0.0000, 0.0608] |
| 6 | 1,873 | 0.0026 | 0.0583 | [0.0000, 0.0884] |
| 7 | 232 | 0.0004 | 0.0360 | [0.0000, 0.0271] |
| 8+ | 75 | 0.0029 | 0.0434 | [0.0000, 0.0690] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0829), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 9 | 9 | 0.0794 | 0.0829 |
| 200–1,000 km | 2 | 420 | 0.0636 | 0.0636 |
| 1,000–5,000 km | 301 | 3,449 | 0.0001 | 0.0325 |
| $>5{,}000$ km | 5,730 | 9,949 | 0.0024 | 0.0563 |

### December 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0732), and lowest for **7 AS hops** (mean loss 0.0457). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 202 | 0.0000 | 0.0604 | [0.0000, 0.1066] |
| 2 | 651 | 0.0468 | 0.0732 | [0.0000, 0.1372] |
| 3 | 400 | 0.0011 | 0.0638 | [0.0000, 0.1049] |
| 4 | 1,316 | 0.0035 | 0.0678 | [0.0000, 0.0937] |
| 5 | 3,324 | 0.0048 | 0.0489 | [0.0000, 0.0759] |
| 6 | 4,163 | 0.0005 | 0.0593 | [0.0000, 0.0961] |
| 7 | 556 | 0.0000 | 0.0457 | [0.0000, 0.0556] |
| 8+ | 237 | 0.0025 | 0.0683 | [0.0000, 0.1049] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0900), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6 | 9 | 0.0204 | 0.0616 |
| 200–1,000 km | 10 | 420 | 0.0813 | 0.0900 |
| 1,000–5,000 km | 549 | 3,517 | 0.0028 | 0.0604 |
| $>5{,}000$ km | 12,243 | 11,072 | 0.0024 | 0.0587 |

### January 2026

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.0830), and lowest for **3 AS hops** (mean loss 0.0483). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 525 | 0.0492 | 0.0830 | [0.0000, 0.1430] |
| 2 | 665 | 0.0111 | 0.0584 | [0.0000, 0.1056] |
| 3 | 573 | 0.0001 | 0.0483 | [0.0000, 0.0757] |
| 4 | 1,244 | 0.0012 | 0.0693 | [0.0000, 0.1089] |
| 5 | 1,967 | 0.0014 | 0.0683 | [0.0000, 0.0915] |
| 6 | 3,227 | 0.0006 | 0.0606 | [0.0000, 0.0887] |
| 7 | 446 | 0.0093 | 0.0682 | [0.0000, 0.1168] |
| 8+ | 203 | 0.0039 | 0.0526 | [0.0000, 0.0789] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.3729), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 50–200 km | 1 | 54 | 0.3729 | 0.3729 |
| 200–1,000 km | 27 | 841 | 0.0770 | 0.0774 |
| 1,000–5,000 km | 833 | 3,308 | 0.0052 | 0.0576 |
| $>5{,}000$ km | 11,207 | 11,006 | 0.0058 | 0.0657 |

### February 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1014), and lowest for **2 AS hops** (mean loss 0.0380). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 565 | 0.0695 | 0.0940 | [0.0000, 0.1586] |
| 2 | 622 | 0.0000 | 0.0380 | [0.0000, 0.0457] |
| 3 | 536 | 0.0195 | 0.0694 | [0.0000, 0.1240] |
| 4 | 829 | 0.0161 | 0.1014 | [0.0000, 0.2082] |
| 5 | 2,668 | 0.0002 | 0.0588 | [0.0000, 0.0805] |
| 6 | 3,563 | 0.0045 | 0.0701 | [0.0000, 0.1104] |
| 7 | 748 | 0.0000 | 0.0544 | [0.0000, 0.0785] |
| 8+ | 191 | 0.0120 | 0.0531 | [0.0000, 0.0856] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0987), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 3 | 0 | 0.0000 | 0.0000 |
| 200–1,000 km | 43 | 841 | 0.0984 | 0.0987 |
| 1,000–5,000 km | 1,470 | 2,491 | 0.0019 | 0.0599 |
| $>5{,}000$ km | 11,996 | 11,478 | 0.0133 | 0.0701 |

### March 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1057), and lowest for **8+ AS hops** (mean loss 0.0322). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 301 | 0.0242 | 0.0854 | [0.0000, 0.1483] |
| 2 | 398 | 0.0003 | 0.0454 | [0.0000, 0.0612] |
| 3 | 461 | 0.0071 | 0.0627 | [0.0000, 0.1086] |
| 4 | 731 | 0.0368 | 0.1057 | [0.0000, 0.1972] |
| 5 | 1,767 | 0.0001 | 0.0530 | [0.0000, 0.0698] |
| 6 | 3,165 | 0.0075 | 0.0721 | [0.0000, 0.1219] |
| 7 | 565 | 0.0000 | 0.0368 | [0.0000, 0.0285] |
| 8+ | 186 | 0.0015 | 0.0322 | [0.0000, 0.0242] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0683), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 5 | 841 | 0.0267 | 0.0348 |
| 1,000–5,000 km | 1,390 | 2,491 | 0.0030 | 0.0596 |
| $>5{,}000$ km | 9,185 | 11,640 | 0.0093 | 0.0683 |

### April 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1050), and lowest for **2 AS hops** (mean loss 0.0369). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 252 | 0.0291 | 0.0820 | [0.0000, 0.1592] |
| 2 | 401 | 0.0001 | 0.0369 | [0.0000, 0.0321] |
| 3 | 338 | 0.0577 | 0.0819 | [0.0005, 0.1403] |
| 4 | 659 | 0.0488 | 0.1050 | [0.0002, 0.1973] |
| 5 | 2,193 | 0.0002 | 0.0564 | [0.0000, 0.0818] |
| 6 | 2,880 | 0.0005 | 0.0519 | [0.0000, 0.0699] |
| 7 | 648 | 0.0000 | 0.0629 | [0.0000, 0.0923] |
| 8+ | 159 | 0.0032 | 0.0477 | [0.0000, 0.0819] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0651), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 6 | 844 | 0.0059 | 0.0049 |
| 1,000–5,000 km | 1,114 | 2,491 | 0.0006 | 0.0442 |
| $>5{,}000$ km | 9,785 | 11,640 | 0.0092 | 0.0651 |

### May 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0835), and lowest for **1 AS hops** (mean loss 0.0426). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 167 | 0.0000 | 0.0426 | [0.0000, 0.0027] |
| 2 | 185 | 0.0056 | 0.0633 | [0.0000, 0.0936] |
| 3 | 319 | 0.0009 | 0.0575 | [0.0000, 0.0869] |
| 4 | 1,253 | 0.0016 | 0.0835 | [0.0000, 0.1469] |
| 5 | 1,489 | 0.0004 | 0.0606 | [0.0000, 0.0720] |
| 6 | 1,501 | 0.0003 | 0.0549 | [0.0000, 0.0755] |
| 7 | 470 | 0.0026 | 0.0698 | [0.0000, 0.1334] |
| 8+ | 65 | 0.0210 | 0.0584 | [0.0000, 0.1086] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0683), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 4 | 844 | 0.0076 | 0.0072 |
| 1,000–5,000 km | 564 | 2,491 | 0.0009 | 0.0435 |
| $>5{,}000$ km | 6,962 | 11,640 | 0.0087 | 0.0683 |

### June 2026

Loss rates are highest for paths traversing **8+ AS hops** (mean loss 0.1410), and lowest for **5 AS hops** (mean loss 0.0368). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 106 | 0.0000 | 0.0425 | [0.0000, 0.0375] |
| 2 | 126 | 0.0049 | 0.0437 | [0.0000, 0.0530] |
| 3 | 411 | 0.0082 | 0.0736 | [0.0000, 0.1363] |
| 4 | 872 | 0.0389 | 0.1025 | [0.0000, 0.1833] |
| 5 | 574 | 0.0006 | 0.0368 | [0.0000, 0.0360] |
| 6 | 478 | 0.0001 | 0.0482 | [0.0000, 0.0182] |
| 7 | 250 | 0.0101 | 0.0908 | [0.0000, 0.1820] |
| 8+ | 1 | 0.1410 | 0.1410 | [0.1410, 0.1410] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0735), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2 | 798 | 0.0098 | 0.0098 |
| 1,000–5,000 km | 822 | 2,491 | 0.0067 | 0.0608 |
| $>5{,}000$ km | 3,342 | 9,397 | 0.0089 | 0.0735 |

### July 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.1605), and lowest for **1 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 3 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 2 | 59 | 0.0459 | 0.0572 | [0.0039, 0.0960] |
| 3 | 154 | 0.0274 | 0.0707 | [0.0000, 0.1385] |
| 4 | 396 | 0.0062 | 0.0821 | [0.0000, 0.1645] |
| 5 | 555 | 0.0019 | 0.0494 | [0.0000, 0.0505] |
| 6 | 367 | 0.0002 | 0.0363 | [0.0000, 0.0295] |
| 7 | 193 | 0.1852 | 0.1605 | [0.0161, 0.2503] |
| 8+ | 46 | 0.0008 | 0.0338 | [0.0000, 0.0306] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0687), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 10 | 981 | 0.0074 | 0.0171 |
| 1,000–5,000 km | 647 | 3,272 | 0.0163 | 0.0666 |
| $>5{,}000$ km | 2,374 | 10,187 | 0.0107 | 0.0687 |

### August 2026

Loss rates are highest for paths traversing **7 AS hops** (mean loss 0.0883), and lowest for **8+ AS hops** (mean loss 0.0283). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 508 | 0.0004 | 0.0615 | [0.0000, 0.1182] |
| 3 | 658 | 0.0527 | 0.0876 | [0.0001, 0.1541] |
| 4 | 1,417 | 0.0270 | 0.0870 | [0.0000, 0.1540] |
| 5 | 1,540 | 0.0004 | 0.0575 | [0.0000, 0.0633] |
| 6 | 673 | 0.0014 | 0.0582 | [0.0000, 0.0666] |
| 7 | 557 | 0.0081 | 0.0883 | [0.0000, 0.1731] |
| 8+ | 156 | 0.0002 | 0.0283 | [0.0000, 0.0105] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0737), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 1,000–5,000 km | 1,317 | 2,272 | 0.0088 | 0.0600 |
| $>5{,}000$ km | 6,445 | 10,665 | 0.0102 | 0.0737 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0869), and lowest for **1 AS hops** (mean loss 0.0319). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 85 | 0.0002 | 0.0319 | [0.0000, 0.0526] |
| 2 | 737 | 0.0000 | 0.0394 | [0.0000, 0.0596] |
| 3 | 628 | 0.0375 | 0.0720 | [0.0000, 0.1282] |
| 4 | 1,813 | 0.0328 | 0.0869 | [0.0002, 0.1536] |
| 5 | 1,642 | 0.0037 | 0.0610 | [0.0000, 0.0837] |
| 6 | 1,047 | 0.0031 | 0.0570 | [0.0000, 0.0688] |
| 7 | 368 | 0.0011 | 0.0416 | [0.0000, 0.0399] |
| 8+ | 96 | 0.0090 | 0.0676 | [0.0001, 0.0875] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0704), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 48 | 712 | 0.0005 | 0.0158 |
| 1,000–5,000 km | 2,047 | 2,491 | 0.0003 | 0.0425 |
| $>5{,}000$ km | 6,497 | 12,124 | 0.0103 | 0.0704 |

### October 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0928), and lowest for **8+ AS hops** (mean loss 0.0364). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 546 | 0.0216 | 0.0701 | [0.0000, 0.1427] |
| 2 | 771 | 0.0002 | 0.0532 | [0.0000, 0.0937] |
| 3 | 498 | 0.0041 | 0.0586 | [0.0000, 0.1030] |
| 4 | 1,125 | 0.0226 | 0.0928 | [0.0000, 0.1688] |
| 5 | 1,601 | 0.0033 | 0.0544 | [0.0000, 0.0617] |
| 6 | 959 | 0.0017 | 0.0403 | [0.0000, 0.0335] |
| 7 | 379 | 0.0025 | 0.0420 | [0.0000, 0.0423] |
| 8+ | 159 | 0.0038 | 0.0364 | [0.0002, 0.0322] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0648), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 132 | 712 | 0.0037 | 0.0621 |
| 1,000–5,000 km | 2,122 | 2,491 | 0.0003 | 0.0552 |
| $>5{,}000$ km | 5,648 | 12,804 | 0.0061 | 0.0648 |

### November 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.0681), and lowest for **7 AS hops** (mean loss 0.0287). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 704 | 0.0001 | 0.0508 | [0.0000, 0.0953] |
| 3 | 694 | 0.0001 | 0.0474 | [0.0000, 0.0864] |
| 4 | 1,639 | 0.0015 | 0.0662 | [0.0000, 0.1108] |
| 5 | 1,633 | 0.0026 | 0.0490 | [0.0000, 0.0634] |
| 6 | 870 | 0.0045 | 0.0681 | [0.0000, 0.0948] |
| 7 | 295 | 0.0003 | 0.0287 | [0.0000, 0.0140] |
| 8+ | 241 | 0.0015 | 0.0300 | [0.0000, 0.0225] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0631), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2 | 12 | 0.0000 | 0.0000 |
| 200–1,000 km | 2 | 977 | 0.0002 | 0.0002 |
| 1,000–5,000 km | 676 | 4,017 | 0.0006 | 0.0533 |
| $>5{,}000$ km | 8,130 | 10,911 | 0.0049 | 0.0631 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

Only 9.6% of schools (73 of 762) are underserved (RTT $\geq 236.0$ ms and loss $\geq 0.0963$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **762**
- Underserved (top quartile RTT + loss): **73** (9.6%)
- Thresholds: RTT $\geq 236.0$ ms, loss $\geq 0.0963$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 241 | 54.7 | 20.2 | 0.0240 | 1 |
| [AS9198](https://asrank.caida.org/asns/9198) | 204 | 213.2 | 10.2 | 0.0000 | 28 |
| [AS41798](https://asrank.caida.org/asns/41798) | 90 | 223.6 | 12.6 | 0.0000 | 6 |
| [AS206026](https://asrank.caida.org/asns/206026) | 67 | 229.1 | 15.1 | 0.0027 | 6 |
| [AS48503](https://asrank.caida.org/asns/48503) | 42 | 236.3 | 8.9 | 0.0024 | 3 |
| [AS200590](https://asrank.caida.org/asns/200590) | 24 | 242.4 | 20.2 | 0.1553 | 18 |
| [AS50482](https://asrank.caida.org/asns/50482) | 13 | 228.1 | 17.3 | 0.0000 | 2 |
| [AS21299](https://asrank.caida.org/asns/21299) | 12 | 53.0 | 31.6 | 0.1099 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 12 | 173.1 | 14.2 | 0.0188 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 7 | 241.8 | 10.0 | 0.0120 | 0 |
| [AS61367](https://asrank.caida.org/asns/61367) | 6 | 241.5 | 30.8 | 0.1585 | 5 |
| [AS212999](https://asrank.caida.org/asns/212999) | 6 | 241.6 | 22.6 | 0.0201 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 5 | 267.7 | 3.2 | 0.0174 | 1 |
| [AS214830](https://asrank.caida.org/asns/214830) | 4 | 226.5 | 13.1 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 4 | 236.6 | 30.2 | 0.1147 | 1 |
| [AS8200](https://asrank.caida.org/asns/8200) | 3 | 53.3 | 14.8 | 0.1596 | 0 |
| [AS211160](https://asrank.caida.org/asns/211160) | 3 | 90.3 | 1.1 | 0.0020 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 270.8 | 11.2 | 0.0162 | 1 |
| [AS59443](https://asrank.caida.org/asns/59443) | 3 | 43.5 | 71.6 | 0.0000 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 2 | 72.8 | 8.5 | 0.0776 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 2 | 231.2 | 18.4 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 2 | 235.8 | 28.8 | 0.0000 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 2 | 225.7 | 67.8 | 0.0222 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 1 | 54.7 | 9.2 | 0.0005 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 55.8 | 43.6 | 0.1650 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 224.7 | 9.9 | 0.1424 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 227.9 | 18.0 | 0.1676 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 235.4 | 30.6 | 0.0000 | 0 |

### February 2025

Only 7.3% of schools (112 of 1,530) are underserved (RTT $\geq 254.4$ ms and loss $\geq 0.0955$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,530**
- Underserved (top quartile RTT + loss): **112** (7.3%)
- Thresholds: RTT $\geq 254.4$ ms, loss $\geq 0.0955$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 448 | 219.2 | 11.2 | 0.0323 | 66 |
| [AS14593](https://asrank.caida.org/asns/14593) | 377 | 60.4 | 15.1 | 0.0275 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 213 | 245.0 | 11.3 | 0.0033 | 14 |
| [AS41798](https://asrank.caida.org/asns/41798) | 129 | 223.8 | 14.7 | 0.0038 | 5 |
| [AS48503](https://asrank.caida.org/asns/48503) | 105 | 243.3 | 10.7 | 0.0027 | 2 |
| [AS29355](https://asrank.caida.org/asns/29355) | 56 | 286.6 | 6.7 | 0.0267 | 1 |
| [AS200590](https://asrank.caida.org/asns/200590) | 40 | 248.4 | 15.8 | 0.1392 | 2 |
| [AS21299](https://asrank.caida.org/asns/21299) | 30 | 48.3 | 69.3 | 0.0624 | 1 |
| [AS212999](https://asrank.caida.org/asns/212999) | 21 | 259.8 | 30.2 | 0.1223 | 11 |
| [AS59443](https://asrank.caida.org/asns/59443) | 17 | 44.2 | 87.7 | 0.0000 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 16 | 250.0 | 6.0 | 0.0008 | 1 |
| [AS50482](https://asrank.caida.org/asns/50482) | 15 | 224.5 | 15.4 | 0.0000 | 2 |
| [AS61367](https://asrank.caida.org/asns/61367) | 9 | 258.2 | 27.3 | 0.1760 | 5 |
| [AS8393](https://asrank.caida.org/asns/8393) | 8 | 237.8 | 19.7 | 0.0000 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 6 | 227.6 | 11.0 | 0.0000 | 0 |
| [AS8200](https://asrank.caida.org/asns/8200) | 5 | 54.4 | 5.1 | 0.0729 | 0 |
| [AS211160](https://asrank.caida.org/asns/211160) | 5 | 64.1 | 19.2 | 0.0370 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 4 | 243.4 | 34.5 | 0.1331 | 1 |
| [AS208946](https://asrank.caida.org/asns/208946) | 3 | 235.7 | 27.8 | 0.0000 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 3 | 59.7 | 12.6 | 0.0983 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 141.0 | 12.0 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 242.9 | 24.6 | 0.0000 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 3 | 55.3 | 78.1 | 0.0088 | 0 |
| [AS197556](https://asrank.caida.org/asns/197556) | 2 | 285.9 | 8.8 | 0.0550 | 1 |
| [AS202293](https://asrank.caida.org/asns/202293) | 2 | 223.5 | 33.6 | 0.0000 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 56.2 | 43.7 | 0.1618 | 0 |
| [AS8193](https://asrank.caida.org/asns/8193) | 1 | 253.7 | 1.6 | 0.0535 | 0 |
| [AS41007](https://asrank.caida.org/asns/41007) | 1 | 232.6 | 0.7 | 0.0199 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 226.7 | 19.1 | 0.2137 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 239.8 | 66.1 | 0.0011 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 235.1 | 5.7 | 0.1292 | 0 |
| [AS211028](https://asrank.caida.org/asns/211028) | 1 | 205.3 | 8.5 | 0.1655 | 0 |

### March 2025

Only 7.0% of schools (122 of 1,751) are underserved (RTT $\geq 242.1$ ms and loss $\geq 0.0984$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,751**
- Underserved (top quartile RTT + loss): **122** (7.0%)
- Thresholds: RTT $\geq 242.1$ ms, loss $\geq 0.0984$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 495 | 216.0 | 13.2 | 0.0213 | 28 |
| [AS14593](https://asrank.caida.org/asns/14593) | 446 | 53.5 | 19.6 | 0.0288 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 199 | 232.9 | 6.5 | 0.0020 | 23 |
| [AS41798](https://asrank.caida.org/asns/41798) | 189 | 233.0 | 9.6 | 0.0543 | 28 |
| [AS48503](https://asrank.caida.org/asns/48503) | 143 | 237.2 | 10.0 | 0.0012 | 4 |
| [AS29355](https://asrank.caida.org/asns/29355) | 84 | 286.6 | 4.4 | 0.0094 | 5 |
| [AS21299](https://asrank.caida.org/asns/21299) | 52 | 51.2 | 64.5 | 0.0636 | 1 |
| [AS200590](https://asrank.caida.org/asns/200590) | 36 | 250.7 | 18.3 | 0.1554 | 22 |
| [AS212999](https://asrank.caida.org/asns/212999) | 21 | 239.3 | 28.7 | 0.1534 | 8 |
| [AS50482](https://asrank.caida.org/asns/50482) | 19 | 202.4 | 18.2 | 0.0000 | 1 |
| [AS59443](https://asrank.caida.org/asns/59443) | 12 | 46.2 | 80.8 | 0.0000 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 11 | 238.3 | 5.2 | 0.0000 | 1 |
| [AS8393](https://asrank.caida.org/asns/8393) | 7 | 240.6 | 11.6 | 0.0000 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 4 | 223.6 | 10.8 | 0.0000 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 3 | 223.6 | 45.2 | 0.0703 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 72.9 | 48.7 | 0.0000 | 0 |
| [AS8200](https://asrank.caida.org/asns/8200) | 3 | 53.3 | 35.4 | 0.1561 | 0 |
| [AS211160](https://asrank.caida.org/asns/211160) | 3 | 67.8 | 31.4 | 0.0107 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 3 | 228.4 | 39.0 | 0.1254 | 1 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 241.4 | 23.0 | 0.0000 | 0 |
| [AS41007](https://asrank.caida.org/asns/41007) | 2 | 233.8 | 1.7 | 0.0933 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 2 | 64.4 | 11.4 | 0.0840 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 54.9 | 53.8 | 0.1033 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 2 | 53.8 | 65.8 | 0.0844 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 2 | 218.1 | 27.9 | 0.1009 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 2 | 221.8 | 33.4 | 0.0000 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 2 | 233.4 | 17.0 | 0.0000 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 240.5 | 5.5 | 0.0528 | 0 |

### April 2025

Only 8.6% of schools (115 of 1,343) are underserved (RTT $\geq 235.3$ ms and loss $\geq 0.0846$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,343**
- Underserved (top quartile RTT + loss): **115** (8.6%)
- Thresholds: RTT $\geq 235.3$ ms, loss $\geq 0.0846$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 465 | 52.0 | 9.9 | 0.0351 | 0 |
| [AS9198](https://asrank.caida.org/asns/9198) | 350 | 220.7 | 15.4 | 0.0185 | 40 |
| [AS41798](https://asrank.caida.org/asns/41798) | 139 | 235.3 | 13.1 | 0.0044 | 31 |
| [AS206026](https://asrank.caida.org/asns/206026) | 97 | 59.6 | 13.0 | 0.0022 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 68 | 235.7 | 10.6 | 0.0006 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 66 | 273.7 | 5.8 | 0.0146 | 3 |
| [AS200590](https://asrank.caida.org/asns/200590) | 36 | 253.0 | 19.4 | 0.1297 | 24 |
| [AS21299](https://asrank.caida.org/asns/21299) | 33 | 51.9 | 45.1 | 0.0688 | 1 |
| [AS59443](https://asrank.caida.org/asns/59443) | 22 | 49.2 | 88.1 | 0.0001 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 20 | 206.2 | 18.7 | 0.0000 | 1 |
| [AS8393](https://asrank.caida.org/asns/8393) | 9 | 256.8 | 18.0 | 0.1037 | 5 |
| [AS35104](https://asrank.caida.org/asns/35104) | 5 | 50.3 | 39.0 | 0.0000 | 0 |
| [AS211160](https://asrank.caida.org/asns/211160) | 4 | 62.4 | 36.0 | 0.0018 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 4 | 249.8 | 34.9 | 0.1400 | 2 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 243.5 | 28.9 | 0.0000 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 3 | 264.1 | 5.6 | 0.1626 | 3 |
| [AS200218](https://asrank.caida.org/asns/200218) | 3 | 233.9 | 39.7 | 0.1001 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 2 | 253.3 | 19.7 | 0.0195 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 2 | 251.2 | 32.3 | 0.1398 | 2 |
| [AS214830](https://asrank.caida.org/asns/214830) | 2 | 231.5 | 16.2 | 0.0000 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 2 | 230.3 | 32.9 | 0.0000 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 2 | 240.6 | 25.5 | 0.0025 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 2 | 232.7 | 23.7 | 0.1259 | 0 |
| [AS16276](https://asrank.caida.org/asns/16276) | 1 | 1.8 | 38.2 | 0.0003 | 0 |
| [AS8200](https://asrank.caida.org/asns/8200) | 1 | 227.1 | 24.7 | 0.1818 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 236.2 | 29.9 | 0.1788 | 1 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 246.4 | 8.4 | 0.1218 | 1 |

### May 2025

Only 9.1% of schools (111 of 1,220) are underserved (RTT $\geq 236.0$ ms and loss $\geq 0.0932$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **1,220**
- Underserved (top quartile RTT + loss): **111** (9.1%)
- Thresholds: RTT $\geq 236.0$ ms, loss $\geq 0.0932$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 421 | 51.4 | 6.6 | 0.0526 | 0 |
| [AS9198](https://asrank.caida.org/asns/9198) | 341 | 219.5 | 15.6 | 0.0099 | 39 |
| [AS41798](https://asrank.caida.org/asns/41798) | 122 | 235.9 | 15.1 | 0.0064 | 34 |
| [AS206026](https://asrank.caida.org/asns/206026) | 86 | 86.6 | 12.0 | 0.0025 | 3 |
| [AS48503](https://asrank.caida.org/asns/48503) | 59 | 241.2 | 9.6 | 0.0009 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 56 | 258.9 | 10.0 | 0.0327 | 4 |
| [AS21299](https://asrank.caida.org/asns/21299) | 38 | 46.2 | 47.9 | 0.0779 | 1 |
| [AS200590](https://asrank.caida.org/asns/200590) | 33 | 254.7 | 17.8 | 0.1123 | 21 |
| [AS50482](https://asrank.caida.org/asns/50482) | 17 | 207.2 | 17.9 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 7 | 245.9 | 17.6 | 0.0000 | 1 |
| [AS29555](https://asrank.caida.org/asns/29555) | 7 | 246.4 | 14.0 | 0.0000 | 1 |
| [AS35104](https://asrank.caida.org/asns/35104) | 6 | 92.3 | 63.4 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 241.5 | 28.7 | 0.0000 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 4 | 235.8 | 10.4 | 0.0000 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 4 | 54.8 | 55.8 | 0.0000 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 3 | 258.9 | 5.3 | 0.1435 | 2 |
| [AS212999](https://asrank.caida.org/asns/212999) | 2 | 247.7 | 21.0 | 0.2414 | 2 |
| [AS202293](https://asrank.caida.org/asns/202293) | 2 | 231.3 | 32.7 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 2 | 246.2 | 30.1 | 0.1441 | 2 |
| [AS201179](https://asrank.caida.org/asns/201179) | 2 | 235.1 | 22.1 | 0.1012 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 238.7 | 24.6 | 0.2082 | 1 |
| [AS41007](https://asrank.caida.org/asns/41007) | 1 | 254.4 | 51.3 | 0.0212 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 252.5 | 63.4 | 0.0003 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 243.8 | 31.9 | 0.0000 | 0 |

### June 2025

10.4% of schools (91 of 874) are underserved (RTT $\geq 230.2$ ms and loss $\geq 0.1002$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **874**
- Underserved (top quartile RTT + loss): **91** (10.4%)
- Thresholds: RTT $\geq 230.2$ ms, loss $\geq 0.1002$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 355 | 48.7 | 4.8 | 0.0686 | 0 |
| [AS9198](https://asrank.caida.org/asns/9198) | 234 | 215.0 | 15.0 | 0.0068 | 35 |
| [AS41798](https://asrank.caida.org/asns/41798) | 93 | 236.6 | 13.0 | 0.0698 | 36 |
| [AS29355](https://asrank.caida.org/asns/29355) | 52 | 146.2 | 21.0 | 0.0369 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 42 | 56.3 | 10.8 | 0.0000 | 1 |
| [AS48503](https://asrank.caida.org/asns/48503) | 30 | 79.3 | 14.1 | 0.0023 | 1 |
| [AS200590](https://asrank.caida.org/asns/200590) | 21 | 254.2 | 24.0 | 0.1222 | 12 |
| [AS21299](https://asrank.caida.org/asns/21299) | 19 | 46.9 | 48.5 | 0.0545 | 1 |
| [AS50482](https://asrank.caida.org/asns/50482) | 8 | 148.6 | 19.5 | 0.0000 | 1 |
| [AS8393](https://asrank.caida.org/asns/8393) | 3 | 245.6 | 20.4 | 0.0017 | 1 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 52.9 | 82.6 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 243.4 | 31.4 | 0.0000 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 3 | 54.0 | 73.5 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 2 | 145.7 | 94.6 | 0.0759 | 1 |
| [AS41007](https://asrank.caida.org/asns/41007) | 1 | 243.5 | 52.8 | 0.0561 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 1 | 261.6 | 16.5 | 0.0000 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 236.5 | 19.3 | 0.1728 | 1 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 236.2 | 35.5 | 0.1083 | 1 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 238.4 | 30.9 | 0.0000 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 1 | 235.1 | 11.0 | 0.0000 | 0 |

### July 2025

Only 8.2% of schools (25 of 305) are underserved (RTT $\geq 247.3$ ms and loss $\geq 0.0978$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **305**
- Underserved (top quartile RTT + loss): **25** (8.2%)
- Thresholds: RTT $\geq 247.3$ ms, loss $\geq 0.0978$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 101 | 214.5 | 8.3 | 0.0170 | 9 |
| [AS41798](https://asrank.caida.org/asns/41798) | 57 | 237.7 | 7.4 | 0.0974 | 6 |
| [AS14593](https://asrank.caida.org/asns/14593) | 50 | 224.2 | 27.7 | 0.0587 | 2 |
| [AS21299](https://asrank.caida.org/asns/21299) | 21 | 44.1 | 35.2 | 0.0534 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 19 | 271.5 | 12.5 | 0.0485 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 17 | 252.1 | 28.1 | 0.0882 | 6 |
| [AS48503](https://asrank.caida.org/asns/48503) | 11 | 139.0 | 7.3 | 0.0007 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 10 | 95.3 | 4.4 | 0.0119 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 4 | 83.4 | 18.7 | 0.0000 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 4 | 55.3 | 38.5 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 244.3 | 31.3 | 0.0000 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 2 | 230.8 | 33.7 | 0.0000 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 2 | 52.0 | 84.7 | 0.0000 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 247.6 | 2.6 | 0.1210 | 1 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 233.9 | 27.3 | 0.2430 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 247.9 | 60.2 | 0.0070 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 231.1 | 42.1 | 0.0744 | 0 |

### August 2025

Only 5.4% of schools (14 of 260) are underserved (RTT $\geq 336.0$ ms and loss $\geq 0.0800$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **260**
- Underserved (top quartile RTT + loss): **14** (5.4%)
- Thresholds: RTT $\geq 336.0$ ms, loss $\geq 0.0800$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 93 | 334.9 | 16.2 | 0.0000 | 11 |
| [AS41798](https://asrank.caida.org/asns/41798) | 58 | 227.3 | 10.0 | 0.0002 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 45 | 277.1 | 22.7 | 0.0204 | 1 |
| [AS200590](https://asrank.caida.org/asns/200590) | 19 | 249.2 | 16.5 | 0.0720 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 11 | 113.8 | 8.0 | 0.0016 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 9 | 47.1 | 42.9 | 0.0818 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 7 | 341.7 | 14.8 | 0.0000 | 1 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 352.4 | 19.1 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 2 | 207.8 | 17.4 | 0.0000 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 2 | 54.3 | 65.2 | 0.0000 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 2 | 53.5 | 79.2 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 1 | 44.1 | 280.3 | 0.0193 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 229.6 | 30.3 | 0.2273 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 1 | 149.4 | 3.4 | 0.0024 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 361.7 | 1.9 | 0.1370 | 1 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 367.6 | 35.5 | 0.0000 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 224.1 | 41.6 | 0.0795 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 231.6 | 33.8 | 0.0000 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 1 | 53.0 | 1.0 | 0.1973 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 1 | 42.8 | 85.0 | 0.0000 | 0 |

### September 2025

Only 6.2% of schools (30 of 481) are underserved (RTT $\geq 240.0$ ms and loss $\geq 0.0677$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **481**
- Underserved (top quartile RTT + loss): **30** (6.2%)
- Thresholds: RTT $\geq 240.0$ ms, loss $\geq 0.0677$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 193 | 226.5 | 21.8 | 0.0330 | 6 |
| [AS9198](https://asrank.caida.org/asns/9198) | 142 | 222.0 | 17.3 | 0.0000 | 10 |
| [AS41798](https://asrank.caida.org/asns/41798) | 79 | 233.6 | 11.9 | 0.0000 | 8 |
| [AS200590](https://asrank.caida.org/asns/200590) | 24 | 235.6 | 23.0 | 0.1233 | 4 |
| [AS48503](https://asrank.caida.org/asns/48503) | 10 | 240.0 | 9.4 | 0.0004 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 8 | 225.1 | 23.7 | 0.0000 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 5 | 71.5 | 10.7 | 0.0026 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 4 | 316.0 | 10.4 | 0.0109 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 3 | 256.7 | 18.4 | 0.1275 | 2 |
| [AS59443](https://asrank.caida.org/asns/59443) | 3 | 56.6 | 89.1 | 0.0000 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 69.9 | 34.5 | 0.0853 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 2 | 116.2 | 16.4 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 2 | 223.9 | 31.1 | 0.0000 | 0 |
| [AS51878](https://asrank.caida.org/asns/51878) | 2 | 244.0 | 42.7 | 0.0000 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 1 | 60.6 | 1.4 | 0.0069 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 226.9 | 31.8 | 0.1284 | 0 |

### October 2025

Only 7.9% of schools (31 of 394) are underserved (RTT $\geq 237.2$ ms and loss $\geq 0.0767$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **394**
- Underserved (top quartile RTT + loss): **31** (7.9%)
- Thresholds: RTT $\geq 237.2$ ms, loss $\geq 0.0767$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 145 | 220.7 | 16.4 | 0.0000 | 6 |
| [AS14593](https://asrank.caida.org/asns/14593) | 108 | 202.5 | 28.7 | 0.0517 | 0 |
| [AS41798](https://asrank.caida.org/asns/41798) | 67 | 272.1 | 14.2 | 0.0000 | 18 |
| [AS200590](https://asrank.caida.org/asns/200590) | 15 | 233.4 | 27.5 | 0.1130 | 3 |
| [AS48503](https://asrank.caida.org/asns/48503) | 14 | 64.4 | 11.3 | 0.0013 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 10 | 218.6 | 23.6 | 0.0000 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 7 | 63.2 | 34.0 | 0.0028 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 6 | 55.9 | 25.5 | 0.0368 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 4 | 242.7 | 16.6 | 0.0060 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 3 | 56.8 | 78.7 | 0.0000 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 141.2 | 12.9 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 2 | 149.6 | 44.6 | 0.0988 | 1 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 272.2 | 11.8 | 0.1196 | 1 |
| [AS212999](https://asrank.caida.org/asns/212999) | 2 | 237.7 | 28.5 | 0.1168 | 2 |
| [AS60757](https://asrank.caida.org/asns/60757) | 2 | 222.0 | 34.0 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 1 | 191.1 | 36.6 | 0.2169 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 1 | 56.9 | 75.7 | 0.0000 | 0 |
| [AS202527](https://asrank.caida.org/asns/202527) | 1 | 41.6 | 42.4 | 0.0490 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 215.2 | 36.7 | 0.1013 | 0 |

### November 2025

Only 8.3% of schools (26 of 313) are underserved (RTT $\geq 244.1$ ms and loss $\geq 0.0732$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **313**
- Underserved (top quartile RTT + loss): **26** (8.3%)
- Thresholds: RTT $\geq 244.1$ ms, loss $\geq 0.0732$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 113 | 220.6 | 20.2 | 0.0000 | 0 |
| [AS41798](https://asrank.caida.org/asns/41798) | 65 | 270.1 | 13.7 | 0.0000 | 22 |
| [AS14593](https://asrank.caida.org/asns/14593) | 58 | 205.5 | 20.1 | 0.0503 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 18 | 236.7 | 12.3 | 0.0007 | 1 |
| [AS206026](https://asrank.caida.org/asns/206026) | 18 | 69.1 | 16.0 | 0.0095 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 12 | 235.7 | 28.9 | 0.0535 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 8 | 258.2 | 3.9 | 0.0032 | 1 |
| [AS50482](https://asrank.caida.org/asns/50482) | 4 | 219.4 | 34.0 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 3 | 240.8 | 36.6 | 0.1018 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 3 | 57.0 | 86.1 | 0.0000 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 2 | 59.3 | 24.9 | 0.0599 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 2 | 118.2 | 16.2 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 2 | 221.5 | 34.7 | 0.0000 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 1 | 252.1 | 7.7 | 0.0894 | 1 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 268.0 | 26.3 | 0.1946 | 1 |
| [AS57013](https://asrank.caida.org/asns/57013) | 1 | 57.2 | 82.2 | 0.0000 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 244.1 | 66.4 | 0.0000 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 217.3 | 44.4 | 0.0947 | 0 |

### December 2025

Only 8.2% of schools (40 of 485) are underserved (RTT $\geq 236.6$ ms and loss $\geq 0.0887$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **485**
- Underserved (top quartile RTT + loss): **40** (8.2%)
- Thresholds: RTT $\geq 236.6$ ms, loss $\geq 0.0887$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 154 | 221.5 | 16.9 | 0.0002 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 149 | 212.1 | 28.5 | 0.0553 | 2 |
| [AS41798](https://asrank.caida.org/asns/41798) | 95 | 260.0 | 12.1 | 0.0023 | 23 |
| [AS200590](https://asrank.caida.org/asns/200590) | 19 | 234.8 | 34.7 | 0.0808 | 3 |
| [AS206026](https://asrank.caida.org/asns/206026) | 14 | 66.7 | 16.3 | 0.0029 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 12 | 247.7 | 13.6 | 0.0022 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 11 | 242.2 | 13.4 | 0.0004 | 1 |
| [AS50482](https://asrank.caida.org/asns/50482) | 6 | 225.4 | 32.9 | 0.0000 | 1 |
| [AS35104](https://asrank.caida.org/asns/35104) | 4 | 94.2 | 16.0 | 0.0000 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 4 | 236.4 | 21.0 | 0.1628 | 2 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 222.8 | 33.1 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 3 | 244.1 | 32.0 | 0.1624 | 2 |
| [AS59443](https://asrank.caida.org/asns/59443) | 3 | 58.0 | 83.9 | 0.0000 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 2 | 68.4 | 2.3 | 0.0072 | 0 |
| [AS29555](https://asrank.caida.org/asns/29555) | 1 | 236.0 | 2.6 | 0.0281 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 324.9 | 6.4 | 0.1622 | 1 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 261.2 | 22.8 | 0.2133 | 1 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 245.5 | 66.3 | 0.0000 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 210.0 | 37.5 | 0.0912 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 1 | 61.0 | 69.3 | 0.0000 | 0 |

### January 2026

Only 5.0% of schools (20 of 400) are underserved (RTT $\geq 255.9$ ms and loss $\geq 0.1056$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **400**
- Underserved (top quartile RTT + loss): **20** (5.0%)
- Thresholds: RTT $\geq 255.9$ ms, loss $\geq 0.1056$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 147 | 219.2 | 17.0 | 0.0047 | 1 |
| [AS41798](https://asrank.caida.org/asns/41798) | 91 | 259.6 | 13.5 | 0.0175 | 16 |
| [AS14593](https://asrank.caida.org/asns/14593) | 63 | 251.6 | 26.8 | 0.0521 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 26 | 81.6 | 17.0 | 0.0026 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 17 | 233.0 | 17.5 | 0.1197 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 16 | 253.3 | 1.9 | 0.0015 | 1 |
| [AS48503](https://asrank.caida.org/asns/48503) | 9 | 129.5 | 9.2 | 0.0010 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 5 | 83.8 | 19.2 | 0.0000 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 4 | 237.0 | 15.8 | 0.1277 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 4 | 94.1 | 51.2 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 222.2 | 29.2 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 3 | 241.5 | 25.6 | 0.1484 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 67.4 | 36.9 | 0.0922 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 2 | 55.0 | 62.3 | 0.0000 | 0 |
| [AS25548](https://asrank.caida.org/asns/25548) | 1 | 229.3 | 25.2 | 0.1294 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 262.3 | 22.0 | 0.2051 | 1 |
| [AS58172](https://asrank.caida.org/asns/58172) | 1 | 266.0 | 3.2 | 0.0002 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 231.7 | 68.9 | 0.0000 | 0 |
| [AS201179](https://asrank.caida.org/asns/201179) | 1 | 210.3 | 37.8 | 0.1025 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 229.5 | 40.3 | 0.1051 | 0 |

### February 2026

Only 7.2% of schools (30 of 415) are underserved (RTT $\geq 256.3$ ms and loss $\geq 0.1055$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **415**
- Underserved (top quartile RTT + loss): **30** (7.2%)
- Thresholds: RTT $\geq 256.3$ ms, loss $\geq 0.1055$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 156 | 217.2 | 16.9 | 0.0162 | 2 |
| [AS41798](https://asrank.caida.org/asns/41798) | 83 | 262.0 | 14.7 | 0.0445 | 25 |
| [AS14593](https://asrank.caida.org/asns/14593) | 73 | 253.2 | 23.5 | 0.0624 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 23 | 231.2 | 34.1 | 0.0875 | 1 |
| [AS206026](https://asrank.caida.org/asns/206026) | 20 | 85.1 | 21.9 | 0.0034 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 12 | 260.8 | 2.0 | 0.0022 | 1 |
| [AS50482](https://asrank.caida.org/asns/50482) | 11 | 212.7 | 31.7 | 0.0000 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 9 | 119.9 | 11.9 | 0.0059 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 5 | 222.5 | 32.8 | 0.0000 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 4 | 54.7 | 20.1 | 0.1007 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 4 | 241.1 | 25.4 | 0.1153 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 3 | 237.3 | 29.7 | 0.1515 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 3 | 96.7 | 54.0 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 2 | 139.9 | 152.0 | 0.0823 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 1 | 223.0 | 25.1 | 0.0000 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 263.9 | 20.6 | 0.1866 | 1 |
| [AS57013](https://asrank.caida.org/asns/57013) | 1 | 55.0 | 62.8 | 0.0726 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 1 | 72.0 | 81.3 | 0.0000 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 222.6 | 74.0 | 0.0000 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 226.3 | 43.7 | 0.1144 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 222.5 | 23.9 | 0.0000 | 0 |

### March 2026

Only 7.9% of schools (34 of 428) are underserved (RTT $\geq 256.1$ ms and loss $\geq 0.1064$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **428**
- Underserved (top quartile RTT + loss): **34** (7.9%)
- Thresholds: RTT $\geq 256.1$ ms, loss $\geq 0.1064$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 145 | 218.2 | 17.5 | 0.0001 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 94 | 249.0 | 29.3 | 0.0521 | 2 |
| [AS41798](https://asrank.caida.org/asns/41798) | 83 | 261.6 | 13.1 | 0.0601 | 29 |
| [AS206026](https://asrank.caida.org/asns/206026) | 27 | 74.5 | 15.3 | 0.0004 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 23 | 234.0 | 42.6 | 0.0849 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 22 | 245.2 | 5.2 | 0.0028 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 6 | 80.8 | 17.4 | 0.0000 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 5 | 211.4 | 14.9 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 223.1 | 33.8 | 0.0000 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 3 | 51.0 | 62.2 | 0.0000 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 3 | 234.1 | 41.0 | 0.1215 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 3 | 104.0 | 35.0 | 0.0000 | 0 |
| [AS197556](https://asrank.caida.org/asns/197556) | 2 | 447.0 | 0.0 | 0.0249 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 1 | 220.9 | 1.8 | 0.0000 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 1 | 259.0 | 21.3 | 0.2339 | 1 |
| [AS48503](https://asrank.caida.org/asns/48503) | 1 | 232.7 | 15.8 | 0.0018 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 259.4 | 25.8 | 0.0001 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 1 | 55.9 | 85.3 | 0.0456 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 1 | 72.2 | 41.0 | 0.0000 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 259.5 | 25.6 | 0.0001 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 1 | 72.4 | 73.9 | 0.0000 | 0 |

### April 2026

Only 8.8% of schools (38 of 431) are underserved (RTT $\geq 256.4$ ms and loss $\geq 0.0978$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **431**
- Underserved (top quartile RTT + loss): **38** (8.8%)
- Thresholds: RTT $\geq 256.4$ ms, loss $\geq 0.0978$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 148 | 217.7 | 21.1 | 0.0033 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 108 | 250.6 | 32.9 | 0.0500 | 3 |
| [AS41798](https://asrank.caida.org/asns/41798) | 77 | 268.2 | 14.6 | 0.0762 | 31 |
| [AS206026](https://asrank.caida.org/asns/206026) | 28 | 65.8 | 11.3 | 0.0003 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 25 | 230.2 | 44.0 | 0.0903 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 16 | 247.3 | 5.2 | 0.0012 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 6 | 146.4 | 35.3 | 0.0000 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 5 | 110.6 | 24.8 | 0.0045 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 213.3 | 35.1 | 0.0000 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 267.4 | 23.0 | 0.1638 | 2 |
| [AS8393](https://asrank.caida.org/asns/8393) | 2 | 170.3 | 19.5 | 0.0007 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 1 | 223.9 | 27.8 | 0.0510 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 264.8 | 24.4 | 0.0001 | 0 |
| [AS59443](https://asrank.caida.org/asns/59443) | 1 | 72.1 | 61.7 | 0.0000 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 1 | 61.8 | 85.1 | 0.0447 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 1 | 48.3 | 34.0 | 0.0373 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 217.3 | 70.6 | 0.0000 | 0 |
| [AS207333](https://asrank.caida.org/asns/207333) | 1 | 205.0 | 12.0 | 0.0000 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 232.2 | 45.1 | 0.0955 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 217.7 | 29.1 | 0.0000 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 1 | 236.9 | 33.0 | 0.1750 | 0 |

### May 2026

Only 8.6% of schools (31 of 361) are underserved (RTT $\geq 257.9$ ms and loss $\geq 0.1090$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **361**
- Underserved (top quartile RTT + loss): **31** (8.6%)
- Thresholds: RTT $\geq 257.9$ ms, loss $\geq 0.1090$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 121 | 218.9 | 23.6 | 0.0027 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 121 | 251.0 | 27.9 | 0.0473 | 3 |
| [AS41798](https://asrank.caida.org/asns/41798) | 43 | 266.6 | 13.1 | 0.0621 | 14 |
| [AS200590](https://asrank.caida.org/asns/200590) | 18 | 285.1 | 29.1 | 0.1290 | 10 |
| [AS35104](https://asrank.caida.org/asns/35104) | 14 | 226.7 | 24.8 | 0.1115 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 11 | 180.6 | 16.6 | 0.0004 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 9 | 208.6 | 35.7 | 0.0000 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 6 | 246.9 | 13.5 | 0.0011 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 273.7 | 26.7 | 0.0000 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 2 | 55.2 | 73.4 | 0.0829 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 2 | 235.5 | 42.1 | 0.1333 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 265.8 | 27.6 | 0.1832 | 2 |
| [AS48503](https://asrank.caida.org/asns/48503) | 2 | 194.1 | 33.1 | 0.0152 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 1 | 81.4 | 27.6 | 0.0000 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 1 | 66.0 | 1.8 | 0.0708 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 77.4 | 22.4 | 0.1215 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 260.0 | 25.8 | 0.0001 | 0 |
| [AS200218](https://asrank.caida.org/asns/200218) | 1 | 276.7 | 17.3 | 0.0000 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 1 | 78.3 | 65.5 | 0.0000 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 238.1 | 37.4 | 0.1211 | 0 |

### June 2026

Only 6.2% of schools (12 of 194) are underserved (RTT $\geq 256.7$ ms and loss $\geq 0.1077$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **194**
- Underserved (top quartile RTT + loss): **12** (6.2%)
- Thresholds: RTT $\geq 256.7$ ms, loss $\geq 0.1077$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 66 | 251.3 | 32.3 | 0.0423 | 2 |
| [AS9198](https://asrank.caida.org/asns/9198) | 65 | 216.1 | 26.0 | 0.0538 | 0 |
| [AS41798](https://asrank.caida.org/asns/41798) | 13 | 263.4 | 22.7 | 0.0423 | 3 |
| [AS200590](https://asrank.caida.org/asns/200590) | 13 | 294.5 | 35.4 | 0.0426 | 5 |
| [AS29355](https://asrank.caida.org/asns/29355) | 8 | 241.2 | 60.5 | 0.0000 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 8 | 165.0 | 13.0 | 0.0010 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 4 | 85.8 | 37.3 | 0.0000 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 4 | 80.1 | 48.6 | 0.0004 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 273.8 | 26.6 | 0.0000 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 2 | 75.4 | 1.7 | 0.0536 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 2 | 169.1 | 35.9 | 0.0355 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 266.9 | 24.2 | 0.2006 | 2 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 80.1 | 20.2 | 0.1293 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 262.8 | 25.5 | 0.0001 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 273.6 | 10.4 | 0.0000 | 0 |

### July 2026

Only 6.8% of schools (9 of 132) are underserved (RTT $\geq 257.2$ ms and loss $\geq 0.1097$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **132**
- Underserved (top quartile RTT + loss): **9** (6.8%)
- Thresholds: RTT $\geq 257.2$ ms, loss $\geq 0.1097$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 38 | 216.2 | 24.0 | 0.0487 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 30 | 247.9 | 31.2 | 0.0323 | 0 |
| [AS41798](https://asrank.caida.org/asns/41798) | 20 | 271.2 | 9.1 | 0.0099 | 6 |
| [AS200590](https://asrank.caida.org/asns/200590) | 15 | 237.3 | 33.4 | 0.0814 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 7 | 243.7 | 9.7 | 0.0006 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 6 | 171.1 | 23.7 | 0.0110 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 4 | 156.0 | 36.5 | 0.0000 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 224.4 | 34.5 | 0.0000 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 3 | 238.1 | 40.3 | 0.0005 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 264.2 | 28.3 | 0.1855 | 2 |
| [AS208077](https://asrank.caida.org/asns/208077) | 1 | 85.7 | 67.2 | 0.0000 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 224.1 | 45.3 | 0.1233 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 224.4 | 10.3 | 0.0000 | 0 |

### August 2026

Only 5.8% of schools (19 of 329) are underserved (RTT $\geq 251.1$ ms and loss $\geq 0.1142$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **329**
- Underserved (top quartile RTT + loss): **19** (5.8%)
- Thresholds: RTT $\geq 251.1$ ms, loss $\geq 0.1142$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 118 | 212.0 | 19.5 | 0.0180 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 85 | 249.2 | 36.3 | 0.0481 | 3 |
| [AS41798](https://asrank.caida.org/asns/41798) | 44 | 270.5 | 19.0 | 0.0103 | 8 |
| [AS200590](https://asrank.caida.org/asns/200590) | 22 | 234.0 | 38.0 | 0.0516 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 10 | 220.7 | 21.8 | 0.0046 | 1 |
| [AS35104](https://asrank.caida.org/asns/35104) | 9 | 224.4 | 10.6 | 0.1166 | 1 |
| [AS29355](https://asrank.caida.org/asns/29355) | 9 | 274.7 | 2.3 | 0.0002 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 8 | 214.4 | 34.0 | 0.0000 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 4 | 104.2 | 3.2 | 0.0099 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 225.2 | 34.2 | 0.0000 | 0 |
| [AS208077](https://asrank.caida.org/asns/208077) | 3 | 77.7 | 81.6 | 0.0000 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 2 | 244.9 | 16.7 | 0.1335 | 1 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 265.3 | 22.5 | 0.1979 | 2 |
| [AS29555](https://asrank.caida.org/asns/29555) | 1 | 251.1 | 0.8 | 0.0000 | 0 |
| [AS58289](https://asrank.caida.org/asns/58289) | 1 | 247.8 | 22.0 | 0.0686 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 87.3 | 18.6 | 0.1628 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 1 | 213.6 | 33.1 | 0.0000 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 265.4 | 27.9 | 0.0609 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 263.3 | 27.1 | 0.0001 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 219.9 | 46.2 | 0.0978 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 1 | 235.0 | 38.4 | 0.1335 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 1 | 257.7 | 10.8 | 0.0004 | 0 |

### September 2026

Only 6.1% of schools (22 of 359) are underserved (RTT $\geq 274.0$ ms and loss $\geq 0.0952$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **359**
- Underserved (top quartile RTT + loss): **22** (6.1%)
- Thresholds: RTT $\geq 274.0$ ms, loss $\geq 0.0952$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 120 | 262.5 | 20.1 | 0.0050 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 89 | 274.2 | 25.2 | 0.0668 | 12 |
| [AS41798](https://asrank.caida.org/asns/41798) | 41 | 237.3 | 18.7 | 0.0014 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 34 | 68.2 | 14.9 | 0.0008 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 22 | 247.9 | 13.2 | 0.0089 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 13 | 120.9 | 22.5 | 0.0000 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 10 | 294.6 | 23.3 | 0.0810 | 5 |
| [AS8393](https://asrank.caida.org/asns/8393) | 4 | 249.5 | 11.1 | 0.0016 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 4 | 89.8 | 30.7 | 0.0258 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 244.7 | 28.8 | 0.0000 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 3 | 109.5 | 5.2 | 0.0011 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 245.0 | 24.6 | 0.2016 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 2 | 239.3 | 29.5 | 0.0000 | 0 |
| [AS211028](https://asrank.caida.org/asns/211028) | 2 | 206.5 | 38.5 | 0.1657 | 1 |
| [AS208448](https://asrank.caida.org/asns/208448) | 2 | 243.1 | 22.8 | 0.0705 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 2 | 72.7 | 18.1 | 0.0130 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 267.2 | 8.0 | 0.2032 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 237.0 | 31.5 | 0.0000 | 0 |
| [AS58289](https://asrank.caida.org/asns/58289) | 1 | 254.0 | 36.4 | 0.0598 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 246.1 | 9.2 | 0.0000 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 1 | 243.7 | 10.3 | 0.0000 | 0 |

### October 2026

Only 5.2% of schools (19 of 363) are underserved (RTT $\geq 272.1$ ms and loss $\geq 0.1009$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **363**
- Underserved (top quartile RTT + loss): **19** (5.2%)
- Thresholds: RTT $\geq 272.1$ ms, loss $\geq 0.1009$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 131 | 257.1 | 18.7 | 0.0072 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 82 | 275.0 | 22.7 | 0.0594 | 11 |
| [AS41798](https://asrank.caida.org/asns/41798) | 47 | 237.9 | 20.7 | 0.0013 | 0 |
| [AS206026](https://asrank.caida.org/asns/206026) | 31 | 69.5 | 21.1 | 0.0188 | 1 |
| [AS35104](https://asrank.caida.org/asns/35104) | 18 | 243.1 | 14.7 | 0.0000 | 0 |
| [AS29355](https://asrank.caida.org/asns/29355) | 9 | 138.1 | 14.9 | 0.0077 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 8 | 300.1 | 19.4 | 0.1091 | 4 |
| [AS50482](https://asrank.caida.org/asns/50482) | 7 | 267.2 | 24.6 | 0.0000 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 5 | 91.9 | 18.5 | 0.0464 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 4 | 245.9 | 24.0 | 0.0001 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 4 | 240.6 | 28.0 | 0.0022 | 0 |
| [AS211028](https://asrank.caida.org/asns/211028) | 3 | 140.5 | 35.2 | 0.1523 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 3 | 91.8 | 6.5 | 0.0238 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 2 | 254.8 | 5.7 | 0.0148 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 244.4 | 21.8 | 0.2163 | 0 |
| [AS39824](https://asrank.caida.org/asns/39824) | 2 | 238.2 | 30.5 | 0.0000 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 266.8 | 9.2 | 0.1656 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 239.8 | 30.1 | 0.0002 | 0 |
| [AS58289](https://asrank.caida.org/asns/58289) | 1 | 255.7 | 9.9 | 0.0721 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 238.6 | 24.1 | 0.0038 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 230.6 | 42.3 | 0.1296 | 0 |

### November 2026

Only 7.9% of schools (29 of 366) are underserved (RTT $\geq 296.7$ ms and loss $\geq 0.1014$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **366**
- Underserved (top quartile RTT + loss): **29** (7.9%)
- Thresholds: RTT $\geq 296.7$ ms, loss $\geq 0.1014$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 121 | 247.6 | 17.1 | 0.0018 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 102 | 300.2 | 21.5 | 0.0552 | 16 |
| [AS41798](https://asrank.caida.org/asns/41798) | 40 | 262.7 | 19.2 | 0.0000 | 2 |
| [AS206026](https://asrank.caida.org/asns/206026) | 19 | 89.2 | 23.5 | 0.0238 | 0 |
| [AS35104](https://asrank.caida.org/asns/35104) | 17 | 264.4 | 7.6 | 0.0000 | 0 |
| [AS50482](https://asrank.caida.org/asns/50482) | 10 | 209.4 | 19.8 | 0.0000 | 0 |
| [AS200590](https://asrank.caida.org/asns/200590) | 10 | 308.5 | 15.7 | 0.1419 | 7 |
| [AS29355](https://asrank.caida.org/asns/29355) | 8 | 320.7 | 5.3 | 0.0104 | 0 |
| [AS21299](https://asrank.caida.org/asns/21299) | 6 | 97.8 | 1.3 | 0.0247 | 0 |
| [AS8393](https://asrank.caida.org/asns/8393) | 5 | 267.9 | 19.9 | 0.0001 | 0 |
| [AS48503](https://asrank.caida.org/asns/48503) | 5 | 286.6 | 10.4 | 0.0098 | 0 |
| [AS212999](https://asrank.caida.org/asns/212999) | 3 | 297.0 | 20.3 | 0.1688 | 2 |
| [AS39824](https://asrank.caida.org/asns/39824) | 3 | 264.7 | 25.5 | 0.0011 | 0 |
| [AS60757](https://asrank.caida.org/asns/60757) | 3 | 271.4 | 22.2 | 0.0000 | 0 |
| [AS214830](https://asrank.caida.org/asns/214830) | 2 | 272.4 | 4.5 | 0.0152 | 0 |
| [AS57013](https://asrank.caida.org/asns/57013) | 2 | 265.9 | 44.8 | 0.0513 | 0 |
| [AS51997](https://asrank.caida.org/asns/51997) | 2 | 268.3 | 22.3 | 0.1970 | 0 |
| [AS35566](https://asrank.caida.org/asns/35566) | 1 | 268.1 | 11.0 | 0.1525 | 0 |
| [AS43873](https://asrank.caida.org/asns/43873) | 1 | 266.1 | 26.3 | 0.0000 | 0 |
| [AS58289](https://asrank.caida.org/asns/58289) | 1 | 276.5 | 1.2 | 0.0058 | 0 |
| [AS202293](https://asrank.caida.org/asns/202293) | 1 | 262.5 | 26.2 | 0.0011 | 0 |
| [AS208946](https://asrank.caida.org/asns/208946) | 1 | 260.0 | 10.2 | 0.0000 | 0 |
| [AS208448](https://asrank.caida.org/asns/208448) | 1 | 275.8 | 34.4 | 0.1267 | 0 |
| [AS211028](https://asrank.caida.org/asns/211028) | 1 | 298.7 | 6.9 | 0.1510 | 1 |
| [AS214200](https://asrank.caida.org/asns/214200) | 1 | 187.6 | 7.5 | 0.0093 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 8,621 of 9,092 traceroutes (94.8%) were attributed to a school, covering 372 of 493 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 2309 client IPs carry 372 schools: counting IPs overstates the school count by $6.21\times$. 169 IPs (7.3%) serve more than one school (up to 9), and 245 schools (65.9%) appear on more than one IP (up to 55). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 321 schools with at least 5 attributed tests, median RTT across schools is 267 ms and 18 (5.6%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 35.0% of their tests on average, and take a median of 4 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 24% of the variance in school median RTT (log scale; 13 ISPs, 303 schools), leaving 76% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.68$ | $<10^{-4}$ | 321 | yes |
| AS path length vs median RTT | $+0.61$ | $<10^{-4}$ | 321 | yes |
| Transit countries vs median RTT | $+0.56$ | $<10^{-4}$ | 321 | yes |
| Path churn vs median loss | $+0.11$ | $0.041$ | 321 | yes |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 8 distinct IXPs; 2,689 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2,179 | 25.3% | 221 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), Kar-Tel LLC ([AS9198](https://asrank.caida.org/asns/9198)) |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 280 | 3.2% | 76 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), TNS-Plus LLP ([AS206026](https://asrank.caida.org/asns/206026)) |
| [MSK-IX Moscow](https://www.peeringdb.com/search?q=MSK-IX%20Moscow) | 260 | 3.0% | 38 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)), JSC Transtelecom ([AS41798](https://asrank.caida.org/asns/41798)) |
| [NL-ix](https://www.peeringdb.com/search?q=NL-ix) | 26 | 0.3% | 10 | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)), TNS-Plus LLP ([AS206026](https://asrank.caida.org/asns/206026)) |
| [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 21 | 0.2% | 11 | Kar-Tel LLC ([AS9198](https://asrank.caida.org/asns/9198)), LLP Asket ([AS51997](https://asrank.caida.org/asns/51997)) |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 21 | 0.2% | 14 | JSC Kazakhtelecom ([AS197556](https://asrank.caida.org/asns/197556)), JSC Kazakhtelecom ([AS48503](https://asrank.caida.org/asns/48503)) |
| [Netnod Helsinki BLUE -- MTU9K](https://www.peeringdb.com/search?q=Netnod%20Helsinki%20BLUE%20--%20MTU9K) | 11 | 0.1% | 8 | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)) |
| [Netnod Stockholm GREEN -- MTU1500](https://www.peeringdb.com/search?q=Netnod%20Stockholm%20GREEN%20--%20MTU1500) | 5 | 0.1% | 5 | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)), JSC Kazakhtelecom ([AS48503](https://asrank.caida.org/asns/48503)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `9b79993c` | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)) | Kentau-South Kazakhstan-KZ | 21 | 368 | 0.2 | 0.012 | 76% | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 8 |  |
| `7795dbcf` | JSC Kazakhtelecom ([AS48503](https://asrank.caida.org/asns/48503)) | Kentau-South Kazakhstan-KZ | 5 | 347 | 0.2 | 0.138 | 80% | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 5 | yes |
| `9194f0cb` | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)) | Turkistan-South Kazakhstan-KZ | 28 | 345 | 3.0 | 0.001 | 32% | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 9 |  |
| `60912f96` | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)) | Almaty-Almaty-KZ | 18 | 336 | 14.5 | 0.006 | 78% | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 6 |  |
| `0114e649` | Kar-Tel LLC ([AS9198](https://asrank.caida.org/asns/9198)) | Nur-Sultan-Astana-KZ | 17 | 331 | 4.2 | 0.025 | 18% | [Equinix Singapore](https://www.peeringdb.com/search?q=Equinix%20Singapore) | 4 |  |
| `3351c748` | Kcell JSC ([AS29355](https://asrank.caida.org/asns/29355)) | Turkistan-South Kazakhstan-KZ | 5 | 330 | 2.3 | 0.001 | 40% | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 9 |  |
| `62ee7677` | JSC Kazakhtelecom ([AS50482](https://asrank.caida.org/asns/50482)) | Qyzylorda-Qyzylorda-KZ | 20 | 329 | 8.9 | 0.009 | 95% | [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 7 |  |
| `273eda3d` | TNS-Plus LLP ([AS206026](https://asrank.caida.org/asns/206026)) | Kentau-South Kazakhstan-KZ | 5 | 326 | 6.7 | 0.001 | 20% | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 5 |  |
| `233ca217` | TNS-Plus LLP ([AS206026](https://asrank.caida.org/asns/206026)) | Shymkent-South Kazakhstan-KZ | 14 | 325 | 4.9 | 0.004 | 36% | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 6 |  |
| `3077046c` | Mobile Telecom-Service LLP ([AS29555](https://asrank.caida.org/asns/29555)) | Almaty-Almaty-KZ | 11 | 325 | 17.5 | 0.009 | 9% | [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 6 |  |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Kar-Tel LLC | [AS9198](https://asrank.caida.org/asns/9198) | 101 | 259 | 96 | 21% ± 32% | 0 |
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 46 | 298 | 15 | 81% ± 14% | 7 |
| JSC Transtelecom | [AS41798](https://asrank.caida.org/asns/41798) | 39 | 265 | 15 | 7% ± 21% | 1 |
| TNS-Plus LLP | [AS206026](https://asrank.caida.org/asns/206026) | 39 | 118 | 200 | 19% ± 22% | 0 |
| Kcell JSC | [AS29355](https://asrank.caida.org/asns/29355) | 19 | 297 | 207 | 29% ± 25% | 0 |
| JSC Kaztranscom | [AS35104](https://asrank.caida.org/asns/35104) | 15 | 267 | 138 | 21% ± 13% | 0 |
| NLS Kazakhstan LLC | [AS200590](https://asrank.caida.org/asns/200590) | 10 | 306 | 7 | 85% ± 7% | 7 |
| JSC Kazakhtelecom | [AS48503](https://asrank.caida.org/asns/48503) | 9 | 287 | 29 | 53% ± 28% | 1 |
| JSC Kazakhtelecom | [AS50482](https://asrank.caida.org/asns/50482) | 9 | 293 | 184 | 59% ± 42% | 0 |
| Kar-Tel LLC | [AS21299](https://asrank.caida.org/asns/21299) | 5 | 95 | 81 | 29% ± 32% | 0 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 3,896 of 8,621 attributed tests (45.2%) reported a Wi-Fi link, across 185 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **25% of Wi-Fi tests (988, across 117 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.10 km from the school GIGA has registered, but 53 km at the 90th percentile and 3892 km at worst, with 762 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 153 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 8 | 89% |
| Generation | 802.11ac | 1 | 11% |
| Band | 2.4 GHz | 8 | 89% |
| Band | 5 GHz | 1 | 11% |
| Security | WPA2 | 7 | 78% |
| Security | WPA3 | 1 | 11% |
| Security | Open | 1 | 11% |

1 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 72 Mb/s against a median measured 7.8 Mb/s — a ratio of 0.08. Only 1.4% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 8 | 6.5 | 72 | -60 | 308 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 8 | 6.5 | 72 | 308 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **171.2 ms** between the best hour (04:00, 47.1 ms) and the worst (13:00, 218.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,974 tests); quietest: 04:00 (37)
- Median RTT: best at 04:00 (47.1 ms), worst at 13:00 (218.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 4,284 | 206.7 | 13.9 | 0.0071 |
| Tuesday | 3,590 | 208.1 | 15.0 | 0.0037 |
| Wednesday | 3,196 | 210.3 | 14.6 | 0.0050 |
| Thursday | 3,362 | 209.2 | 14.9 | 0.0068 |
| Friday | 3,321 | 206.9 | 16.0 | 0.0116 |
| Saturday | 646 | 77.8 | 14.2 | 0.0244 |
| Sunday | 692 | 76.1 | 7.6 | 0.0381 |

- Tests/day: mean=1,273, min=30, max=3,302
- IPs/day: mean=273

### February 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **176.2 ms** between the best hour (06:00, 40.3 ms) and the worst (07:00, 216.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (9,425 tests); quietest: 06:00 (158)
- Median RTT: best at 06:00 (40.3 ms), worst at 07:00 (216.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 13,777 | 210.9 | 15.1 | 0.0088 |
| Tuesday | 11,183 | 208.8 | 15.2 | 0.0047 |
| Wednesday | 11,795 | 209.5 | 16.0 | 0.0073 |
| Thursday | 10,904 | 208.0 | 15.8 | 0.0065 |
| Friday | 9,460 | 207.7 | 16.1 | 0.0070 |
| Saturday | 2,507 | 77.1 | 7.5 | 0.0301 |
| Sunday | 2,699 | 73.4 | 6.3 | 0.0217 |

- Tests/day: mean=1,731, min=3, max=3,789
- IPs/day: mean=282

### March 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **159.1 ms** between the best hour (06:00, 49.3 ms) and the worst (11:00, 208.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (11,631 tests); quietest: 06:00 (387)
- Median RTT: best at 06:00 (49.3 ms), worst at 11:00 (208.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10,604 | 202.7 | 16.8 | 0.0084 |
| Tuesday | 14,402 | 203.5 | 15.2 | 0.0121 |
| Wednesday | 15,690 | 205.2 | 17.9 | 0.0081 |
| Thursday | 13,632 | 207.1 | 17.0 | 0.0078 |
| Friday | 11,994 | 201.6 | 15.6 | 0.0085 |
| Saturday | 4,312 | 67.7 | 6.8 | 0.0564 |
| Sunday | 3,644 | 67.1 | 8.4 | 0.0383 |

- Tests/day: mean=1,905, min=9, max=5,656
- IPs/day: mean=247

### April 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **178.5 ms** between the best hour (05:00, 39.5 ms) and the worst (07:00, 217.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (8,254 tests); quietest: 06:00 (304)
- Median RTT: best at 05:00 (39.5 ms), worst at 07:00 (217.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 10,701 | 87.6 | 15.8 | 0.0152 |
| Tuesday | 10,639 | 104.9 | 15.8 | 0.0157 |
| Wednesday | 12,563 | 95.1 | 16.7 | 0.0155 |
| Thursday | 10,046 | 94.1 | 16.6 | 0.0117 |
| Friday | 9,517 | 87.1 | 16.4 | 0.0200 |
| Saturday | 4,208 | 59.5 | 4.8 | 0.0422 |
| Sunday | 4,011 | 54.2 | 4.8 | 0.0509 |

- Tests/day: mean=1,623, min=26, max=3,799
- IPs/day: mean=256

### May 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **167.1 ms** between the best hour (06:00, 42.7 ms) and the worst (09:00, 209.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (8,423 tests); quietest: 06:00 (557)
- Median RTT: best at 06:00 (42.7 ms), worst at 09:00 (209.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 12,670 | 87.1 | 15.1 | 0.0123 |
| Tuesday | 13,302 | 84.1 | 15.9 | 0.0138 |
| Wednesday | 11,725 | 79.7 | 13.8 | 0.0224 |
| Thursday | 9,670 | 74.1 | 13.6 | 0.0290 |
| Friday | 10,253 | 73.3 | 13.5 | 0.0226 |
| Saturday | 5,314 | 51.5 | 4.8 | 0.0752 |
| Sunday | 5,103 | 56.2 | 5.3 | 0.0615 |

- Tests/day: mean=1,745, min=6, max=4,104
- IPs/day: mean=247

### June 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **170.2 ms** between the best hour (05:00, 39.9 ms) and the worst (09:00, 210.1 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (6,143 tests); quietest: 06:00 (457)
- Median RTT: best at 05:00 (39.9 ms), worst at 09:00 (210.1 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 9,472 | 65.6 | 9.3 | 0.0345 |
| Tuesday | 8,219 | 64.0 | 10.3 | 0.0375 |
| Wednesday | 8,048 | 67.7 | 11.1 | 0.0363 |
| Thursday | 7,479 | 62.7 | 11.0 | 0.0303 |
| Friday | 6,002 | 59.4 | 8.2 | 0.0423 |
| Saturday | 4,334 | 50.3 | 4.1 | 0.0663 |
| Sunday | 5,013 | 52.9 | 3.8 | 0.0684 |

- Tests/day: mean=1,278, min=6, max=3,367
- IPs/day: mean=178

### July 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **190.7 ms** between the best hour (05:00, 35.5 ms) and the worst (09:00, 226.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,770 tests); quietest: 06:00 (25)
- Median RTT: best at 05:00 (35.5 ms), worst at 09:00 (226.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,646 | 193.3 | 12.9 | 0.0212 |
| Tuesday | 1,954 | 212.9 | 16.7 | 0.0131 |
| Wednesday | 1,652 | 218.5 | 15.5 | 0.0277 |
| Thursday | 1,540 | 215.1 | 15.0 | 0.0138 |
| Friday | 1,359 | 204.0 | 13.1 | 0.0316 |
| Saturday | 504 | 66.4 | 6.8 | 0.0596 |
| Sunday | 400 | 78.5 | 6.3 | 0.0588 |

- Tests/day: mean=232, min=1, max=606
- IPs/day: mean=50

### August 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **270.4 ms** between the best hour (23:00, 83.6 ms) and the worst (01:00, 354.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,524 tests); quietest: 05:00 (5)
- Median RTT: best at 23:00 (83.6 ms), worst at 01:00 (354.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 887 | 244.0 | 13.4 | 0.0029 |
| Tuesday | 965 | 240.8 | 15.7 | 0.0055 |
| Wednesday | 1,061 | 232.7 | 14.8 | 0.0027 |
| Thursday | 1,001 | 238.1 | 14.7 | 0.0025 |
| Friday | 1,105 | 245.6 | 13.8 | 0.0052 |
| Saturday | 238 | 228.7 | 8.9 | 0.0290 |
| Sunday | 258 | 236.1 | 7.0 | 0.0246 |

- Tests/day: mean=141, min=2, max=399
- IPs/day: mean=79

### September 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **208.6 ms** between the best hour (01:00, 84.7 ms) and the worst (21:00, 293.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,962 tests); quietest: 05:00 (5)
- Median RTT: best at 01:00 (84.7 ms), worst at 21:00 (293.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,086 | 231.6 | 15.5 | 0.0020 |
| Tuesday | 2,476 | 233.0 | 16.0 | 0.0020 |
| Wednesday | 1,746 | 233.2 | 15.5 | 0.0008 |
| Thursday | 1,794 | 228.5 | 15.1 | 0.0026 |
| Friday | 1,983 | 227.9 | 16.6 | 0.0024 |
| Saturday | 292 | 238.5 | 9.0 | 0.0024 |
| Sunday | 315 | 250.7 | 6.7 | 0.0041 |

- Tests/day: mean=345, min=1, max=764
- IPs/day: mean=165

### October 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **194.1 ms** between the best hour (03:00, 42.6 ms) and the worst (06:00, 236.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,598 tests); quietest: 04:00 (4)
- Median RTT: best at 03:00 (42.6 ms), worst at 06:00 (236.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,572 | 220.8 | 16.6 | 0.0032 |
| Tuesday | 1,574 | 218.9 | 16.6 | 0.0022 |
| Wednesday | 1,740 | 221.8 | 15.1 | 0.0041 |
| Thursday | 1,785 | 220.0 | 16.3 | 0.0021 |
| Friday | 1,442 | 221.7 | 17.0 | 0.0018 |
| Saturday | 192 | 221.7 | 11.0 | 0.0061 |
| Sunday | 216 | 217.9 | 9.0 | 0.0089 |

- Tests/day: mean=266, min=3, max=729
- IPs/day: mean=118

### November 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **194.4 ms** between the best hour (02:00, 34.8 ms) and the worst (07:00, 229.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,259 tests); quietest: 05:00 (2)
- Median RTT: best at 02:00 (34.8 ms), worst at 07:00 (229.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,044 | 202.9 | 16.0 | 0.0018 |
| Tuesday | 1,031 | 204.5 | 16.3 | 0.0011 |
| Wednesday | 1,014 | 199.0 | 17.8 | 0.0011 |
| Thursday | 1,043 | 193.8 | 17.6 | 0.0029 |
| Friday | 1,507 | 223.8 | 17.2 | 0.0023 |
| Saturday | 214 | 159.1 | 16.0 | 0.0061 |
| Sunday | 260 | 111.3 | 12.2 | 0.0079 |

- Tests/day: mean=197, min=4, max=629
- IPs/day: mean=100

### December 2025

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **98.3 ms** between the best hour (04:00, 142.4 ms) and the worst (20:00, 240.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,766 tests); quietest: 04:00 (4)
- Median RTT: best at 04:00 (142.4 ms), worst at 20:00 (240.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,828 | 226.1 | 17.3 | 0.0017 |
| Tuesday | 2,363 | 224.5 | 16.9 | 0.0039 |
| Wednesday | 2,338 | 226.5 | 17.4 | 0.0019 |
| Thursday | 2,521 | 224.9 | 17.0 | 0.0030 |
| Friday | 2,260 | 224.5 | 18.2 | 0.0019 |
| Saturday | 324 | 220.7 | 11.8 | 0.0053 |
| Sunday | 290 | 220.0 | 10.7 | 0.0119 |

- Tests/day: mean=331, min=4, max=690
- IPs/day: mean=152

### January 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **156.2 ms** between the best hour (02:00, 97.6 ms) and the worst (04:00, 253.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,574 tests); quietest: 04:00 (4)
- Median RTT: best at 02:00 (97.6 ms), worst at 04:00 (253.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,268 | 232.5 | 16.2 | 0.0052 |
| Tuesday | 2,380 | 232.9 | 17.3 | 0.0046 |
| Wednesday | 2,081 | 230.1 | 17.0 | 0.0065 |
| Thursday | 2,498 | 231.1 | 17.2 | 0.0052 |
| Friday | 2,430 | 231.4 | 17.1 | 0.0038 |
| Saturday | 403 | 227.8 | 11.7 | 0.0161 |
| Sunday | 332 | 228.6 | 7.6 | 0.0161 |

- Tests/day: mean=335, min=2, max=682
- IPs/day: mean=146

### February 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **172.1 ms** between the best hour (01:00, 97.7 ms) and the worst (22:00, 269.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,756 tests); quietest: 02:00 (5)
- Median RTT: best at 01:00 (97.7 ms), worst at 22:00 (269.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,779 | 239.1 | 15.4 | 0.0084 |
| Tuesday | 2,720 | 233.7 | 17.1 | 0.0098 |
| Wednesday | 2,692 | 232.1 | 15.9 | 0.0085 |
| Thursday | 2,676 | 236.2 | 16.2 | 0.0111 |
| Friday | 2,517 | 233.2 | 17.3 | 0.0092 |
| Saturday | 376 | 234.0 | 9.9 | 0.0440 |
| Sunday | 420 | 234.2 | 8.7 | 0.0137 |

- Tests/day: mean=417, min=1, max=739
- IPs/day: mean=183

### March 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **164.3 ms** between the best hour (01:00, 98.0 ms) and the worst (05:00, 262.3 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,126 tests); quietest: 03:00 (1)
- Median RTT: best at 01:00 (98.0 ms), worst at 05:00 (262.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,369 | 237.5 | 15.1 | 0.0105 |
| Tuesday | 2,643 | 237.7 | 16.4 | 0.0068 |
| Wednesday | 1,696 | 236.3 | 16.0 | 0.0047 |
| Thursday | 1,932 | 236.7 | 16.8 | 0.0042 |
| Friday | 1,556 | 236.5 | 19.3 | 0.0047 |
| Saturday | 291 | 236.3 | 18.6 | 0.0205 |
| Sunday | 401 | 236.2 | 13.5 | 0.0052 |

- Tests/day: mean=279, min=3, max=1,157
- IPs/day: mean=120

### April 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **187.3 ms** between the best hour (03:00, 67.1 ms) and the worst (22:00, 254.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,150 tests); quietest: 03:00 (1)
- Median RTT: best at 03:00 (67.1 ms), worst at 22:00 (254.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,072 | 237.8 | 20.4 | 0.0053 |
| Tuesday | 2,070 | 237.5 | 20.6 | 0.0061 |
| Wednesday | 2,364 | 239.4 | 20.5 | 0.0046 |
| Thursday | 2,630 | 236.7 | 20.2 | 0.0099 |
| Friday | 1,872 | 238.3 | 21.6 | 0.0058 |
| Saturday | 292 | 198.5 | 15.6 | 0.0022 |
| Sunday | 302 | 231.7 | 14.8 | 0.0102 |

- Tests/day: mean=374, min=4, max=682
- IPs/day: mean=170

### May 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **90.7 ms** between the best hour (01:00, 196.8 ms) and the worst (02:00, 287.5 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,712 tests); quietest: 02:00 (1)
- Median RTT: best at 01:00 (196.8 ms), worst at 02:00 (287.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,319 | 240.5 | 21.3 | 0.0078 |
| Tuesday | 1,848 | 239.8 | 21.3 | 0.0054 |
| Wednesday | 1,509 | 243.7 | 21.3 | 0.0085 |
| Thursday | 1,443 | 238.6 | 21.9 | 0.0020 |
| Friday | 1,747 | 240.5 | 22.8 | 0.0074 |
| Saturday | 269 | 239.0 | 21.2 | 0.0052 |
| Sunday | 331 | 239.0 | 18.0 | 0.0121 |

- Tests/day: mean=242, min=2, max=623
- IPs/day: mean=113

### June 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **205.9 ms** between the best hour (00:00, 128.9 ms) and the worst (04:00, 334.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,233 tests); quietest: 01:00 (2)
- Median RTT: best at 00:00 (128.9 ms), worst at 04:00 (334.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 993 | 240.4 | 22.1 | 0.0075 |
| Tuesday | 953 | 238.2 | 24.7 | 0.0083 |
| Wednesday | 817 | 238.0 | 20.3 | 0.0057 |
| Thursday | 734 | 238.0 | 21.2 | 0.0106 |
| Friday | 677 | 233.8 | 25.4 | 0.0115 |
| Saturday | 156 | 239.5 | 19.1 | 0.0053 |
| Sunday | 131 | 243.8 | 16.5 | 0.0027 |

- Tests/day: mean=139, min=3, max=266
- IPs/day: mean=73

### July 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **133.5 ms** between the best hour (03:00, 114.9 ms) and the worst (22:00, 248.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (735 tests); quietest: 04:00 (2)
- Median RTT: best at 03:00 (114.9 ms), worst at 22:00 (248.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 430 | 237.8 | 20.9 | 0.0137 |
| Tuesday | 585 | 236.6 | 24.5 | 0.0087 |
| Wednesday | 624 | 236.4 | 21.2 | 0.0176 |
| Thursday | 601 | 237.3 | 24.8 | 0.0138 |
| Friday | 600 | 232.0 | 21.1 | 0.0201 |
| Saturday | 116 | 233.3 | 23.5 | 0.0010 |
| Sunday | 118 | 242.2 | 17.5 | 0.0089 |

- Tests/day: mean=81, min=1, max=166
- IPs/day: mean=40

### August 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **132.1 ms** between the best hour (03:00, 113.9 ms) and the worst (20:00, 246.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (2,142 tests); quietest: 04:00 (3)
- Median RTT: best at 03:00 (113.9 ms), worst at 20:00 (246.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,752 | 234.4 | 19.3 | 0.0096 |
| Tuesday | 1,389 | 226.8 | 18.3 | 0.0080 |
| Wednesday | 1,432 | 226.1 | 20.3 | 0.0100 |
| Thursday | 1,436 | 229.0 | 18.7 | 0.0074 |
| Friday | 1,200 | 231.5 | 21.4 | 0.0062 |
| Saturday | 382 | 234.6 | 21.3 | 0.0089 |
| Sunday | 411 | 235.3 | 17.9 | 0.0355 |

- Tests/day: mean=205, min=2, max=426
- IPs/day: mean=100

### September 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **200.2 ms** between the best hour (02:00, 93.7 ms) and the worst (05:00, 293.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,478 tests); quietest: 03:00 (6)
- Median RTT: best at 02:00 (93.7 ms), worst at 05:00 (293.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,584 | 241.9 | 19.1 | 0.0118 |
| Tuesday | 1,943 | 244.4 | 18.1 | 0.0081 |
| Wednesday | 1,967 | 239.3 | 19.4 | 0.0060 |
| Thursday | 1,635 | 240.9 | 18.3 | 0.0053 |
| Friday | 1,625 | 249.4 | 15.6 | 0.0121 |
| Saturday | 228 | 229.6 | 22.4 | 0.0042 |
| Sunday | 356 | 259.9 | 9.5 | 0.0092 |

- Tests/day: mean=275, min=1, max=482
- IPs/day: mean=158

### October 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **164.4 ms** between the best hour (02:00, 115.5 ms) and the worst (20:00, 279.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,599 tests); quietest: 03:00 (8)
- Median RTT: best at 02:00 (115.5 ms), worst at 20:00 (279.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,255 | 241.4 | 19.5 | 0.0065 |
| Tuesday | 1,510 | 235.9 | 18.3 | 0.0064 |
| Wednesday | 1,568 | 230.9 | 19.1 | 0.0045 |
| Thursday | 2,128 | 242.4 | 18.3 | 0.0075 |
| Friday | 1,764 | 241.6 | 17.7 | 0.0067 |
| Saturday | 305 | 246.2 | 10.2 | 0.0112 |
| Sunday | 281 | 244.4 | 7.6 | 0.0210 |

- Tests/day: mean=245, min=3, max=542
- IPs/day: mean=137

### November 2026

_Day-of-week and hour-of-day are in local time (Asia/Almaty)._

There is a pronounced diurnal RTT swing of **187.9 ms** between the best hour (02:00, 109.9 ms) and the worst (05:00, 297.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,439 tests); quietest: 01:00 (10)
- Median RTT: best at 02:00 (109.9 ms), worst at 05:00 (297.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,949 | 263.4 | 16.5 | 0.0032 |
| Tuesday | 1,575 | 258.2 | 17.0 | 0.0058 |
| Wednesday | 1,618 | 257.1 | 16.0 | 0.0035 |
| Thursday | 1,788 | 266.3 | 15.9 | 0.0046 |
| Friday | 1,553 | 257.4 | 18.0 | 0.0046 |
| Saturday | 234 | 273.7 | 9.8 | 0.0158 |
| Sunday | 375 | 270.9 | 10.3 | 0.0213 |

- Tests/day: mean=276, min=1, max=482
- IPs/day: mean=157

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 66.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 66.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 62.0% | 5,659 |
| del04 | 38.4% | 3,973 |
| del05 | 81.6% | 1,115 |
| hel02 | 47.3% | 2,819 |
| sof01 | 100.0% | 2,518 |
| sof02 | 100.0% | 2,571 |
| tlv02 | 93.1% | 348 |
| waw02 | 56.8% | 88 |

The median detour ratio $\rho = 4.00$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.49, median=4.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 6.79 | 7.24 | 5,659 |
| del04 | 6.21 | 6.16 | 3,973 |
| del05 | 4.79 | 4.85 | 1,115 |
| hel02 | 2.75 | 2.20 | 2,819 |
| sof01 | 2.04 | 3.00 | 2,518 |
| sof02 | 1.00 | 1.00 | 2,571 |
| tlv02 | 4.43 | 4.00 | 348 |
| waw02 | 2.68 | 2.11 | 88 |

Path stability is moderate: 77.4% of flows use a single AS path, with an average of 1.29 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,573
- Mean distinct AS paths per flow: 1.29
- Flows with a single stable path: 77.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 19,091 measurements have a reverse traceroute (0.0%)

### February 2025

Reachability is low at 68.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 68.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 60.4% | 18,218 |
| del04 | 42.0% | 12,767 |
| del05 | 78.5% | 3,867 |
| doh02 | 46.2% | 13 |
| hel02 | 56.1% | 8,705 |
| sof01 | 100.0% | 8,560 |
| sof02 | 100.0% | 8,708 |
| tlv02 | 96.8% | 1,265 |
| waw02 | 70.7% | 222 |

The median detour ratio $\rho = 4.18$ is substantially above 1.0, indicating that typical school traffic travels roughly 4.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.68, median=4.18
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 6.71 | 7.14 | 18,218 |
| del04 | 6.69 | 6.37 | 12,767 |
| del05 | 4.76 | 4.84 | 3,867 |
| doh02 | 2.76 | 2.90 | 13 |
| hel02 | 2.73 | 2.18 | 8,705 |
| sof01 | 1.92 | 1.01 | 8,560 |
| sof02 | 1.00 | 1.00 | 8,708 |
| tlv02 | 3.18 | 3.91 | 1,265 |
| waw02 | 56.93 | 2.11 | 222 |

Path stability is high: 80.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.26. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,355
- Mean distinct AS paths per flow: 1.26
- Flows with a single stable path: 80.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 62,325 measurements have a reverse traceroute (0.0%)

### March 2025

Reachability is low at 72.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 72.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 64.6% | 18,274 |
| del04 | 43.8% | 16,562 |
| del05 | 78.9% | 3,527 |
| doh02 | 82.4% | 17 |
| hel02 | 60.9% | 9,792 |
| sof01 | 100.0% | 12,695 |
| sof02 | 100.0% | 12,375 |
| sxr138800 | 76.5% | 452 |
| tlv02 | 100.0% | 411 |
| waw02 | 74.6% | 173 |

The median detour ratio $\rho = 3.41$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.84, median=3.41
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 6.56 | 6.67 | 18,274 |
| del04 | 6.43 | 6.18 | 16,562 |
| del05 | 4.84 | 4.85 | 3,527 |
| doh02 | 2.60 | 3.52 | 17 |
| hel02 | 2.85 | 2.48 | 9,792 |
| sof01 | 2.04 | 3.00 | 12,695 |
| sof02 | 2.05 | 1.00 | 12,375 |
| sxr138800 | 78.03 | 10.96 | 452 |
| tlv02 | 3.48 | 3.95 | 411 |
| waw02 | 2.74 | 2.11 | 173 |

Path stability is high: 82.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.23. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 3,547
- Mean distinct AS paths per flow: 1.23
- Flows with a single stable path: 82.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 74,278 measurements have a reverse traceroute (0.0%)

### April 2025

Reachability stands at 88.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 88.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 69.0% | 1,767 |
| del04 | 48.2% | 1,698 |
| del05 | 70.7% | 259 |
| doh02 | 100.0% | 41 |
| fra03 | 0.0% | 49 |
| fra04 | 0.0% | 60 |
| fra08 | 100.0% | 7 |
| fra54825 | 100.0% | 16 |
| hel02 | 51.3% | 5,736 |
| sof01 | 100.0% | 17,079 |
| sof02 | 100.0% | 16,739 |
| sxr138800 | 83.8% | 17,850 |
| tlv02 | 98.4% | 369 |
| waw02 | 86.7% | 15 |

The median detour ratio $\rho = 3.00$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 11.30$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=11.30, median=3.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 6.41 | 6.18 | 1,767 |
| del04 | 6.36 | 6.38 | 1,698 |
| del05 | 4.96 | 4.85 | 259 |
| doh02 | 1.00 | 1.00 | 41 |
| fra03 | 44.16 | 79.32 | 49 |
| fra04 | 1.00 | 1.00 | 60 |
| fra08 | 1.00 | 1.00 | 7 |
| fra54825 | 1004.60 | 1339.08 | 16 |
| hel02 | 3.32 | 2.61 | 5,736 |
| sof01 | 2.26 | 1.01 | 17,079 |
| sof02 | 25.16 | 1.32 | 16,739 |
| sxr138800 | 9.78 | 9.09 | 17,850 |
| tlv02 | 4.37 | 6.38 | 369 |
| waw02 | 5.07 | 4.85 | 15 |

Path stability is high: 90.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,698
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 4 / 61,685 measurements have a reverse traceroute (0.0%)

### May 2025

Reachability stands at 90.4%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 90.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 100.0% | 1 |
| beg01 | 100.0% | 2 |
| del02 | 78.2% | 449 |
| del04 | 58.1% | 346 |
| del05 | 90.9% | 55 |
| doh02 | 100.0% | 72 |
| hel02 | 55.9% | 6,675 |
| sof01 | 100.0% | 19,799 |
| sof02 | 99.9% | 19,720 |
| sxr138800 | 82.8% | 19,380 |
| tlv02 | 99.5% | 1,527 |
| waw02 | 81.8% | 11 |

The median detour ratio $\rho = 3.00$ is substantially above 1.0, indicating that typical school traffic travels roughly 3.0$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 15.84$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.84, median=3.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 4.04 | 4.04 | 1 |
| beg01 | 1.01 | 1.01 | 2 |
| del02 | 6.53 | 5.92 | 449 |
| del04 | 7.10 | 7.03 | 346 |
| del05 | 7.98 | 8.74 | 55 |
| doh02 | 1.00 | 1.00 | 72 |
| hel02 | 3.79 | 3.28 | 6,675 |
| sof01 | 1.97 | 1.01 | 19,799 |
| sof02 | 40.61 | 1.32 | 19,720 |
| sxr138800 | 10.21 | 9.42 | 19,380 |
| tlv02 | 5.61 | 6.38 | 1,527 |
| waw02 | 4.66 | 3.88 | 11 |

Path stability is high: 93.1% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 2,204
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 93.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 68,037 measurements have a reverse traceroute (0.0%)

### June 2025

Reachability stands at 92.0%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 92.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 100.0% | 1 |
| del02 | 69.2% | 156 |
| del04 | 62.1% | 132 |
| del05 | 100.0% | 23 |
| doh02 | 100.0% | 145 |
| hel02 | 45.8% | 3,780 |
| sof01 | 100.0% | 16,496 |
| sof02 | 100.0% | 16,622 |
| sxr138800 | 83.1% | 10,073 |
| tlv02 | 97.5% | 1,134 |
| waw02 | 100.0% | 5 |

The median detour ratio $\rho = 1.00$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 3.14$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=3.14, median=1.00
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 4.04 | 4.04 | 1 |
| del02 | 6.07 | 5.02 | 156 |
| del04 | 7.31 | 7.79 | 132 |
| del05 | 9.17 | 9.29 | 23 |
| doh02 | 1.00 | 1.00 | 145 |
| hel02 | 2.46 | 2.19 | 3,780 |
| sof01 | 1.46 | 1.00 | 16,496 |
| sof02 | 1.06 | 1.00 | 16,622 |
| sxr138800 | 9.50 | 10.02 | 10,073 |
| tlv02 | 3.16 | 1.00 | 1,134 |
| waw02 | 7.65 | 7.61 | 5 |

Path stability is high: 94.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,668
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 48,567 measurements have a reverse traceroute (0.0%)

### July 2025

Reachability stands at 77.1%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 77.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 53.1% | 64 |
| del04 | 29.6% | 71 |
| del05 | 0.0% | 4 |
| doh02 | 100.0% | 2 |
| hel02 | 63.6% | 2,603 |
| sof01 | 100.0% | 842 |
| sof02 | 100.0% | 836 |
| sxr138800 | 77.0% | 4,401 |
| tlv02 | 86.2% | 232 |

The median detour ratio $\rho = 5.55$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.6$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.17, median=5.55
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 7.50 | 7.90 | 64 |
| del04 | 8.84 | 8.43 | 71 |
| del05 | 4.65 | 4.64 | 4 |
| doh02 | 3.44 | 3.44 | 2 |
| hel02 | 2.31 | 2.10 | 2,603 |
| sof01 | 1.22 | 1.00 | 842 |
| sof02 | 23.72 | 1.00 | 836 |
| sxr138800 | 10.16 | 10.98 | 4,401 |
| tlv02 | 5.46 | 5.41 | 232 |

Path stability is high: 91.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 542
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 91.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 9,055 measurements have a reverse traceroute (0.0%)

### August 2025

Reachability is low at 71.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 71.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 72.8% | 371 |
| del04 | 54.4% | 333 |
| del05 | 77.7% | 103 |
| doh02 | 100.0% | 1 |
| hel02 | 53.8% | 1,278 |
| sof01 | 100.0% | 24 |
| sof02 | 100.0% | 25 |
| sxr138800 | 77.9% | 3,299 |
| tlv02 | 98.7% | 77 |
| waw02 | 100.0% | 4 |

The median detour ratio $\rho = 6.84$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 15.42$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.42, median=6.84
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 7.23 | 7.55 | 371 |
| del04 | 7.13 | 6.99 | 333 |
| del05 | 8.48 | 9.29 | 103 |
| doh02 | 6.99 | 6.99 | 1 |
| hel02 | 2.98 | 2.61 | 1,278 |
| sof01 | 671.12 | 1.18 | 24 |
| sof02 | 988.10 | 1.18 | 25 |
| sxr138800 | 10.35 | 9.25 | 3,299 |
| tlv02 | 4.14 | 3.40 | 77 |
| waw02 | 3.97 | 3.97 | 4 |

Path stability is moderate: 79.2% of flows use a single AS path, with an average of 1.33 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 500
- Mean distinct AS paths per flow: 1.33
- Flows with a single stable path: 79.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 5,515 measurements have a reverse traceroute (0.0%)

### September 2025

Reachability is low at 69.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ccu45117 | 100.0% | 3 |
| del02 | 71.4% | 3,702 |
| del04 | 57.6% | 3,223 |
| del05 | 82.8% | 617 |
| del45117 | 73.4% | 154 |
| hel02 | 59.0% | 1,134 |
| lhe152605 | 84.2% | 1,189 |
| sof01 | 100.0% | 30 |
| sof02 | 100.0% | 33 |
| sxr138800 | 84.3% | 542 |
| tlv02 | 100.0% | 51 |
| waw02 | 100.0% | 14 |

The median detour ratio $\rho = 5.45$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.12, median=5.45
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ccu45117 | 15.91 | 15.21 | 3 |
| del02 | 6.89 | 6.05 | 3,702 |
| del04 | 5.83 | 5.41 | 3,223 |
| del05 | 6.25 | 4.65 | 617 |
| del45117 | 8.04 | 8.12 | 154 |
| hel02 | 3.19 | 2.85 | 1,134 |
| lhe152605 | 5.57 | 5.39 | 1,189 |
| sof01 | 13.73 | 1.18 | 30 |
| sof02 | 1.18 | 1.18 | 33 |
| sxr138800 | 9.32 | 8.14 | 542 |
| tlv02 | 4.73 | 4.13 | 51 |
| waw02 | 2.46 | 2.99 | 14 |

Path stability is moderate: 59.8% of flows use a single AS path, with an average of 1.59 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 1,138
- Mean distinct AS paths per flow: 1.59
- Flows with a single stable path: 59.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 10,692 measurements have a reverse traceroute (0.0%)

### October 2025

Reachability stands at 81.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 81.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 91.6% | 83 |
| del04 | 66.2% | 74 |
| del05 | 96.2% | 26 |
| del45117 | 66.7% | 9 |
| doh02 | 75.0% | 4 |
| hel02 | 65.5% | 1,158 |
| hel396982 | 64.1% | 786 |
| lhe152605 | 85.7% | 5,881 |
| sof01 | 100.0% | 62 |
| sof02 | 98.1% | 53 |
| tgd01 | 100.0% | 1 |
| tlv02 | 100.0% | 173 |
| uln10076 | 81.2% | 208 |
| waw02 | 100.0% | 3 |

The median detour ratio $\rho = 5.39$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.4$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 15.32$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.32, median=5.39
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 7.20 | 6.22 | 83 |
| del04 | 7.03 | 6.40 | 74 |
| del05 | 7.57 | 8.83 | 26 |
| del45117 | 4.65 | 5.13 | 9 |
| doh02 | 5.49 | 6.19 | 4 |
| hel02 | 3.49 | 3.61 | 1,158 |
| hel396982 | 3.44 | 3.35 | 786 |
| lhe152605 | 6.32 | 5.50 | 5,881 |
| sof01 | 177.76 | 1.18 | 62 |
| sof02 | 1359.66 | 2244.31 | 53 |
| tgd01 | 5.43 | 5.43 | 1 |
| tlv02 | 4.92 | 4.53 | 173 |
| uln10076 | 6.33 | 5.00 | 208 |
| waw02 | 3.20 | 3.38 | 3 |

Path stability is moderate: 64.6% of flows use a single AS path, with an average of 1.53 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 675
- Mean distinct AS paths per flow: 1.53
- Flows with a single stable path: 64.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 8,521 measurements have a reverse traceroute (0.0%)

### November 2025

Reachability stands at 77.8%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 77.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 91.3% | 23 |
| del04 | 59.1% | 22 |
| del05 | 100.0% | 13 |
| hel02 | 60.3% | 121 |
| hel396982 | 68.3% | 2,023 |
| lhe152605 | 83.3% | 3,282 |
| lhr396982 | 100.0% | 3 |
| sof01 | 100.0% | 5 |
| sof02 | 100.0% | 5 |
| tlv02 | 100.0% | 133 |
| uln10076 | 77.0% | 474 |
| waw02 | 77.8% | 9 |

The median detour ratio $\rho = 5.28$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.28, median=5.28
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 7.78 | 5.72 | 23 |
| del04 | 7.26 | 6.09 | 22 |
| del05 | 7.61 | 8.93 | 13 |
| hel02 | 3.52 | 3.61 | 121 |
| hel396982 | 3.82 | 3.61 | 2,023 |
| lhe152605 | 7.72 | 6.61 | 3,282 |
| lhr396982 | 4.84 | 4.84 | 3 |
| sof01 | 45.09 | 1.18 | 5 |
| sof02 | 1347.06 | 2244.31 | 5 |
| tlv02 | 4.30 | 4.53 | 133 |
| uln10076 | 6.30 | 4.82 | 474 |
| waw02 | 2.80 | 3.05 | 9 |

Path stability is moderate: 55.5% of flows use a single AS path, with an average of 1.62 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 530
- Mean distinct AS paths per flow: 1.62
- Flows with a single stable path: 55.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 6,113 measurements have a reverse traceroute (0.0%)

### December 2025

Reachability stands at 84.2%. A meaningful fraction of traceroutes do not reach the destination AS, which may reflect ICMP rate-limiting at intermediate hops or routing issues on specific server paths.

**Reachability:** 84.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ath03 | 100.0% | 1 |
| del02 | 77.5% | 102 |
| del04 | 59.5% | 111 |
| del05 | 91.3% | 23 |
| hel02 | 80.0% | 5 |
| hel396982 | 72.6% | 2,499 |
| lhe152605 | 87.3% | 9,111 |
| sof01 | 100.0% | 5 |
| sof02 | 100.0% | 1 |
| tlv02 | 100.0% | 122 |
| uln10076 | 85.7% | 923 |
| waw02 | 71.4% | 21 |

The median detour ratio $\rho = 5.51$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.47, median=5.51
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ath03 | 4.04 | 4.04 | 1 |
| del02 | 7.20 | 5.49 | 102 |
| del04 | 7.72 | 7.45 | 111 |
| del05 | 8.46 | 8.93 | 23 |
| hel02 | 3.82 | 4.04 | 5 |
| hel396982 | 3.78 | 3.05 | 2,499 |
| lhe152605 | 7.33 | 6.31 | 9,111 |
| sof01 | 1.95 | 1.18 | 5 |
| sof02 | 1.18 | 1.18 | 1 |
| tlv02 | 4.63 | 4.53 | 122 |
| uln10076 | 5.27 | 4.60 | 923 |
| waw02 | 2.96 | 3.05 | 21 |

Path stability is moderate: 54.9% of flows use a single AS path, with an average of 1.65 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 824
- Mean distinct AS paths per flow: 1.65
- Flows with a single stable path: 54.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 12,924 measurements have a reverse traceroute (0.0%)

### January 2026

Reachability is low at 71.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 71.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 48.4% | 256 |
| del04 | 46.5% | 258 |
| del05 | 41.7% | 72 |
| hel02 | 71.4% | 21 |
| hel396982 | 77.3% | 2,815 |
| lhe152605 | 70.6% | 7,886 |
| oma396982 | 1.0% | 97 |
| tlv02 | 99.4% | 163 |
| uln10076 | 81.7% | 770 |
| waw02 | 87.0% | 54 |

The median detour ratio $\rho = 6.29$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.70, median=6.29
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 9.01 | 8.98 | 256 |
| del04 | 6.77 | 7.05 | 258 |
| del05 | 11.18 | 9.29 | 72 |
| hel02 | 3.71 | 3.61 | 21 |
| hel396982 | 3.76 | 3.49 | 2,815 |
| lhe152605 | 7.92 | 6.29 | 7,886 |
| oma396982 | 3.10 | 3.22 | 97 |
| tlv02 | 5.47 | 5.97 | 163 |
| uln10076 | 4.79 | 4.62 | 770 |
| waw02 | 3.53 | 3.13 | 54 |

Path stability is moderate: 59.6% of flows use a single AS path, with an average of 1.52 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 787
- Mean distinct AS paths per flow: 1.52
- Flows with a single stable path: 59.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 12,392 measurements have a reverse traceroute (0.0%)

### February 2026

Reachability is low at 68.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 68.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 37.1% | 132 |
| del04 | 38.6% | 127 |
| del05 | 58.3% | 36 |
| doh02 | 100.0% | 6 |
| hel02 | 90.0% | 20 |
| hel396982 | 68.6% | 3,015 |
| lhe152605 | 68.5% | 9,831 |
| tlv02 | 98.8% | 168 |
| uln10076 | 77.6% | 778 |
| waw02 | 67.2% | 67 |

The median detour ratio $\rho = 6.29$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.33, median=6.29
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 9.79 | 8.93 | 132 |
| del04 | 7.27 | 6.57 | 127 |
| del05 | 7.22 | 4.85 | 36 |
| doh02 | 2.24 | 2.24 | 6 |
| hel02 | 3.52 | 3.98 | 20 |
| hel396982 | 3.27 | 2.97 | 3,015 |
| lhe152605 | 8.77 | 6.63 | 9,831 |
| tlv02 | 3.75 | 4.53 | 168 |
| uln10076 | 5.70 | 5.00 | 778 |
| waw02 | 2.90 | 3.05 | 67 |

Path stability is moderate: 65.7% of flows use a single AS path, with an average of 1.46 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 853
- Mean distinct AS paths per flow: 1.46
- Flows with a single stable path: 65.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 14,180 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 69.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 57.1% | 21 |
| del04 | 34.5% | 29 |
| del05 | 70.0% | 10 |
| hel02 | 77.8% | 18 |
| hel396982 | 63.7% | 2,227 |
| lhe152605 | 70.2% | 7,902 |
| tlv02 | 94.6% | 93 |
| uln10076 | 87.5% | 562 |
| waw02 | 73.1% | 26 |

The median detour ratio $\rho = 6.29$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.29, median=6.29
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 7.64 | 7.94 | 21 |
| del04 | 8.18 | 8.33 | 29 |
| del05 | 4.33 | 4.43 | 10 |
| hel02 | 4.19 | 2.14 | 18 |
| hel396982 | 2.99 | 2.77 | 2,227 |
| lhe152605 | 8.72 | 7.97 | 7,902 |
| tlv02 | 4.17 | 4.63 | 93 |
| uln10076 | 4.95 | 5.00 | 562 |
| waw02 | 4.52 | 3.37 | 26 |

Path stability is moderate: 60.7% of flows use a single AS path, with an average of 1.46 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 817
- Mean distinct AS paths per flow: 1.46
- Flows with a single stable path: 60.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 10,888 measurements have a reverse traceroute (0.0%)

### April 2026

Reachability is low at 65.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 65.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 53.6% | 28 |
| del04 | 15.4% | 13 |
| del05 | 0.0% | 1 |
| hel02 | 100.0% | 3 |
| hel396982 | 59.3% | 2,201 |
| lhe152605 | 65.6% | 8,707 |
| tlv02 | 100.0% | 39 |
| uln10076 | 79.0% | 606 |
| waw02 | 50.0% | 4 |

The median detour ratio $\rho = 8.80$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.17, median=8.80
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 8.52 | 9.00 | 28 |
| del04 | 8.50 | 6.40 | 13 |
| del05 | 4.64 | 4.64 | 1 |
| hel02 | 3.98 | 3.89 | 3 |
| hel396982 | 3.32 | 3.00 | 2,201 |
| lhe152605 | 9.61 | 8.80 | 8,707 |
| tlv02 | 5.33 | 5.17 | 39 |
| uln10076 | 5.28 | 5.00 | 606 |
| waw02 | 4.25 | 3.39 | 4 |

Path stability is moderate: 56.5% of flows use a single AS path, with an average of 1.56 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 793
- Mean distinct AS paths per flow: 1.56
- Flows with a single stable path: 56.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 11,602 measurements have a reverse traceroute (0.0%)

### May 2026

Reachability is low at 64.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 26.8% | 41 |
| del04 | 20.0% | 30 |
| del05 | 18.2% | 11 |
| hel02 | 44.4% | 9 |
| hel396982 | 64.3% | 1,457 |
| lhe152605 | 64.2% | 6,398 |
| tlv02 | 98.5% | 67 |
| uln10076 | 74.5% | 443 |
| waw02 | 10.0% | 10 |

The median detour ratio $\rho = 8.80$ is substantially above 1.0, indicating that typical school traffic travels roughly 8.8$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.83, median=8.80
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 9.16 | 8.84 | 41 |
| del04 | 8.88 | 7.11 | 30 |
| del05 | 6.29 | 4.64 | 11 |
| hel02 | 5.20 | 5.75 | 9 |
| hel396982 | 3.60 | 3.30 | 1,457 |
| lhe152605 | 10.30 | 8.80 | 6,398 |
| tlv02 | 6.35 | 6.37 | 67 |
| uln10076 | 5.37 | 4.56 | 443 |
| waw02 | 4.31 | 3.39 | 10 |

Path stability is moderate: 53.8% of flows use a single AS path, with an average of 1.73 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 652
- Mean distinct AS paths per flow: 1.73
- Flows with a single stable path: 53.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 8,466 measurements have a reverse traceroute (0.0%)

### June 2026

Reachability is low at 63.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 63.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| doh02 | 100.0% | 4 |
| hel02 | 66.7% | 6 |
| hel396982 | 70.7% | 1,216 |
| lhe152605 | 58.2% | 2,792 |
| tlv02 | 100.0% | 85 |
| uln10076 | 69.0% | 358 |

The median detour ratio $\rho = 5.87$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.80, median=5.87
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| doh02 | 6.89 | 6.89 | 4 |
| hel02 | 3.82 | 3.88 | 6 |
| hel396982 | 3.05 | 2.86 | 1,216 |
| lhe152605 | 8.57 | 6.47 | 2,792 |
| tlv02 | 5.66 | 4.59 | 85 |
| uln10076 | 6.01 | 5.25 | 358 |

Path stability is moderate: 60.5% of flows use a single AS path, with an average of 1.52 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 357
- Mean distinct AS paths per flow: 1.52
- Flows with a single stable path: 60.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,461 measurements have a reverse traceroute (0.0%)

### July 2026

Reachability is low at 57.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 57.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| hel03 | 69.7% | 89 |
| hel396982 | 66.7% | 525 |
| lhe152605 | 50.8% | 1,779 |
| lyp138910 | 67.0% | 466 |
| tlv03 | 100.0% | 40 |
| uln10076 | 62.3% | 175 |

The median detour ratio $\rho = 5.91$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.32, median=5.91
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| hel03 | 3.83 | 3.61 | 89 |
| hel396982 | 2.59 | 2.53 | 525 |
| lhe152605 | 6.65 | 6.47 | 1,779 |
| lyp138910 | 10.16 | 10.03 | 466 |
| tlv03 | 3.94 | 3.94 | 40 |
| uln10076 | 5.83 | 4.84 | 175 |

Path stability is moderate: 54.5% of flows use a single AS path, with an average of 1.66 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 244
- Mean distinct AS paths per flow: 1.66
- Flows with a single stable path: 54.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 3,074 measurements have a reverse traceroute (0.0%)

### August 2026

Reachability is low at 69.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| del02 | 0.0% | 1 |
| del04 | 50.0% | 2 |
| doh03 | 100.0% | 3 |
| hel03 | 86.4% | 44 |
| hel396982 | 77.9% | 1,779 |
| lhe152605 | 57.6% | 3,294 |
| lyp138910 | 76.2% | 1,891 |
| sxr138800 | 69.6% | 510 |
| tlv03 | 100.0% | 199 |
| uln10076 | 74.4% | 258 |
| waw03 | 90.5% | 21 |

The median detour ratio $\rho = 5.49$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.5$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.36, median=5.49
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| del02 | 3.55 | 3.55 | 1 |
| del04 | 5.31 | 5.31 | 2 |
| doh03 | 2.03 | 1.75 | 3 |
| hel03 | 3.42 | 3.57 | 44 |
| hel396982 | 2.79 | 2.46 | 1,779 |
| lhe152605 | 6.74 | 5.49 | 3,294 |
| lyp138910 | 8.06 | 8.16 | 1,891 |
| sxr138800 | 12.35 | 11.17 | 510 |
| tlv03 | 2.88 | 3.82 | 199 |
| uln10076 | 5.39 | 4.94 | 258 |
| waw03 | 3.15 | 3.87 | 21 |

Path stability is moderate: 59.7% of flows use a single AS path, with an average of 1.54 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 630
- Mean distinct AS paths per flow: 1.54
- Flows with a single stable path: 59.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 8,002 measurements have a reverse traceroute (0.0%)

### September 2026

Reachability is low at 69.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 69.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| doh03 | 100.0% | 130 |
| hel03 | 82.9% | 70 |
| hel396982 | 68.7% | 3,022 |
| lhe152605 | 58.0% | 379 |
| lyp138910 | 91.2% | 160 |
| sxr138800 | 67.5% | 4,898 |
| tlv03 | 97.4% | 193 |
| uln10076 | 79.1% | 374 |
| waw03 | 20.5% | 112 |

The median detour ratio $\rho = 6.25$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.3$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.91, median=6.25
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| doh03 | 2.30 | 1.75 | 130 |
| hel03 | 3.46 | 3.53 | 70 |
| hel396982 | 2.67 | 2.44 | 3,022 |
| lhe152605 | 8.08 | 6.31 | 379 |
| lyp138910 | 9.12 | 8.67 | 160 |
| sxr138800 | 13.62 | 11.41 | 4,898 |
| tlv03 | 3.35 | 3.82 | 193 |
| uln10076 | 6.00 | 5.29 | 374 |
| waw03 | 4.09 | 4.13 | 112 |

Path stability is low: only 46.5% of flows consistently use the same AS path, averaging 2.05 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 695
- Mean distinct AS paths per flow: 2.05
- Flows with a single stable path: 46.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 9,338 measurements have a reverse traceroute (0.0%)

### October 2026

Reachability is low at 68.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 68.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| doh03 | 100.0% | 155 |
| fra396982 | 100.0% | 1 |
| hel03 | 62.7% | 51 |
| hel396982 | 65.4% | 2,785 |
| lhe152605 | 56.1% | 385 |
| lyp138910 | 88.7% | 97 |
| lyp150697 | 90.8% | 76 |
| sxr138800 | 66.1% | 4,460 |
| tlv03 | 99.8% | 447 |
| uln10076 | 79.9% | 324 |
| waw03 | 60.0% | 30 |

The median detour ratio $\rho = 6.21$ is substantially above 1.0, indicating that typical school traffic travels roughly 6.2$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

The mean is $\rho = 9.56$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=9.56, median=6.21
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| doh03 | 2.65 | 1.75 | 155 |
| fra396982 | 22.48 | 22.48 | 1 |
| hel03 | 3.70 | 3.61 | 51 |
| hel396982 | 2.78 | 2.44 | 2,785 |
| lhe152605 | 8.03 | 6.44 | 385 |
| lyp138910 | 9.49 | 9.90 | 97 |
| lyp150697 | 8.88 | 9.59 | 76 |
| sxr138800 | 15.21 | 11.87 | 4,460 |
| tlv03 | 2.91 | 2.16 | 447 |
| uln10076 | 5.88 | 5.01 | 324 |
| waw03 | 4.12 | 3.94 | 30 |

Path stability is low: only 46.3% of flows consistently use the same AS path, averaging 1.90 distinct paths. High path diversity can complicate performance diagnosis and may indicate unstable routing.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 693
- Mean distinct AS paths per flow: 1.90
- Flows with a single stable path: 46.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 8,811 measurements have a reverse traceroute (0.0%)

### November 2026

Reachability is low at 67.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 67.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| arn04 | 100.0% | 1 |
| dfw02 | 0.0% | 1 |
| dfw08 | 0.0% | 2 |
| dfw15830 | 0.0% | 2 |
| dfw396982 | 0.0% | 1 |
| doh03 | 100.0% | 10 |
| fra03 | 100.0% | 1 |
| fra04 | 100.0% | 2 |
| hel03 | 70.7% | 75 |
| hel396982 | 66.9% | 2,850 |
| lax04 | 0.0% | 2 |
| lax06 | 25.0% | 4 |
| lhe152605 | 49.8% | 410 |
| lyp138910 | 74.8% | 119 |
| lyp150697 | 84.4% | 122 |
| sxr138800 | 66.4% | 4,927 |
| tlv03 | 99.6% | 225 |
| uln10076 | 70.0% | 303 |
| waw03 | 54.3% | 35 |

The median detour ratio $\rho = 5.89$ is substantially above 1.0, indicating that typical school traffic travels roughly 5.9$\times$ the great-circle distance. This level of circuitousness commonly arises when traffic exits and re-enters the country through distant peering points.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.72, median=5.89
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| arn04 | 4.35 | 4.35 | 1 |
| dfw02 | 1.17 | 1.17 | 1 |
| dfw08 | 1.95 | 1.95 | 2 |
| dfw15830 | 1.53 | 1.53 | 2 |
| dfw396982 | 1.96 | 1.96 | 1 |
| doh03 | 2.97 | 2.95 | 10 |
| fra03 | 79.32 | 79.32 | 1 |
| fra04 | 1.00 | 1.00 | 2 |
| hel03 | 3.80 | 3.72 | 75 |
| hel396982 | 3.58 | 3.44 | 2,850 |
| lax04 | 1.18 | 1.18 | 2 |
| lax06 | 1.46 | 1.40 | 4 |
| lhe152605 | 6.91 | 5.60 | 410 |
| lyp138910 | 7.00 | 6.35 | 119 |
| lyp150697 | 6.80 | 5.70 | 122 |
| sxr138800 | 10.67 | 10.33 | 4,927 |
| tlv03 | 3.29 | 2.16 | 225 |
| uln10076 | 5.50 | 5.12 | 303 |
| waw03 | 3.52 | 4.62 | 35 |

Path stability is moderate: 58.1% of flows use a single AS path, with an average of 1.58 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 673
- Mean distinct AS paths per flow: 1.58
- Flows with a single stable path: 58.1%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 3 / 9,092 measurements have a reverse traceroute (0.0%)

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS9198**, adding a mean of **44.2 ms** per traceroute (28.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 44.2 | 28.5 | 28.7% | 6,105 |
| [AS9498](https://asrank.caida.org/asns/9498) | 127.9 | 135.3 | 53.4% | 5,659 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2.4 | 0.0 | 4.2% | 5,172 |
| [AS55836](https://asrank.caida.org/asns/55836) | 33.0 | 27.8 | 14.2% | 3,973 |
| [AS64049](https://asrank.caida.org/asns/64049) | 93.4 | 110.1 | 38.4% | 3,967 |
| [AS3356](https://asrank.caida.org/asns/3356) | 172.3 | 151.3 | 75.0% | 2,769 |
| [AS15169](https://asrank.caida.org/asns/15169) | 173.8 | 124.5 | 83.8% | 2,654 |
| [AS1299](https://asrank.caida.org/asns/1299) | 2.1 | 0.5 | 3.0% | 2,582 |
| [AS3257](https://asrank.caida.org/asns/3257) | 0.8 | 0.6 | 1.6% | 2,518 |
| [AS41798](https://asrank.caida.org/asns/41798) | 83.8 | 16.0 | 41.0% | 2,460 |

By country, **KZ** contributes the most to RTT with a mean of 18.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 18.3 | 0.7 | 38,517 |
| IN | 56.6 | 37.3 | 21,332 |
| BG | 1.2 | 0.1 | 18,174 |
| RU | 25.5 | 13.8 | 11,955 |
| HK | 100.0 | 101.2 | 7,219 |
| SG | 18.2 | 18.8 | 5,589 |
| DE | 46.8 | 49.1 | 3,947 |
| FR | 54.0 | 60.8 | 2,041 |

### February 2025

The single largest RTT contributor is **AS9198**, adding a mean of **40.1 ms** per traceroute (24.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 40.1 | 25.5 | 24.7% | 18,926 |
| [AS9498](https://asrank.caida.org/asns/9498) | 130.1 | 136.4 | 52.8% | 18,124 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2.7 | 0.0 | 3.9% | 17,690 |
| [AS55836](https://asrank.caida.org/asns/55836) | 34.6 | 28.8 | 14.8% | 12,753 |
| [AS64049](https://asrank.caida.org/asns/64049) | 94.1 | 109.7 | 38.3% | 12,752 |
| [AS3356](https://asrank.caida.org/asns/3356) | 199.6 | 166.1 | 83.1% | 10,451 |
| [AS1299](https://asrank.caida.org/asns/1299) | 25.4 | 0.5 | 52.9% | 8,796 |
| [AS3257](https://asrank.caida.org/asns/3257) | 26.5 | 0.6 | 47.8% | 8,537 |
| [AS15169](https://asrank.caida.org/asns/15169) | 191.2 | 183.4 | 89.0% | 8,441 |
| [AS41798](https://asrank.caida.org/asns/41798) | 119.0 | 19.0 | 55.6% | 8,193 |

By country, **KZ** contributes the most to RTT with a mean of 15.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 15.9 | 0.6 | 128,837 |
| IN | 59.1 | 38.7 | 66,021 |
| BG | 8.3 | 0.1 | 61,487 |
| RU | 28.7 | 14.0 | 32,396 |
| HK | 107.6 | 102.6 | 26,036 |
| SG | 19.1 | 24.8 | 21,141 |
| DE | 51.0 | 50.8 | 11,097 |
| FR | 44.3 | 36.1 | 5,818 |

### March 2025

The single largest RTT contributor is **AS14593**, adding a mean of **1.5 ms** per traceroute (2.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 1.5 | 0.0 | 2.4% | 24,939 |
| [AS9198](https://asrank.caida.org/asns/9198) | 56.6 | 27.4 | 32.5% | 21,327 |
| [AS9498](https://asrank.caida.org/asns/9498) | 117.5 | 122.6 | 51.3% | 18,649 |
| [AS55836](https://asrank.caida.org/asns/55836) | 34.3 | 28.6 | 14.7% | 16,520 |
| [AS64049](https://asrank.caida.org/asns/64049) | 97.3 | 109.6 | 40.1% | 16,459 |
| [AS3257](https://asrank.caida.org/asns/3257) | 20.1 | 0.6 | 39.1% | 12,714 |
| [AS1299](https://asrank.caida.org/asns/1299) | 1.1 | 0.5 | 1.9% | 12,227 |
| [AS3356](https://asrank.caida.org/asns/3356) | 157.9 | 150.7 | 72.2% | 11,654 |
| [AS15169](https://asrank.caida.org/asns/15169) | 162.2 | 87.4 | 88.4% | 9,980 |
| [AS41798](https://asrank.caida.org/asns/41798) | 52.4 | 15.8 | 22.0% | 9,932 |

By country, **KZ** contributes the most to RTT with a mean of 14.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 14.0 | 0.7 | 126,187 |
| BG | 3.9 | 0.1 | 88,037 |
| IN | 60.8 | 38.6 | 67,159 |
| HK | 64.6 | 6.9 | 39,387 |
| RU | 25.1 | 15.1 | 33,140 |
| SG | 18.3 | 19.6 | 26,028 |
| DE | 45.1 | 49.1 | 14,719 |
| FR | 41.4 | 44.6 | 13,578 |

### April 2025

The single largest RTT contributor is **AS14593**, adding a mean of **1.1 ms** per traceroute (2.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 1.1 | 0.0 | 2.4% | 33,536 |
| [AS9498](https://asrank.caida.org/asns/9498) | 99.0 | 130.8 | 41.7% | 19,608 |
| [AS3257](https://asrank.caida.org/asns/3257) | 7.4 | 0.5 | 22.0% | 17,041 |
| [AS1299](https://asrank.caida.org/asns/1299) | 13.8 | 0.4 | 19.0% | 16,565 |
| [AS9198](https://asrank.caida.org/asns/9198) | 34.6 | 22.2 | 18.3% | 13,819 |
| [AS3356](https://asrank.caida.org/asns/3356) | 147.5 | 140.9 | 66.8% | 8,845 |
| [AS41798](https://asrank.caida.org/asns/41798) | 36.2 | 22.4 | 16.4% | 8,019 |
| [AS9002](https://asrank.caida.org/asns/9002) | 89.5 | 86.1 | 37.5% | 7,756 |
| [AS15169](https://asrank.caida.org/asns/15169) | 85.5 | 47.9 | 75.9% | 5,232 |
| [AS35168](https://asrank.caida.org/asns/35168) | 12.1 | 4.9 | 9.7% | 3,995 |

By country, **BG** contributes the most to RTT with a mean of 1.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BG | 1.9 | 0.1 | 109,455 |
| KZ | 10.1 | 1.9 | 86,618 |
| IN | 33.4 | 7.2 | 33,820 |
| RU | 26.1 | 20.0 | 24,697 |
| HK | 54.8 | 28.0 | 24,159 |
| FR | 55.0 | 11.5 | 13,901 |
| SG | 39.4 | 31.3 | 10,348 |
| AL | 21.1 | 0.3 | 8,979 |

### May 2025

The single largest RTT contributor is **AS14593**, adding a mean of **0.7 ms** per traceroute (1.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 0.7 | 0.0 | 1.6% | 39,369 |
| [AS9498](https://asrank.caida.org/asns/9498) | 94.2 | 125.3 | 39.7% | 19,829 |
| [AS3257](https://asrank.caida.org/asns/3257) | 10.0 | 0.6 | 23.8% | 19,545 |
| [AS1299](https://asrank.caida.org/asns/1299) | 35.0 | 0.5 | 78.2% | 19,486 |
| [AS9198](https://asrank.caida.org/asns/9198) | 34.0 | 25.7 | 23.6% | 15,593 |
| [AS3356](https://asrank.caida.org/asns/3356) | 149.0 | 141.2 | 67.3% | 9,055 |
| [AS15169](https://asrank.caida.org/asns/15169) | 79.0 | 51.2 | 77.2% | 8,308 |
| [AS9002](https://asrank.caida.org/asns/9002) | 88.2 | 89.7 | 38.0% | 7,124 |
| [AS41798](https://asrank.caida.org/asns/41798) | 29.4 | 22.2 | 13.1% | 6,958 |
| [AS50482](https://asrank.caida.org/asns/50482) | 5.1 | 0.9 | 3.7% | 3,357 |

By country, **BG** contributes the most to RTT with a mean of 3.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BG | 3.3 | 0.1 | 121,266 |
| KZ | 9.2 | 0.9 | 99,223 |
| IN | 25.8 | 6.8 | 34,019 |
| RU | 25.4 | 19.4 | 24,233 |
| HK | 56.3 | 20.5 | 22,285 |
| AL | 32.5 | 0.3 | 17,101 |
| FR | 61.9 | 22.4 | 13,749 |
| DE | 36.2 | 18.9 | 9,277 |

### June 2025

The single largest RTT contributor is **AS14593**, adding a mean of **0.5 ms** per traceroute (1.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 0.5 | 0.0 | 1.1% | 33,527 |
| [AS1299](https://asrank.caida.org/asns/1299) | 18.7 | 0.5 | 49.7% | 16,478 |
| [AS3257](https://asrank.caida.org/asns/3257) | 24.1 | 0.5 | 44.0% | 16,354 |
| [AS9498](https://asrank.caida.org/asns/9498) | 99.2 | 131.6 | 41.4% | 10,229 |
| [AS9198](https://asrank.caida.org/asns/9198) | 34.6 | 29.0 | 27.6% | 7,826 |
| [AS15169](https://asrank.caida.org/asns/15169) | 50.9 | 42.5 | 57.4% | 5,076 |
| [AS9002](https://asrank.caida.org/asns/9002) | 86.3 | 89.3 | 37.0% | 4,241 |
| [AS3356](https://asrank.caida.org/asns/3356) | 143.0 | 131.6 | 64.6% | 4,198 |
| [AS41798](https://asrank.caida.org/asns/41798) | 37.6 | 28.3 | 15.8% | 4,045 |
| [AS50482](https://asrank.caida.org/asns/50482) | 3.3 | 0.0 | 2.3% | 3,001 |

By country, **BG** contributes the most to RTT with a mean of 7.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| BG | 7.7 | 0.2 | 101,621 |
| KZ | 8.2 | 1.4 | 56,244 |
| RU | 24.5 | 18.7 | 12,806 |
| IN | 22.1 | 7.9 | 12,152 |
| HK | 44.7 | 30.1 | 10,601 |
| FR | 73.2 | 122.1 | 9,881 |
| SG | 35.4 | 8.4 | 6,594 |
| GB | 40.1 | 38.5 | 5,631 |

### July 2025

The single largest RTT contributor is **AS9498**, adding a mean of **108.3 ms** per traceroute (43.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 108.3 | 131.9 | 43.4% | 4,465 |
| [AS9198](https://asrank.caida.org/asns/9198) | 33.9 | 29.4 | 35.0% | 3,533 |
| [AS15169](https://asrank.caida.org/asns/15169) | 39.4 | 34.6 | 53.7% | 2,834 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3.9 | 0.0 | 3.9% | 2,150 |
| [AS50482](https://asrank.caida.org/asns/50482) | 7.4 | 2.3 | 4.7% | 1,907 |
| [AS9002](https://asrank.caida.org/asns/9002) | 90.5 | 91.7 | 37.9% | 1,900 |
| [AS41798](https://asrank.caida.org/asns/41798) | 21.7 | 19.9 | 8.8% | 1,782 |
| [AS1299](https://asrank.caida.org/asns/1299) | 60.6 | 0.5 | 157.5% | 1,288 |
| [AS3356](https://asrank.caida.org/asns/3356) | 167.0 | 145.0 | 69.0% | 1,050 |
| [AS35168](https://asrank.caida.org/asns/35168) | 9.5 | 5.4 | 14.4% | 908 |

By country, **KZ** contributes the most to RTT with a mean of 7.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 7.6 | 0.9 | 24,569 |
| RU | 22.2 | 16.3 | 9,223 |
| BG | 18.0 | 0.2 | 6,454 |
| FR | 73.0 | 117.2 | 5,574 |
| IN | 25.3 | 5.3 | 5,442 |
| GB | 38.7 | 32.3 | 2,436 |
| DE | 37.7 | 16.9 | 2,154 |
| SG | 33.2 | 5.7 | 1,606 |

### August 2025

The single largest RTT contributor is **AS9498**, adding a mean of **103.9 ms** per traceroute (37.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 103.9 | 132.0 | 37.5% | 3,668 |
| [AS9198](https://asrank.caida.org/asns/9198) | 32.5 | 25.6 | 23.6% | 2,397 |
| [AS9002](https://asrank.caida.org/asns/9002) | 94.4 | 90.0 | 38.3% | 1,481 |
| [AS15169](https://asrank.caida.org/asns/15169) | 54.3 | 38.2 | 52.9% | 1,453 |
| [AS50482](https://asrank.caida.org/asns/50482) | 10.5 | 3.0 | 4.2% | 1,452 |
| [AS41798](https://asrank.caida.org/asns/41798) | 38.1 | 18.2 | 14.8% | 1,251 |
| [AS3356](https://asrank.caida.org/asns/3356) | 251.5 | 254.7 | 77.5% | 1,134 |
| [AS35168](https://asrank.caida.org/asns/35168) | 33.8 | 10.4 | 19.6% | 750 |
| [AS14593](https://asrank.caida.org/asns/14593) | 48.3 | 7.1 | 15.3% | 633 |
| [AS1299](https://asrank.caida.org/asns/1299) | 111.6 | 88.5 | 41.2% | 586 |

By country, **KZ** contributes the most to RTT with a mean of 10.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 10.1 | 1.7 | 17,903 |
| IN | 35.2 | 5.5 | 5,250 |
| RU | 25.5 | 15.9 | 4,700 |
| FR | 80.6 | 68.1 | 4,243 |
| GB | 26.8 | 20.4 | 2,115 |
| BG | 27.1 | 3.5 | 1,939 |
| HK | 65.2 | 29.9 | 1,914 |
| SG | 34.1 | 12.7 | 1,877 |

### September 2025

The single largest RTT contributor is **AS9498**, adding a mean of **144.8 ms** per traceroute (51.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9498](https://asrank.caida.org/asns/9498) | 144.8 | 124.6 | 51.8% | 4,228 |
| [AS9198](https://asrank.caida.org/asns/9198) | 37.8 | 21.4 | 22.1% | 3,906 |
| [AS55836](https://asrank.caida.org/asns/55836) | 36.0 | 27.5 | 15.6% | 3,218 |
| [AS64049](https://asrank.caida.org/asns/64049) | 106.2 | 105.2 | 44.5% | 3,216 |
| [AS50482](https://asrank.caida.org/asns/50482) | 14.3 | 4.6 | 6.5% | 2,287 |
| [AS41798](https://asrank.caida.org/asns/41798) | 30.1 | 20.0 | 13.7% | 2,231 |
| [AS3356](https://asrank.caida.org/asns/3356) | 219.0 | 157.6 | 86.4% | 1,904 |
| [AS14593](https://asrank.caida.org/asns/14593) | 18.9 | 0.0 | 8.7% | 1,903 |
| [AS1299](https://asrank.caida.org/asns/1299) | 86.2 | 55.6 | 29.7% | 1,806 |
| [AS15169](https://asrank.caida.org/asns/15169) | 128.4 | 55.4 | 69.8% | 1,799 |

By country, **KZ** contributes the most to RTT with a mean of 9.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 9.6 | 0.5 | 30,228 |
| IN | 59.3 | 33.0 | 18,419 |
| RU | 37.5 | 19.4 | 7,103 |
| BG | 16.8 | 0.5 | 5,959 |
| PK | 21.5 | 0.7 | 5,571 |
| DE | 34.0 | 12.2 | 4,898 |
| SG | 55.8 | 18.7 | 4,527 |
| HK | 65.7 | 11.3 | 4,358 |

### October 2025

The single largest RTT contributor is **AS38193**, adding a mean of **0.9 ms** per traceroute (0.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 0.9 | 0.6 | 0.4% | 5,879 |
| [AS9198](https://asrank.caida.org/asns/9198) | 36.5 | 22.1 | 30.6% | 4,157 |
| [AS50482](https://asrank.caida.org/asns/50482) | 20.7 | 19.1 | 10.8% | 3,540 |
| [AS3216](https://asrank.caida.org/asns/3216) | 69.2 | 72.0 | 30.5% | 3,006 |
| [AS15169](https://asrank.caida.org/asns/15169) | 46.9 | 39.0 | 53.8% | 1,769 |
| [AS41798](https://asrank.caida.org/asns/41798) | 26.5 | 18.9 | 10.9% | 1,598 |
| [AS6939](https://asrank.caida.org/asns/6939) | 230.2 | 238.5 | 82.4% | 1,447 |
| [AS12389](https://asrank.caida.org/asns/12389) | 50.7 | 34.9 | 18.4% | 1,395 |
| [AS14593](https://asrank.caida.org/asns/14593) | 45.8 | 0.6 | 22.5% | 1,389 |
| [AS60299](https://asrank.caida.org/asns/60299) | 13.4 | 13.6 | 5.1% | 1,327 |

By country, **KZ** contributes the most to RTT with a mean of 8.8 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 8.8 | 1.7 | 33,922 |
| PK | 17.6 | 0.6 | 26,511 |
| RU | 35.3 | 23.7 | 10,435 |
| BG | 19.4 | 0.3 | 4,968 |
| IT | 38.9 | 1.3 | 3,956 |
| SE | 80.6 | 19.5 | 2,563 |
| DE | 42.3 | 10.9 | 1,993 |
| HK | 9.4 | 0.0 | 1,194 |

### November 2025

The single largest RTT contributor is **AS38193**, adding a mean of **3.4 ms** per traceroute (1.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 3.4 | 0.6 | 1.2% | 3,282 |
| [AS9198](https://asrank.caida.org/asns/9198) | 54.2 | 38.0 | 45.8% | 2,892 |
| [AS50482](https://asrank.caida.org/asns/50482) | 24.9 | 24.7 | 17.6% | 2,240 |
| [AS3216](https://asrank.caida.org/asns/3216) | 61.9 | 70.1 | 28.2% | 1,406 |
| [AS35168](https://asrank.caida.org/asns/35168) | 26.4 | 25.4 | 31.8% | 1,239 |
| [AS15169](https://asrank.caida.org/asns/15169) | 38.1 | 19.3 | 43.1% | 1,236 |
| [AS12389](https://asrank.caida.org/asns/12389) | 36.5 | 31.8 | 13.7% | 1,024 |
| [AS41798](https://asrank.caida.org/asns/41798) | 35.3 | 31.5 | 14.0% | 971 |
| [AS6939](https://asrank.caida.org/asns/6939) | 222.9 | 238.5 | 80.9% | 956 |
| [AS60299](https://asrank.caida.org/asns/60299) | 14.2 | 13.3 | 6.9% | 931 |

By country, **KZ** contributes the most to RTT with a mean of 11.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 11.3 | 2.3 | 24,111 |
| PK | 16.6 | 0.7 | 14,587 |
| RU | 27.7 | 19.3 | 7,125 |
| HK | 10.1 | 0.3 | 2,760 |
| BG | 16.4 | 4.2 | 2,528 |
| MN | 10.2 | 0.9 | 2,306 |
| DE | 4647.6 | 53.6 | 2,005 |
| SE | 83.6 | 29.2 | 1,741 |

### December 2025

The single largest RTT contributor is **AS38193**, adding a mean of **5.9 ms** per traceroute (2.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 5.9 | 0.6 | 2.2% | 9,111 |
| [AS9198](https://asrank.caida.org/asns/9198) | 48.1 | 33.6 | 33.1% | 5,716 |
| [AS50482](https://asrank.caida.org/asns/50482) | 28.4 | 29.6 | 16.1% | 4,684 |
| [AS3216](https://asrank.caida.org/asns/3216) | 62.1 | 64.6 | 26.8% | 3,984 |
| [AS41798](https://asrank.caida.org/asns/41798) | 34.2 | 29.7 | 14.4% | 2,800 |
| [AS6939](https://asrank.caida.org/asns/6939) | 220.2 | 237.2 | 81.7% | 2,638 |
| [AS12389](https://asrank.caida.org/asns/12389) | 34.0 | 30.2 | 12.9% | 2,614 |
| [AS60299](https://asrank.caida.org/asns/60299) | 10.8 | 9.9 | 4.2% | 2,405 |
| [AS14593](https://asrank.caida.org/asns/14593) | 11.0 | 0.7 | 5.2% | 2,062 |
| [AS35168](https://asrank.caida.org/asns/35168) | 25.1 | 27.0 | 27.4% | 1,677 |

By country, **KZ** contributes the most to RTT with a mean of 13.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 13.1 | 2.5 | 48,798 |
| PK | 16.3 | 0.7 | 40,192 |
| RU | 29.3 | 23.2 | 14,968 |
| BG | 7.8 | 0.5 | 7,886 |
| DE | 108.4 | 6.8 | 7,712 |
| HK | 9.1 | 0.3 | 4,776 |
| MN | 9.3 | 0.8 | 4,420 |
| SE | 90.2 | 28.2 | 4,261 |

### January 2026

The single largest RTT contributor is **AS38193**, adding a mean of **10.6 ms** per traceroute (3.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 10.6 | 0.6 | 3.7% | 7,885 |
| [AS9198](https://asrank.caida.org/asns/9198) | 48.3 | 27.4 | 35.8% | 6,843 |
| [AS50482](https://asrank.caida.org/asns/50482) | 29.0 | 30.9 | 13.6% | 5,536 |
| [AS3216](https://asrank.caida.org/asns/3216) | 65.2 | 63.5 | 26.9% | 4,973 |
| [AS41798](https://asrank.caida.org/asns/41798) | 39.9 | 28.2 | 16.8% | 2,905 |
| [AS12389](https://asrank.caida.org/asns/12389) | 36.7 | 30.6 | 15.2% | 2,228 |
| [AS6939](https://asrank.caida.org/asns/6939) | 218.8 | 237.8 | 80.9% | 2,132 |
| [AS60299](https://asrank.caida.org/asns/60299) | 11.8 | 8.1 | 4.9% | 1,986 |
| [AS35168](https://asrank.caida.org/asns/35168) | 24.7 | 23.1 | 24.4% | 1,804 |
| [AS15169](https://asrank.caida.org/asns/15169) | 60.2 | 28.9 | 52.9% | 1,560 |

By country, **KZ** contributes the most to RTT with a mean of 13.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 13.5 | 1.6 | 52,567 |
| PK | 20.7 | 0.7 | 36,427 |
| RU | 37.8 | 29.4 | 14,560 |
| SE | 84.6 | 24.3 | 3,711 |
| MN | 8.1 | 0.7 | 3,709 |
| HK | 8.9 | 0.2 | 3,380 |
| DE | 47.9 | 30.3 | 3,287 |
| IN | 68.2 | 34.8 | 1,216 |

### February 2026

The single largest RTT contributor is **AS38193**, adding a mean of **12.4 ms** per traceroute (4.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 12.4 | 0.6 | 4.2% | 9,831 |
| [AS9198](https://asrank.caida.org/asns/9198) | 56.5 | 23.4 | 34.0% | 8,196 |
| [AS50482](https://asrank.caida.org/asns/50482) | 28.1 | 27.4 | 12.3% | 6,709 |
| [AS3216](https://asrank.caida.org/asns/3216) | 67.7 | 68.3 | 27.6% | 6,048 |
| [AS41798](https://asrank.caida.org/asns/41798) | 41.4 | 30.6 | 19.0% | 3,197 |
| [AS6939](https://asrank.caida.org/asns/6939) | 219.7 | 227.2 | 80.3% | 2,997 |
| [AS12389](https://asrank.caida.org/asns/12389) | 41.6 | 32.9 | 16.4% | 2,626 |
| [AS60299](https://asrank.caida.org/asns/60299) | 8.8 | 4.7 | 3.5% | 2,413 |
| [AS35168](https://asrank.caida.org/asns/35168) | 33.2 | 31.2 | 29.6% | 1,789 |
| [AS197556](https://asrank.caida.org/asns/197556) | 38.6 | 0.0 | 14.2% | 1,430 |

By country, **KZ** contributes the most to RTT with a mean of 14.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 14.6 | 1.8 | 59,297 |
| PK | 20.8 | 0.7 | 45,653 |
| RU | 40.3 | 41.1 | 17,173 |
| DE | 73.0 | 30.6 | 5,579 |
| MN | 7.9 | 0.7 | 3,734 |
| HK | 9.3 | 0.3 | 3,109 |
| SE | 80.5 | 31.6 | 3,030 |
| SG | 77.0 | 76.1 | 1,164 |

### March 2026

The single largest RTT contributor is **AS38193**, adding a mean of **12.0 ms** per traceroute (4.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 12.0 | 0.6 | 4.2% | 7,902 |
| [AS9198](https://asrank.caida.org/asns/9198) | 61.2 | 21.4 | 26.5% | 5,993 |
| [AS3216](https://asrank.caida.org/asns/3216) | 74.1 | 70.7 | 29.7% | 5,012 |
| [AS50482](https://asrank.caida.org/asns/50482) | 27.7 | 24.4 | 12.0% | 4,670 |
| [AS6939](https://asrank.caida.org/asns/6939) | 226.2 | 224.8 | 83.8% | 2,340 |
| [AS12389](https://asrank.caida.org/asns/12389) | 49.5 | 51.1 | 19.0% | 2,178 |
| [AS60299](https://asrank.caida.org/asns/60299) | 7.2 | 4.3 | 2.8% | 2,168 |
| [AS41798](https://asrank.caida.org/asns/41798) | 28.8 | 24.9 | 12.7% | 2,084 |
| [AS35168](https://asrank.caida.org/asns/35168) | 30.9 | 35.4 | 29.6% | 2,026 |
| [AS197556](https://asrank.caida.org/asns/197556) | 39.2 | 0.0 | 14.9% | 1,649 |

By country, **KZ** contributes the most to RTT with a mean of 16.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 16.2 | 1.8 | 44,659 |
| PK | 18.9 | 0.7 | 38,619 |
| RU | 41.2 | 41.9 | 13,520 |
| DE | 81.5 | 30.6 | 5,833 |
| HK | 11.4 | 0.5 | 3,198 |
| MN | 9.4 | 0.8 | 2,786 |
| SG | 81.5 | 79.8 | 1,057 |
| FR | 157.5 | 132.5 | 574 |

### April 2026

The single largest RTT contributor is **AS38193**, adding a mean of **13.5 ms** per traceroute (4.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 13.5 | 0.7 | 4.8% | 8,640 |
| [AS9198](https://asrank.caida.org/asns/9198) | 43.0 | 20.3 | 23.7% | 6,967 |
| [AS3216](https://asrank.caida.org/asns/3216) | 71.8 | 69.7 | 29.1% | 5,819 |
| [AS50482](https://asrank.caida.org/asns/50482) | 26.1 | 25.3 | 11.4% | 5,792 |
| [AS6939](https://asrank.caida.org/asns/6939) | 215.4 | 223.1 | 78.0% | 2,403 |
| [AS41798](https://asrank.caida.org/asns/41798) | 41.0 | 35.2 | 17.2% | 2,072 |
| [AS12389](https://asrank.caida.org/asns/12389) | 45.3 | 49.9 | 17.3% | 1,981 |
| [AS60299](https://asrank.caida.org/asns/60299) | 7.7 | 5.3 | 2.9% | 1,893 |
| [AS35168](https://asrank.caida.org/asns/35168) | 31.2 | 33.6 | 29.9% | 1,849 |
| [AS197556](https://asrank.caida.org/asns/197556) | 40.6 | 0.0 | 16.5% | 1,502 |

By country, **KZ** contributes the most to RTT with a mean of 14.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 14.9 | 1.7 | 48,770 |
| PK | 19.1 | 1.6 | 44,540 |
| RU | 43.3 | 48.4 | 13,544 |
| DE | 58.4 | 18.6 | 5,960 |
| MN | 8.6 | 0.8 | 2,938 |
| HK | 18.4 | 0.7 | 2,842 |
| FR | 152.6 | 134.8 | 1,095 |
| SG | 98.4 | 80.7 | 1,018 |

### May 2026

The single largest RTT contributor is **AS38193**, adding a mean of **12.5 ms** per traceroute (4.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 12.5 | 0.8 | 4.4% | 6,394 |
| [AS9198](https://asrank.caida.org/asns/9198) | 42.7 | 33.0 | 26.3% | 5,759 |
| [AS3216](https://asrank.caida.org/asns/3216) | 73.2 | 68.0 | 29.5% | 4,789 |
| [AS50482](https://asrank.caida.org/asns/50482) | 17.5 | 19.4 | 7.5% | 3,712 |
| [AS6939](https://asrank.caida.org/asns/6939) | 239.0 | 225.9 | 86.8% | 1,331 |
| [AS12389](https://asrank.caida.org/asns/12389) | 46.6 | 51.5 | 18.6% | 1,310 |
| [AS41798](https://asrank.caida.org/asns/41798) | 35.6 | 29.7 | 14.9% | 1,174 |
| [AS60299](https://asrank.caida.org/asns/60299) | 7.0 | 3.4 | 2.8% | 1,128 |
| [AS35168](https://asrank.caida.org/asns/35168) | 37.5 | 41.2 | 33.3% | 926 |
| [AS197556](https://asrank.caida.org/asns/197556) | 48.1 | 2.3 | 19.5% | 885 |

By country, **KZ** contributes the most to RTT with a mean of 12.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 12.0 | 0.7 | 38,202 |
| PK | 22.1 | 13.8 | 29,123 |
| RU | 47.0 | 58.5 | 9,657 |
| DE | 37.9 | 12.5 | 4,056 |
| HK | 42.0 | 2.0 | 2,090 |
| MN | 5.7 | 0.7 | 2,023 |
| FR | 156.0 | 133.9 | 1,138 |
| US | 21.5 | 12.1 | 1,029 |

### June 2026

The single largest RTT contributor is **AS9198**, adding a mean of **56.7 ms** per traceroute (38.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 56.7 | 37.2 | 38.8% | 2,863 |
| [AS38193](https://asrank.caida.org/asns/38193) | 15.4 | 0.8 | 5.1% | 2,792 |
| [AS3216](https://asrank.caida.org/asns/3216) | 70.1 | 66.0 | 27.7% | 2,071 |
| [AS50482](https://asrank.caida.org/asns/50482) | 7.7 | 0.2 | 8.0% | 1,586 |
| [AS35168](https://asrank.caida.org/asns/35168) | 42.6 | 44.8 | 33.0% | 776 |
| [AS6939](https://asrank.caida.org/asns/6939) | 207.3 | 229.1 | 72.3% | 554 |
| [AS21299](https://asrank.caida.org/asns/21299) | 15.9 | 6.2 | 11.5% | 536 |
| [AS12389](https://asrank.caida.org/asns/12389) | 52.1 | 54.5 | 21.7% | 513 |
| [AS197556](https://asrank.caida.org/asns/197556) | 13.2 | 0.0 | 6.3% | 490 |
| [AS15169](https://asrank.caida.org/asns/15169) | 49.0 | 19.2 | 36.7% | 486 |

By country, **KZ** contributes the most to RTT with a mean of 12.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 12.7 | 1.2 | 19,389 |
| PK | 22.7 | 14.6 | 12,839 |
| RU | 45.6 | 52.6 | 4,115 |
| DE | 37.1 | 17.4 | 2,145 |
| MN | 1.2 | 0.5 | 1,487 |
| HK | 22.4 | 0.5 | 1,177 |
| FR | 143.2 | 137.7 | 449 |
| US | 10.7 | 4.3 | 307 |

### July 2026

The single largest RTT contributor is **AS38193**, adding a mean of **11.1 ms** per traceroute (3.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS38193](https://asrank.caida.org/asns/38193) | 11.1 | 0.8 | 3.9% | 1,829 |
| [AS9198](https://asrank.caida.org/asns/9198) | 37.2 | 15.9 | 25.7% | 1,750 |
| [AS50482](https://asrank.caida.org/asns/50482) | 19.5 | 22.5 | 10.0% | 1,458 |
| [AS3216](https://asrank.caida.org/asns/3216) | 65.9 | 65.0 | 26.5% | 1,369 |
| [AS6939](https://asrank.caida.org/asns/6939) | 232.6 | 177.7 | 82.7% | 495 |
| [AS35168](https://asrank.caida.org/asns/35168) | 37.3 | 42.0 | 29.1% | 464 |
| [AS41798](https://asrank.caida.org/asns/41798) | 33.1 | 28.0 | 12.4% | 396 |
| [AS12389](https://asrank.caida.org/asns/12389) | 53.5 | 52.3 | 22.4% | 380 |
| [AS60299](https://asrank.caida.org/asns/60299) | 8.5 | 6.3 | 3.3% | 332 |
| [AS197556](https://asrank.caida.org/asns/197556) | 14.8 | 0.0 | 6.9% | 326 |

By country, **KZ** contributes the most to RTT with a mean of 12.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 12.3 | 1.7 | 11,396 |
| PK | 22.6 | 8.0 | 10,284 |
| RU | 46.6 | 56.9 | 2,652 |
| DE | 41.4 | 1.4 | 1,707 |
| MN | 4.9 | 0.6 | 795 |
| HK | 7.1 | 0.4 | 552 |
| FR | 129.4 | 127.2 | 397 |
| SG | 90.4 | 77.9 | 297 |

### August 2026

The single largest RTT contributor is **AS9198**, adding a mean of **34.3 ms** per traceroute (24.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 34.3 | 16.2 | 24.1% | 4,774 |
| [AS50482](https://asrank.caida.org/asns/50482) | 23.9 | 24.3 | 14.1% | 3,994 |
| [AS38193](https://asrank.caida.org/asns/38193) | 22.3 | 0.3 | 7.9% | 3,564 |
| [AS3216](https://asrank.caida.org/asns/3216) | 61.5 | 61.6 | 25.2% | 3,496 |
| [AS152605](https://asrank.caida.org/asns/152605) | 2.3 | 0.4 | 0.9% | 3,291 |
| [AS15169](https://asrank.caida.org/asns/15169) | 30.2 | 20.1 | 32.4% | 1,947 |
| [AS138910](https://asrank.caida.org/asns/138910) | 1.7 | 0.3 | 0.7% | 1,891 |
| [AS41798](https://asrank.caida.org/asns/41798) | 45.0 | 29.6 | 22.2% | 1,214 |
| [AS6939](https://asrank.caida.org/asns/6939) | 200.0 | 203.8 | 70.8% | 1,067 |
| [AS35168](https://asrank.caida.org/asns/35168) | 38.0 | 37.7 | 29.1% | 957 |

By country, **KZ** contributes the most to RTT with a mean of 14.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 14.5 | 2.4 | 32,504 |
| PK | 5.6 | 0.3 | 10,739 |
| RU | 42.6 | 45.3 | 6,982 |
| DE | 25.5 | 5.6 | 4,972 |
| SE | 36.1 | 21.7 | 1,231 |
| FR | 111.0 | 96.9 | 1,139 |
| MN | 3.7 | 0.6 | 1,129 |
| IN | 7.6 | 4.8 | 1,049 |

### September 2026

The single largest RTT contributor is **AS9198**, adding a mean of **62.5 ms** per traceroute (40.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 62.5 | 41.7 | 40.4% | 5,255 |
| [AS9498](https://asrank.caida.org/asns/9498) | 106.1 | 159.7 | 37.1% | 4,896 |
| [AS50482](https://asrank.caida.org/asns/50482) | 27.2 | 21.0 | 17.3% | 4,313 |
| [AS138800](https://asrank.caida.org/asns/138800) | 1.5 | 0.3 | 0.6% | 2,557 |
| [AS15169](https://asrank.caida.org/asns/15169) | 34.0 | 19.3 | 34.0% | 2,519 |
| [AS9002](https://asrank.caida.org/asns/9002) | 63.1 | 58.4 | 26.4% | 2,015 |
| [AS31133](https://asrank.caida.org/asns/31133) | 77.9 | 75.6 | 29.4% | 1,744 |
| [AS197556](https://asrank.caida.org/asns/197556) | 49.7 | 0.0 | 19.7% | 1,459 |
| [AS35168](https://asrank.caida.org/asns/35168) | 37.4 | 43.0 | 36.0% | 1,419 |
| [AS41798](https://asrank.caida.org/asns/41798) | 42.2 | 32.0 | 20.6% | 1,394 |

By country, **KZ** contributes the most to RTT with a mean of 18.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 18.0 | 3.2 | 42,368 |
| IN | 31.5 | 5.2 | 8,758 |
| RU | 33.6 | 24.0 | 7,951 |
| DE | 29.0 | 24.3 | 6,626 |
| FR | 104.2 | 153.3 | 3,657 |
| PK | 16.5 | 0.8 | 1,784 |
| GB | 50.3 | 3.1 | 1,583 |
| HK | 21.8 | 1.0 | 1,562 |

### October 2026

The single largest RTT contributor is **AS9198**, adding a mean of **66.5 ms** per traceroute (43.6% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 66.5 | 43.3 | 43.6% | 4,694 |
| [AS9498](https://asrank.caida.org/asns/9498) | 104.7 | 161.7 | 37.4% | 4,458 |
| [AS50482](https://asrank.caida.org/asns/50482) | 19.4 | 11.2 | 8.2% | 3,575 |
| [AS15169](https://asrank.caida.org/asns/15169) | 52.2 | 19.8 | 39.9% | 1,931 |
| [AS9002](https://asrank.caida.org/asns/9002) | 61.3 | 61.5 | 32.4% | 1,898 |
| [AS41798](https://asrank.caida.org/asns/41798) | 33.5 | 25.9 | 17.7% | 1,452 |
| [AS35168](https://asrank.caida.org/asns/35168) | 38.5 | 38.5 | 32.8% | 1,427 |
| [AS197556](https://asrank.caida.org/asns/197556) | 32.4 | 0.0 | 14.2% | 1,301 |
| [AS20485](https://asrank.caida.org/asns/20485) | 101.0 | 95.5 | 37.2% | 1,206 |
| [AS3216](https://asrank.caida.org/asns/3216) | 43.0 | 39.4 | 19.6% | 1,149 |

By country, **KZ** contributes the most to RTT with a mean of 18.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 18.3 | 3.0 | 39,443 |
| RU | 36.9 | 33.2 | 8,876 |
| IN | 54.5 | 5.9 | 6,467 |
| DE | 29.2 | 21.9 | 4,907 |
| FR | 105.7 | 157.2 | 3,116 |
| PK | 23.4 | 7.2 | 2,699 |
| GB | 62.5 | 6.2 | 1,673 |
| HK | 33.3 | 1.9 | 1,664 |

### November 2026

The single largest RTT contributor is **AS9198**, adding a mean of **103.6 ms** per traceroute (52.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS9198](https://asrank.caida.org/asns/9198) | 103.6 | 59.2 | 52.2% | 5,523 |
| [AS9498](https://asrank.caida.org/asns/9498) | 42.8 | 5.3 | 14.3% | 4,924 |
| [AS138800](https://asrank.caida.org/asns/138800) | 0.6 | 0.3 | 0.2% | 4,924 |
| [AS50482](https://asrank.caida.org/asns/50482) | 21.5 | 14.2 | 7.8% | 3,822 |
| [AS15169](https://asrank.caida.org/asns/15169) | 26.4 | 10.6 | 19.6% | 2,907 |
| [AS9002](https://asrank.caida.org/asns/9002) | 66.9 | 69.3 | 41.1% | 2,421 |
| [AS20485](https://asrank.caida.org/asns/20485) | 90.0 | 88.0 | 29.6% | 1,575 |
| [AS41798](https://asrank.caida.org/asns/41798) | 47.8 | 31.7 | 21.7% | 1,415 |
| [AS197556](https://asrank.caida.org/asns/197556) | 30.9 | 0.0 | 10.3% | 1,083 |
| [AS35168](https://asrank.caida.org/asns/35168) | 36.5 | 14.6 | 22.2% | 998 |

By country, **KZ** contributes the most to RTT with a mean of 25.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| KZ | 25.6 | 3.7 | 41,957 |
| IN | 4.8 | 0.6 | 9,540 |
| DE | 34.5 | 24.4 | 5,528 |
| RU | 33.0 | 31.9 | 4,889 |
| HK | 31.5 | 15.6 | 2,899 |
| GB | 51.6 | 28.5 | 2,730 |
| SG | 34.9 | 6.6 | 1,681 |
| PK | 5.3 | 0.3 | 1,497 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| del02 | 29.6% | 29.2% | -0.4pp |
| del04 | 20.8% | 20.5% | -0.3pp |
| del05 | 5.8% | 6.2% | +0.4pp |
| doh02 | 0.0% | 0.0% | +0.0pp |
| hel02 | 14.8% | 14.0% | -0.8pp |
| sof01 | 13.2% | 13.7% | +0.5pp |
| sof02 | 13.5% | 14.0% | +0.5pp |
| tlv02 | 1.8% | 2.0% | +0.2pp |
| waw02 | 0.5% | 0.4% | -0.1pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 7.7 | 7.8 | +0.1 |
| **AS Path Length** (mean) | 2.7 | 2.7 | +0.0 |
| **Geo Distance** (mean) | 7758.0 km | 7784.1 km | +26.1 km |
| **Countries Traversed** (mean) | 2.5 | 2.5 | -0.0 |

### IXP Crossing

- **January 2025:** 14.7% (2,804 / 19,091)
- **February 2025:** 12.9% (8,069 / 62,325)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| BBIX_Tokyo | 6 | 21 | JP |
| DE-CIX_Frankfurt:_DE-CIX_Frankfurt_Peering_LAN | 1,206 | 3,644 | DE |
| JPNAP_Tokyo:_Peering | 16 | 27 | JP |
| LINX_LON1:_Main | 103 | 1,161 | GB |
| MSK-IX_Moscow:_MSK-IX_peering_network | 1,123 | 2,618 | RU |
| NL-ix:_Main | 219 | 557 | DE |
| NetIX | 131 | 41 | DE |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 19,091 | 62,325 |
| Unique transit ASNs | 34 | 39 |
| HHI | 0.093 | 0.099 |
| Top-1 share | 20.8% | 20.5% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $<50$ km | 0.0226 | 0.0260 | 2,680 | 8,525 |
| 200–1,000 km | 0.0773 | 0.1382 | 17 | 163 |
| 1,000–5,000 km | 0.0285 | 0.0269 | 5,865 | 19,946 |
| $>5{,}000$ km | 0.0001 | 0.0000 | 10,473 | 33,534 |
