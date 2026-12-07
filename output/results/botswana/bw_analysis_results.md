# Botswana School Traceroute Analysis Results

**Country:** Botswana (BW)  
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
| School measurements | 4,032 | 13,701 | 19,116 | 10,805 | 16,106 | 16,536 | 12,939 | 7,263 | 3,822 | 4,914 | 4,108 | 2,196 | 3,036 | 4,425 | 4,226 | 2,547 | 2,648 | 2,628 | 2,210 | 2,925 | 2,968 | 2,757 | 2,677 |
| …with a usable traceroute | 4,032 (100.0%) | 13,701 (100.0%) | 19,116 (100.0%) | 10,805 (100.0%) | 16,106 (100.0%) | 16,536 (100.0%) | 12,939 (100.0%) | 7,263 (100.0%) | 3,822 (100.0%) | 4,914 (100.0%) | 4,108 (100.0%) | 2,196 (100.0%) | 3,036 (100.0%) | 4,425 (100.0%) | 4,226 (100.0%) | 2,547 (100.0%) | 2,648 (100.0%) | 2,628 (100.0%) | 2,210 (100.0%) | 2,925 (100.0%) | 2,968 (100.0%) | 2,757 (100.0%) | 2,677 (100.0%) |
| Total rows | 4,032 | 13,701 | 19,116 | 10,805 | 16,106 | 16,536 | 12,939 | 7,263 | 3,822 | 4,914 | 4,108 | 2,196 | 3,036 | 4,425 | 4,226 | 2,547 | 2,648 | 2,628 | 2,210 | 2,925 | 2,968 | 2,757 | 2,677 |
| Unique school IPs | 158 | 279 | 291 | 233 | 246 | 219 | 242 | 294 | 239 | 275 | 394 | 260 | 408 | 582 | 645 | 364 | 401 | 418 | 341 | 465 | 447 | 395 | 458 |
| …over IPv6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 259 | 217 | 316 | 503 | 625 | 328 | 344 | 391 | 270 | 422 | 456 | 374 | 418 |
| …from schools geolocated abroad | 76 | 548 | 278 | 252 | 278 | 21 | 3 | 12 | 2 | 44 | 0 | 0 | 27 | 26 | 2 | 1 | 79 | 0 | 0 | 5 | 21 | 3 | 22 |
| …from IPs listed by several countries | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 74 | 30 | 33 | 16 | 61 |
| …not run by the Giga Meter app | 4,032 | 13,701 | 19,116 | 10,805 | 16,106 | 16,536 | 12,939 | 7,263 | 3,822 | 4,914 | 2,741 | 952 | 1,181 | 1,283 | 1,029 | 677 | 855 | 700 | 662 | 622 | 605 | 344 | 421 |
| Date range | 2025-01-25 to 2025-01-31 | 2025-02-01 to 2025-02-28 | 2025-03-01 to 2025-03-31 | 2025-04-01 to 2025-04-30 | 2025-05-01 to 2025-05-31 | 2025-06-01 to 2025-06-30 | 2025-07-01 to 2025-07-31 | 2025-08-01 to 2025-08-31 | 2025-09-01 to 2025-09-30 | 2025-10-01 to 2025-10-31 | 2025-11-01 to 2025-11-30 | 2025-12-01 to 2025-12-31 | 2026-01-01 to 2026-01-31 | 2026-02-01 to 2026-02-28 | 2026-03-01 to 2026-03-31 | 2026-04-01 to 2026-04-30 | 2026-05-01 to 2026-05-31 | 2026-06-01 to 2026-06-30 | 2026-07-01 to 2026-07-31 | 2026-08-01 to 2026-08-31 | 2026-09-01 to 2026-09-30 | 2026-10-01 to 2026-10-31 | 2026-11-01 to 2026-11-30 |

*Total rows* is everything fetched; *school measurements* is what survives the school-IP filter; *with a usable traceroute* is those carrying at least one hop. Measurements without a hop still count toward RTT, throughput and loss, but are excluded from every path-based analysis.

22 school tests (0.8%) in November 2026 are from schools GIGA lists in Botswana that geolocation places elsewhere (ZA 22). They are counted here.

97 tests geolocated here were dropped because their IP is listed by more than one country in the same month.

### Destination Servers

| Server | January 2025 Tests | February 2025 Tests | March 2025 Tests | April 2025 Tests | May 2025 Tests | June 2025 Tests | July 2025 Tests | August 2025 Tests | September 2025 Tests | October 2025 Tests | November 2025 Tests | December 2025 Tests | January 2026 Tests | February 2026 Tests | March 2026 Tests | April 2026 Tests | May 2026 Tests | June 2026 Tests | July 2026 Tests | August 2026 Tests | September 2026 Tests | October 2026 Tests | November 2026 Tests | January 2025 % | February 2025 % | March 2025 % | April 2025 % | May 2025 % | June 2025 % | July 2025 % | August 2025 % | September 2025 % | October 2025 % | November 2025 % | December 2025 % | January 2026 % | February 2026 % | March 2026 % | April 2026 % | May 2026 % | June 2026 % | July 2026 % | August 2026 % | September 2026 % | October 2026 % | November 2026 % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ams05 | -- | -- | 35 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams11 | -- | -- | 10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams15830 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ams396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bcn01 | 57 | 203 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1.4% | 1.5% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ber02 | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bom02 | -- | -- | -- | 38 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bom04 | -- | -- | -- | 78 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.7% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bru04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| bru07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cmh02 | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| cpt01 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | 1 | -- | -- | 61 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 2.3% |
| doh02 | -- | -- | 17 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| dub01 | -- | -- | -- | 35 | 46 | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | 24 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.3% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.9% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra03 | -- | -- | -- | -- | 13 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| fra08 | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb01 | 3,516 | 12,258 | 17,520 | 9,967 | 13,472 | 14,118 | 10,991 | 6,154 | 3,417 | 4,135 | 3,470 | 1,873 | 2,562 | 3,720 | 3,752 | 2,409 | 2,178 | 2,164 | 1,821 | 2,465 | 2,501 | 2,312 | 2,265 | 87.2% | 89.5% | 91.7% | 92.2% | 83.6% | 85.4% | 84.9% | 84.7% | 89.4% | 84.1% | 84.5% | 85.3% | 84.4% | 84.1% | 88.8% | 94.6% | 82.3% | 82.3% | 82.4% | 84.3% | 84.3% | 83.9% | 84.6% |
| jnb02 | 363 | 815 | 887 | 385 | 1,987 | 2,029 | 1,554 | 861 | 283 | 579 | 477 | 278 | 357 | 544 | 449 | 118 | 310 | 372 | 13 | -- | -- | -- | -- | 9.0% | 5.9% | 4.6% | 3.6% | 12.3% | 12.3% | 12.0% | 11.9% | 7.4% | 11.8% | 11.6% | 12.7% | 11.8% | 12.3% | 10.6% | 4.6% | 11.7% | 14.2% | 0.6% | 0.0% | 0.0% | 0.0% | 0.0% |
| jnb03 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 310 | 362 | 366 | 344 | 316 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 14.0% | 12.4% | 12.3% | 12.5% | 11.8% |
| lax04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 18 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 17 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lax10 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lga08 | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhe152605 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr04 | 1 | -- | -- | 3 | 60 | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.4% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| lhr07 | 1 | -- | -- | -- | 38 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mad04 | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mad06 | -- | -- | -- | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mil07 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mpm02 | 91 | 399 | 572 | 297 | 483 | 389 | 394 | 241 | 120 | 156 | 161 | 45 | 117 | 161 | 23 | 19 | 82 | 92 | 66 | 97 | 101 | 101 | 35 | 2.3% | 2.9% | 3.0% | 2.7% | 3.0% | 2.4% | 3.0% | 3.3% | 3.1% | 3.2% | 3.9% | 2.0% | 3.9% | 3.6% | 0.5% | 0.7% | 3.1% | 3.5% | 3.0% | 3.3% | 3.4% | 3.7% | 1.3% |
| mrs01 | 1 | 6 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mrs02 | 2 | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| mrs04 | -- | 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq04 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| nuq08 | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma02 | -- | -- | 63 | -- | 5 | -- | -- | -- | -- | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.3% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| oma396982 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ord02 | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| waw02 | -- | -- | 12 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.1% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yyz04 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 4 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| yyz06 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 1 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| zrh02 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 33 | -- | -- | -- | -- | -- | -- | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.2% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

### Source ASNs

The networks announcing the school IP addresses that contributed tests — normally the schools' contracted ISPs. "Tests" counts measurements; "IPs" counts distinct school addresses seen in that network, which is the better indicator of how many schools a provider actually serves.

| ASN | Organization | January 2025 Tests | January 2025 IPs | February 2025 Tests | February 2025 IPs | March 2025 Tests | March 2025 IPs | April 2025 Tests | April 2025 IPs | May 2025 Tests | May 2025 IPs | June 2025 Tests | June 2025 IPs | July 2025 Tests | July 2025 IPs | August 2025 Tests | August 2025 IPs | September 2025 Tests | September 2025 IPs | October 2025 Tests | October 2025 IPs | November 2025 Tests | November 2025 IPs | December 2025 Tests | December 2025 IPs | January 2026 Tests | January 2026 IPs | February 2026 Tests | February 2026 IPs | March 2026 Tests | March 2026 IPs | April 2026 Tests | April 2026 IPs | May 2026 Tests | May 2026 IPs | June 2026 Tests | June 2026 IPs | July 2026 Tests | July 2026 IPs | August 2026 Tests | August 2026 IPs | September 2026 Tests | September 2026 IPs | October 2026 Tests | October 2026 IPs | November 2026 Tests | November 2026 IPs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 1,603 | 23 | 5,359 | 58 | 7,301 | 61 | 3,127 | 9 | 4,583 | 15 | 5,317 | 11 | 3,190 | 21 | 2,385 | 44 | 1,213 | 31 | 1,249 | 36 | 920 | 29 | 697 | 18 | 473 | 23 | 1,013 | 43 | 786 | 49 | 628 | 24 | 173 | 24 | 343 | 27 | 124 | 23 | 650 | 34 | 569 | 45 | 581 | 44 | 542 | 47 |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 1,129 | 42 | 3,865 | 59 | 6,080 | 52 | 4,492 | 74 | 6,863 | 63 | 6,353 | 55 | 4,975 | 62 | 2,590 | 86 | 1,490 | 70 | 2,189 | 76 | 1,668 | 59 | 702 | 39 | 1,240 | 46 | 1,590 | 45 | 1,567 | 49 | 832 | 41 | 1,080 | 36 | 1,135 | 51 | 1,103 | 61 | 1,176 | 64 | 1,215 | 65 | 1,129 | 59 | 946 | 66 |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corporation | 697 | 29 | 2,428 | 70 | 3,535 | 78 | 1,255 | 62 | 2,223 | 73 | 1,981 | 52 | 1,993 | 56 | 1,023 | 62 | 452 | 61 | 670 | 70 | 539 | 61 | 236 | 33 | 423 | 78 | 522 | 79 | 490 | 100 | 320 | 46 | 385 | 56 | 355 | 47 | 336 | 45 | 260 | 47 | 331 | 47 | 335 | 44 | 366 | 51 |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprietary) L. | 371 | 46 | 1,231 | 55 | 1,514 | 50 | 954 | 48 | 1,470 | 51 | 2,032 | 60 | 1,789 | 53 | 851 | 48 | 485 | 37 | 619 | 47 | 521 | 44 | 272 | 44 | 306 | 44 | 489 | 74 | 626 | 75 | 371 | 66 | 420 | 78 | 270 | 70 | 240 | 60 | 278 | 74 | 250 | 74 | 212 | 71 | 254 | 70 |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Corporat. | 62 | 12 | 341 | 28 | 226 | 30 | 298 | 29 | 677 | 36 | 654 | 35 | 773 | 45 | 366 | 49 | 180 | 39 | 130 | 41 | 398 | 200 | 277 | 125 | 462 | 214 | 651 | 337 | 702 | 365 | 381 | 184 | 455 | 196 | 498 | 220 | 354 | 150 | 469 | 239 | 501 | 209 | 401 | 173 | 463 | 220 |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | 5 | 2 | 160 | 4 | 148 | 11 | 377 | 7 | 27 | 1 | 128 | 5 | 213 | 4 | 41 | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 33 | 4 | -- | -- | -- | -- | -- | -- | -- | -- | 20 | 4 | 13 | 3 | -- | -- | -- | -- |
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | 103 | 1 | 88 | 1 | 175 | 1 | 146 | 1 | 99 | 1 | 71 | 1 | 6 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS63949](https://asrank.caida.org/asns/63949) | Linode, LLC | -- | -- | -- | -- | -- | -- | 116 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 5 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS3352](https://asrank.caida.org/asns/3352) | TELEFONICA DE ESPANA | 3 | 1 | 114 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS12430](https://asrank.caida.org/asns/12430) | VODAFONE ESPANA S.A.U. | 57 | 1 | 112 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS62240](https://asrank.caida.org/asns/62240) | Clouvider Limited | -- | -- | -- | -- | -- | -- | -- | -- | 93 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | 38 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS63023](https://asrank.caida.org/asns/63023) | GTHost | -- | -- | -- | -- | 80 | 6 | 2 | 1 | 5 | 2 | -- | -- | -- | -- | -- | -- | -- | -- | 2 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 35 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 13 | 1 | 62 | 1 | 2 | 1 | 67 | 1 | 69 | 1 | 10 | 1 | 7 | 1 | 24 | 1 | -- | -- | 1 | 1 | 9 | 1 | 7 | 1 | 27 | 1 | 42 | 1 |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | 10 | 1 | 38 | 1 | 65 | 1 | 10 | 1 | 7 | 1 | 34 | 1 | 20 | 1 | 52 | 1 | 62 | 1 | 58 | 1 | 55 | 1 | 38 | 1 |
| [AS12876](https://asrank.caida.org/asns/12876) | ONLINE S.A.S. | -- | -- | -- | -- | 45 | 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
---

## Network Topology Graphs

Four views of one measured topology. **AS-city force-directed** is the one to start from: clusters show where routing concentrates. AS-level collapses each operator to a single node; AS-city splits it by the city its routers were seen in, which is what makes localized routing visible. Arrows point server → school throughout.

### January 2025

The AS-level graph for this period contains 25 autonomous systems connected by 31 observed edges, built from 3,895 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 82 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 31 | 3,895 |
| AS-city | 82 | 106 | 4,007 |
- IXP nodes in AS-city graph: **4**

### February 2025

The AS-level graph for this period contains 25 autonomous systems connected by 37 observed edges, built from 13,245 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 93 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 37 | 13,245 |
| AS-city | 93 | 142 | 13,617 |
- IXP nodes in AS-city graph: **6**

### March 2025

The AS-level graph for this period contains 21 autonomous systems connected by 35 observed edges, built from 14,770 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 95 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 35 | 14,770 |
| AS-city | 95 | 152 | 18,755 |
- IXP nodes in AS-city graph: **4**

### April 2025

The AS-level graph for this period contains 23 autonomous systems connected by 39 observed edges, built from 6,713 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 79 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 39 | 6,713 |
| AS-city | 79 | 133 | 10,483 |
- IXP nodes in AS-city graph: **4**

### May 2025

The AS-level graph for this period contains 30 autonomous systems connected by 52 observed edges, built from 10,371 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 96 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 30 | 52 | 10,371 |
| AS-city | 96 | 165 | 15,800 |
- IXP nodes in AS-city graph: **3**

### June 2025

The AS-level graph for this period contains 16 autonomous systems connected by 31 observed edges, built from 11,236 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 53 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 31 | 11,236 |
| AS-city | 53 | 102 | 16,287 |
- IXP nodes in AS-city graph: **2**

### July 2025

The AS-level graph for this period contains 16 autonomous systems connected by 34 observed edges, built from 8,710 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 59 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 16 | 34 | 8,710 |
| AS-city | 59 | 121 | 12,782 |
- IXP nodes in AS-city graph: **6**

### August 2025

The AS-level graph for this period contains 24 autonomous systems connected by 39 observed edges, built from 5,196 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 88 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 39 | 5,196 |
| AS-city | 88 | 152 | 7,176 |
- IXP nodes in AS-city graph: **4**

### September 2025

The AS-level graph for this period contains 21 autonomous systems connected by 36 observed edges, built from 2,605 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 55 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 21 | 36 | 2,605 |
| AS-city | 55 | 89 | 3,763 |
- IXP nodes in AS-city graph: **2**

### October 2025

The AS-level graph for this period contains 25 autonomous systems connected by 41 observed edges, built from 2,905 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 81 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 41 | 2,905 |
| AS-city | 81 | 128 | 4,704 |
- IXP nodes in AS-city graph: **2**

### November 2025

The AS-level graph for this period contains 17 autonomous systems connected by 33 observed edges, built from 2,193 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 64 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 17 | 33 | 2,193 |
| AS-city | 64 | 114 | 3,984 |
- IXP nodes in AS-city graph: **3**

### December 2025

The AS-level graph for this period contains 20 autonomous systems connected by 36 observed edges, built from 1,004 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 64 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 36 | 1,004 |
| AS-city | 64 | 110 | 2,111 |
- IXP nodes in AS-city graph: **3**

### January 2026

The AS-level graph for this period contains 20 autonomous systems connected by 39 observed edges, built from 1,628 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 108 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 39 | 1,628 |
| AS-city | 108 | 183 | 2,937 |
- IXP nodes in AS-city graph: **4**

### February 2026

The AS-level graph for this period contains 20 autonomous systems connected by 41 observed edges, built from 2,372 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 106 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 20 | 41 | 2,372 |
| AS-city | 106 | 207 | 4,354 |
- IXP nodes in AS-city graph: **3**

### March 2026

The AS-level graph for this period contains 26 autonomous systems connected by 43 observed edges, built from 2,698 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 102 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 26 | 43 | 2,698 |
| AS-city | 102 | 193 | 4,200 |
- IXP nodes in AS-city graph: **2**

### April 2026

The AS-level graph for this period contains 25 autonomous systems connected by 38 observed edges, built from 1,861 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 60 location-specific nodes, of which **2** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 25 | 38 | 1,861 |
| AS-city | 60 | 104 | 2,523 |
- IXP nodes in AS-city graph: **2**

### May 2026

The AS-level graph for this period contains 36 autonomous systems connected by 67 observed edges, built from 2,408 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 130 location-specific nodes, of which **6** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 36 | 67 | 2,408 |
| AS-city | 130 | 190 | 2,597 |
- IXP nodes in AS-city graph: **6**

### June 2026

The AS-level graph for this period contains 23 autonomous systems connected by 45 observed edges, built from 2,323 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 58 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 45 | 2,323 |
| AS-city | 58 | 112 | 2,573 |
- IXP nodes in AS-city graph: **3**

### July 2026

The AS-level graph for this period contains 23 autonomous systems connected by 48 observed edges, built from 2,077 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 96 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 23 | 48 | 2,077 |
| AS-city | 96 | 185 | 2,166 |
- IXP nodes in AS-city graph: **5**

### August 2026

The AS-level graph for this period contains 24 autonomous systems connected by 54 observed edges, built from 2,923 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 83 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 24 | 54 | 2,923 |
| AS-city | 83 | 154 | 2,923 |
- IXP nodes in AS-city graph: **5**

### September 2026

The AS-level graph for this period contains 27 autonomous systems connected by 62 observed edges, built from 2,662 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 85 location-specific nodes, of which **4** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 27 | 62 | 2,662 |
| AS-city | 85 | 177 | 2,939 |
- IXP nodes in AS-city graph: **4**

### October 2026

The AS-level graph for this period contains 19 autonomous systems connected by 35 observed edges, built from 2,282 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 70 location-specific nodes, of which **3** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 19 | 35 | 2,282 |
| AS-city | 70 | 128 | 2,743 |
- IXP nodes in AS-city graph: **3**

### November 2026

The AS-level graph for this period contains 18 autonomous systems connected by 37 observed edges, built from 2,658 valid traceroute measurements. Each node is a network operator; each edge is a peering or transit link observed at least once in school traffic. 
The finer-grained AS-city graph resolves routing through 84 location-specific nodes, of which **5** are Internet Exchange Points: physical facilities where ISPs and content networks peer directly. A high IXP-node count suggests traffic is exchanged at multiple peering locations rather than being funnelled through a single upstream provider.

| Graph | Nodes | Edges | Valid measurements |
|---|---|---|---|
| AS-level | 18 | 37 | 2,658 |
| AS-city | 84 | 142 | 2,658 |
- IXP nodes in AS-city graph: **5**

---

## Average Path Length: Local vs International

Path length counts the intermediate hops, at both the IP and autonomous-system level, that school traffic traverses before reaching its destination. Longer paths generally correlate with higher latency and more opportunities for packet loss. The table below shows mean / median across local (domestic M-Lab server) and international destinations.

### January 2025

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 980 km (median 322 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 9.0 | 8.3 / 9.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 979.7 / 322.0 | 979.7 / 322.0 |
| **Countries Traversed** | 2.2 / 2.0 | 2.2 / 2.0 |
*(mean / median)*

### February 2025

Across all destinations this period, traceroutes traverse a mean of **8.3 IP hops** and cross **2.5 autonomous systems** on average. The mean geographic path distance is 618 km (median 322 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 8.3 / 9.0 | 8.3 / 9.0 |
| **AS Path Length** | 2.5 / 2.0 | 2.5 / 2.0 |
| **Geographic Distance (km)** | 617.7 / 322.0 | 617.7 / 322.0 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### March 2025

Across all destinations this period, traceroutes traverse a mean of **7.8 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 822 km (median 734 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.8 / 8.0 | 7.8 / 8.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 822.5 / 734.1 | 822.5 / 734.1 |
| **Countries Traversed** | 2.6 / 2.0 | 2.6 / 2.0 |
*(mean / median)*

### April 2025

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 542 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 7.0 | 6.8 / 7.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 542.3 / 297.1 | 542.3 / 297.1 |
| **Countries Traversed** | 2.0 / 2.0 | 2.0 / 2.0 |
*(mean / median)*

### May 2025

Across all destinations this period, traceroutes traverse a mean of **6.5 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 418 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.5 / 6.0 | 6.5 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 417.9 / 297.1 | 417.9 / 297.1 |
| **Countries Traversed** | 1.5 / 1.0 | 1.5 / 1.0 |
*(mean / median)*

### June 2025

Across all destinations this period, traceroutes traverse a mean of **6.9 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 431 km (median 296 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.9 / 6.0 | 6.9 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 431.0 / 296.3 | 431.0 / 296.3 |
| **Countries Traversed** | 1.8 / 2.0 | 1.8 / 2.0 |
*(mean / median)*

### July 2025

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 371 km (median 316 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 6.0 | 6.8 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 371.5 / 316.0 | 371.5 / 316.0 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### August 2025

Across all destinations this period, traceroutes traverse a mean of **7.0 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 402 km (median 298 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.0 / 7.0 | 7.0 / 7.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 402.3 / 297.5 | 402.3 / 297.5 |
| **Countries Traversed** | 1.5 / 1.0 | 1.5 / 1.0 |
*(mean / median)*

### September 2025

Across all destinations this period, traceroutes traverse a mean of **6.6 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 437 km (median 305 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.6 / 6.0 | 6.6 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 437.3 / 304.8 | 437.3 / 304.8 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### October 2025

Across all destinations this period, traceroutes traverse a mean of **6.1 IP hops** and cross **1.9 autonomous systems** on average. The mean geographic path distance is 451 km (median 305 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.1 / 6.0 | 6.1 / 6.0 |
| **AS Path Length** | 1.9 / 2.0 | 1.9 / 2.0 |
| **Geographic Distance (km)** | 451.0 / 304.8 | 451.0 / 304.8 |
| **Countries Traversed** | 1.7 / 1.0 | 1.7 / 1.0 |
*(mean / median)*

### November 2025

Across all destinations this period, traceroutes traverse a mean of **5.5 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 1,554 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.5 / 4.0 | 5.5 / 4.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 1553.8 / 296.9 | 1553.8 / 296.9 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### December 2025

Across all destinations this period, traceroutes traverse a mean of **5.1 IP hops** and cross **1.6 autonomous systems** on average. The mean geographic path distance is 2,001 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.1 / 4.0 | 5.1 / 4.0 |
| **AS Path Length** | 1.6 / 1.0 | 1.6 / 1.0 |
| **Geographic Distance (km)** | 2001.1 / 296.9 | 2001.1 / 296.9 |
| **Countries Traversed** | 1.2 / 1.0 | 1.2 / 1.0 |
*(mean / median)*

### January 2026

Across all destinations this period, traceroutes traverse a mean of **5.2 IP hops** and cross **1.7 autonomous systems** on average. The mean geographic path distance is 2,570 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.2 / 4.0 | 5.2 / 4.0 |
| **AS Path Length** | 1.7 / 2.0 | 1.7 / 2.0 |
| **Geographic Distance (km)** | 2570.1 / 296.9 | 2570.1 / 296.9 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### February 2026

Across all destinations this period, traceroutes traverse a mean of **5.3 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 4,231 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.3 / 4.0 | 5.3 / 4.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 4230.5 / 296.9 | 4230.5 / 296.9 |
| **Countries Traversed** | 1.3 / 1.0 | 1.3 / 1.0 |
*(mean / median)*

### March 2026

Across all destinations this period, traceroutes traverse a mean of **5.6 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 5,220 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.6 / 5.0 | 5.6 / 5.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 5219.6 / 296.9 | 5219.6 / 296.9 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### April 2026

Across all destinations this period, traceroutes traverse a mean of **5.9 IP hops** and cross **1.8 autonomous systems** on average. The mean geographic path distance is 4,595 km (median 298 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 5.9 / 6.0 | 5.9 / 6.0 |
| **AS Path Length** | 1.8 / 2.0 | 1.8 / 2.0 |
| **Geographic Distance (km)** | 4594.8 / 297.5 | 4594.8 / 297.5 |
| **Countries Traversed** | 1.6 / 2.0 | 1.6 / 2.0 |
*(mean / median)*

### May 2026

Across all destinations this period, traceroutes traverse a mean of **6.0 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 4,714 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.0 / 6.0 | 6.0 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 4713.6 / 296.9 | 4713.6 / 296.9 |
| **Countries Traversed** | 1.6 / 1.0 | 1.6 / 1.0 |
*(mean / median)*

### June 2026

Across all destinations this period, traceroutes traverse a mean of **6.1 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 6,521 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.1 / 6.0 | 6.1 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 6521.1 / 296.9 | 6521.1 / 296.9 |
| **Countries Traversed** | 1.5 / 1.0 | 1.5 / 1.0 |
*(mean / median)*

### July 2026

Across all destinations this period, traceroutes traverse a mean of **6.4 IP hops** and cross **2.1 autonomous systems** on average. The mean geographic path distance is 4,914 km (median 297 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.4 / 6.0 | 6.4 / 6.0 |
| **AS Path Length** | 2.1 / 2.0 | 2.1 / 2.0 |
| **Geographic Distance (km)** | 4914.3 / 296.9 | 4914.3 / 296.9 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### August 2026

Across all destinations this period, traceroutes traverse a mean of **6.8 IP hops** and cross **2.6 autonomous systems** on average. The mean geographic path distance is 412 km (median 296 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.8 / 6.0 | 6.8 / 6.0 |
| **AS Path Length** | 2.6 / 3.0 | 2.6 / 3.0 |
| **Geographic Distance (km)** | 412.1 / 296.3 | 412.1 / 296.3 |
| **Countries Traversed** | 1.4 / 1.0 | 1.4 / 1.0 |
*(mean / median)*

### September 2026

Across all destinations this period, traceroutes traverse a mean of **6.7 IP hops** and cross **2.4 autonomous systems** on average. The mean geographic path distance is 2,202 km (median 296 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.7 / 6.0 | 6.7 / 6.0 |
| **AS Path Length** | 2.4 / 2.0 | 2.4 / 2.0 |
| **Geographic Distance (km)** | 2201.7 / 296.3 | 2201.7 / 296.3 |
| **Countries Traversed** | 1.5 / 1.0 | 1.5 / 1.0 |
*(mean / median)*

### October 2026

Across all destinations this period, traceroutes traverse a mean of **6.5 IP hops** and cross **2.0 autonomous systems** on average. The mean geographic path distance is 4,548 km (median 296 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 6.5 / 6.0 | 6.5 / 6.0 |
| **AS Path Length** | 2.0 / 2.0 | 2.0 / 2.0 |
| **Geographic Distance (km)** | 4547.7 / 296.3 | 4547.7 / 296.3 |
| **Countries Traversed** | 1.6 / 2.0 | 1.6 / 2.0 |
*(mean / median)*

### November 2026

Across all destinations this period, traceroutes traverse a mean of **7.4 IP hops** and cross **2.3 autonomous systems** on average. The mean geographic path distance is 482 km (median 329 km), which reflects the physical routing footprint of school traffic.

| Metric | International | Overall |
|---|---|---|
| **IP Hops** | 7.4 / 7.0 | 7.4 / 7.0 |
| **AS Path Length** | 2.3 / 2.0 | 2.3 / 2.0 |
| **Geographic Distance (km)** | 482.0 / 328.9 | 482.0 / 328.9 |
| **Countries Traversed** | 1.5 / 1.0 | 1.5 / 1.0 |
*(mean / median)*

---

## IXP Crossing Analysis

IXPs are shared facilities where networks interconnect directly instead of buying transit. $f_{\text{IXP}}$ is the share of tests with at least one hop in a known IXP prefix. It indicates local interconnection, not quality — crossing an IXP is not automatically faster, and more crossings are not better.

### January 2025

A crossing rate this high ($f_{\text{IXP}} = 3,548 / 4,032 = 88.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 88.0% of tests cross at least one IXP (3,548 / 4,032)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bcn01 | 5.3% | 0.05 | 57 |
| jnb01 | 98.2% | 0.98 | 3,516 |
| jnb02 | 0.0% | 0.00 | 363 |
| lhr04 | 0.0% | 0.00 | 1 |
| lhr07 | 0.0% | 0.00 | 1 |
| mpm02 | 100.0% | 1.00 | 91 |
| mrs01 | 0.0% | 0.00 | 1 |
| mrs02 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS3352](https://asrank.caida.org/asns/3352) | TELEFONICA DE ESPANA | **100.0%** | 3 | [CATNIX](https://www.peeringdb.com/search?q=CATNIX) (100.0%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **100.0%** | 5 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **96.4%** | 697 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (84.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (11.9%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **95.0%** | 1,129 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (89.2%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (5.8%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **90.8%** | 371 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (90.8%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **86.8%** | 1,603 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (53.3%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (33.4%) |
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **64.1%** | 103 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (47.6%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (16.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | 3.2% | 62 | [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (3.2%) |
| [AS12430](https://asrank.caida.org/asns/12430) | VODAFONE ESPANA S.A.U. | 0.0% | 57 | -- |
| [AS205771](https://asrank.caida.org/asns/205771) | IBM United Kingdom Limited | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 1,895 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 1,648 | ZA | jnb01, mpm02 |
| [CATNIX](https://www.peeringdb.com/search?q=CATNIX) | 3 | ES | bcn01 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 2 | ZA | jnb01 |

### February 2025

A crossing rate this high ($f_{\text{IXP}} = 12,688 / 13,701 = 92.6\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 92.6% of tests cross at least one IXP (12,688 / 13,701)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bcn01 | 53.2% | 0.53 | 203 |
| ber02 | 0.0% | 0.00 | 3 |
| jnb01 | 99.4% | 0.99 | 12,258 |
| jnb02 | 0.0% | 0.00 | 815 |
| mpm02 | 99.0% | 0.99 | 399 |
| mrs01 | 0.0% | 0.00 | 6 |
| mrs02 | 0.0% | 0.00 | 12 |
| mrs04 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **99.7%** | 2,428 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (88.1%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (11.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **99.1%** | 341 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (45.5%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (31.7%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (20.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (1.8%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **98.8%** | 160 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (96.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.5%) |
| [AS3352](https://asrank.caida.org/asns/3352) | TELEFONICA DE ESPANA | **94.7%** | 114 | [CATNIX](https://www.peeringdb.com/search?q=CATNIX) (94.7%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **92.1%** | 3,865 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (53.8%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (36.0%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (2.4%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **91.6%** | 5,359 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (72.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (19.5%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.1%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **91.1%** | 1,231 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (91.1%) |
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **80.7%** | 88 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (77.3%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (3.4%) |
| [AS3209](https://asrank.caida.org/asns/3209) | Vodafone GmbH | 0.0% | 3 | -- |
| [AS12430](https://asrank.caida.org/asns/12430) | VODAFONE ESPANA S.A.U. | 0.0% | 112 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 8,623 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 3,779 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 166 | ZA | jnb01 |
| [CATNIX](https://www.peeringdb.com/search?q=CATNIX) | 108 | ES | bcn01 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 6 | ZA | mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 6 | ZA | jnb01 |

### March 2025

A crossing rate this high ($f_{\text{IXP}} = 14,281 / 19,116 = 74.7\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 74.7% of tests cross at least one IXP (14,281 / 19,116)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 35 |
| ams11 | 0.0% | 0.00 | 10 |
| doh02 | 0.0% | 0.00 | 17 |
| jnb01 | 78.9% | 0.79 | 17,520 |
| jnb02 | 0.0% | 0.00 | 887 |
| mpm02 | 78.5% | 0.78 | 572 |
| oma02 | 0.0% | 0.00 | 63 |
| waw02 | 0.0% | 0.00 | 12 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **100.0%** | 226 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (52.2%), [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) (29.2%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (10.6%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (8.0%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **98.6%** | 148 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (98.6%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **97.2%** | 3,535 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (84.9%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (12.3%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **94.2%** | 1,514 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (91.9%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (2.2%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **94.0%** | 7,301 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (55.8%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (38.1%) |
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **91.4%** | 175 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (91.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 33.3% | 6,080 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (30.1%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.3%) |
| [AS12876](https://asrank.caida.org/asns/12876) | ONLINE S.A.S. | 0.0% | 45 | -- |
| [AS16276](https://asrank.caida.org/asns/16276) | OVH SAS | 0.0% | 12 | -- |
| [AS63023](https://asrank.caida.org/asns/63023) | GTHost | 0.0% | 80 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 10,415 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 3,782 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Durban](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Durban) | 66 | ZA | jnb01 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 18 | ZA | jnb01 |

### April 2025

With a crossing rate of $f_{\text{IXP}} = 6,563 / 10,805 = 60.7\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 60.7% of tests cross at least one IXP (6,563 / 10,805)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bom02 | 0.0% | 0.00 | 38 |
| bom04 | 0.0% | 0.00 | 78 |
| cmh02 | 0.0% | 0.00 | 1 |
| dub01 | 100.0% | 1.00 | 35 |
| jnb01 | 63.6% | 0.64 | 9,967 |
| jnb02 | 0.3% | 0.00 | 385 |
| lhr04 | 0.0% | 0.00 | 3 |
| mpm02 | 64.0% | 0.64 | 297 |
| ord02 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **98.2%** | 1,255 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (81.4%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (16.8%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **97.6%** | 377 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (97.6%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **97.1%** | 3,127 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (55.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (41.6%) |
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **95.9%** | 146 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (95.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **95.6%** | 298 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (95.6%) |
| [AS8560](https://asrank.caida.org/asns/8560) | 1&1 Internet SE | **92.1%** | 38 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (92.1%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **91.5%** | 954 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (91.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.5%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 13.2% | 4,492 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (8.4%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (4.8%), [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) (0.0%) |
| [AS63023](https://asrank.caida.org/asns/63023) | GTHost | 0.0% | 2 | -- |
| [AS63949](https://asrank.caida.org/asns/63949) | Linode, LLC | 0.0% | 116 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 3,841 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 2,686 | ZA | jnb01, jnb02, mpm02 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 35 | GB | dub01 |
| [DE-CIX Frankfurt: DE-CIX Frankfurt Peering LAN](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt%3A%20DE-CIX%20Frankfurt%20Peering%20LAN) | 1 | DE | mpm02 |

### May 2025

With a crossing rate of $f_{\text{IXP}} = 8,510 / 16,106 = 52.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 52.8% of tests cross at least one IXP (8,510 / 16,106)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dub01 | 23.9% | 0.24 | 46 |
| fra03 | 0.0% | 0.00 | 13 |
| fra08 | 0.0% | 0.00 | 2 |
| jnb01 | 59.7% | 0.60 | 13,472 |
| jnb02 | 9.7% | 0.10 | 1,987 |
| lhr04 | 0.0% | 0.00 | 60 |
| lhr07 | 0.0% | 0.00 | 38 |
| mpm02 | 54.5% | 0.54 | 483 |
| oma02 | 0.0% | 0.00 | 5 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS8560](https://asrank.caida.org/asns/8560) | 1&1 Internet SE | **100.0%** | 11 | [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) (100.0%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **100.0%** | 27 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (100.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **93.5%** | 2,223 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (60.8%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (32.7%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **90.0%** | 1,470 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (71.3%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (18.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.4%** | 677 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (85.7%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (1.8%) |
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **86.9%** | 99 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (86.9%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **85.8%** | 4,583 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (56.2%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (29.6%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 6.7% | 6,863 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (3.5%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.2%) |
| [AS24940](https://asrank.caida.org/asns/24940) | Hetzner Online GmbH | 0.0% | 15 | -- |
| [AS51167](https://asrank.caida.org/asns/51167) | Contabo GmbH | 0.0% | 40 | -- |
| [AS62240](https://asrank.caida.org/asns/62240) | Clouvider Limited | 0.0% | 93 | -- |
| [AS63023](https://asrank.caida.org/asns/63023) | GTHost | 0.0% | 5 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 4,495 | ZA | jnb01, jnb02, mpm02 |
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 4,004 | ZA | jnb01, mpm02 |
| [LINX LON1: Main](https://www.peeringdb.com/search?q=LINX%20LON1%3A%20Main) | 11 | GB | dub01 |

### June 2025

With a crossing rate of $f_{\text{IXP}} = 9,436 / 16,536 = 57.1\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 57.1% of tests cross at least one IXP (9,436 / 16,536)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 64.0% | 0.64 | 14,118 |
| jnb02 | 8.0% | 0.08 | 2,029 |
| mpm02 | 59.6% | 0.60 | 389 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **100.0%** | 71 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (100.0%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **95.3%** | 128 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (95.3%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **91.6%** | 1,981 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (74.1%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (17.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **90.2%** | 654 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (84.7%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (5.5%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **87.4%** | 2,032 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (78.1%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (9.3%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **87.2%** | 5,317 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (72.8%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (14.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 6.7% | 6,353 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (4.4%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (2.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 7,750 | ZA | jnb01, jnb02, mpm02 |
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 1,686 | ZA | jnb01, mpm02 |

### July 2025

With a crossing rate of $f_{\text{IXP}} = 7,232 / 12,939 = 55.9\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 55.9% of tests cross at least one IXP (7,232 / 12,939)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 61.7% | 0.62 | 10,991 |
| jnb02 | 13.1% | 0.13 | 1,554 |
| mpm02 | 62.2% | 0.62 | 394 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS327776](https://asrank.caida.org/asns/327776) | STATURE (PTY) LTD | **100.0%** | 6 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **92.1%** | 773 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (72.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (16.2%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.6%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **90.1%** | 213 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (75.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (15.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **89.9%** | 1,993 | [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (39.5%), [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (26.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (11.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (11.6%), [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) (0.1%), [CINX](https://www.peeringdb.com/search?q=CINX) (0.1%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **86.8%** | 1,789 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (72.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (13.6%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (1.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.2%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **84.1%** | 3,190 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (58.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (20.8%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (3.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.6%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 5.9% | 4,975 | [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) (4.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.4%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (0.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX: JINX Peering](https://www.peeringdb.com/search?q=JINX%3A%20JINX%20Peering) | 4,461 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,339 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 1,131 | ZA | jnb01, jnb02, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 297 | ZA | jnb01, jnb02, mpm02 |
| [CINX: CINX Peering](https://www.peeringdb.com/search?q=CINX%3A%20CINX%20Peering) | 2 | ZA | mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 2 | ZA | mpm02 |

### August 2025

With a crossing rate of $f_{\text{IXP}} = 4,417 / 7,263 = 60.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 60.8% of tests cross at least one IXP (4,417 / 7,263)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| dub01 | 100.0% | 1.00 | 3 |
| jnb01 | 67.8% | 0.68 | 6,154 |
| jnb02 | 9.8% | 0.10 | 861 |
| lhr04 | 0.0% | 0.00 | 1 |
| mad04 | 0.0% | 0.00 | 1 |
| mad06 | 0.0% | 0.00 | 2 |
| mpm02 | 64.7% | 0.65 | 241 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **93.4%** | 1,023 | [JINX](https://www.peeringdb.com/search?q=JINX) (54.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.8%), [CINX](https://www.peeringdb.com/search?q=CINX) (0.1%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **90.2%** | 41 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.2%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **88.5%** | 851 | [JINX](https://www.peeringdb.com/search?q=JINX) (85.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.7%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **87.6%** | 2,385 | [JINX](https://www.peeringdb.com/search?q=JINX) (56.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **86.1%** | 366 | [JINX](https://www.peeringdb.com/search?q=JINX) (80.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.0%) |
| [AS9009](https://asrank.caida.org/asns/9009) | M247 Ltd | **75.0%** | 4 | [INEX LAN1](https://www.peeringdb.com/search?q=INEX%20LAN1) (75.0%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 10.2% | 2,590 | [JINX](https://www.peeringdb.com/search?q=JINX) (9.3%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.9%) |
| [AS8560](https://asrank.caida.org/asns/8560) | 1&1 Internet SE | 0.0% | 3 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 3,164 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,249 | ZA | jnb01, jnb02, mpm02 |
| [INEX LAN1](https://www.peeringdb.com/search?q=INEX%20LAN1) | 3 | IE | dub01 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 1 | ZA | mpm02 |

### September 2025

With a crossing rate of $f_{\text{IXP}} = 2,341 / 3,822 = 61.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 61.3% of tests cross at least one IXP (2,341 / 3,822)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 66.0% | 0.66 | 3,417 |
| jnb02 | 5.7% | 0.06 | 283 |
| mpm02 | 59.2% | 0.59 | 120 |
| nuq04 | 0.0% | 0.00 | 1 |
| nuq08 | 0.0% | 0.00 | 1 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **98.5%** | 452 | [JINX](https://www.peeringdb.com/search?q=JINX) (59.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (38.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **95.0%** | 180 | [JINX](https://www.peeringdb.com/search?q=JINX) (94.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.6%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **93.4%** | 485 | [JINX](https://www.peeringdb.com/search?q=JINX) (73.4%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (20.0%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **90.4%** | 1,213 | [JINX](https://www.peeringdb.com/search?q=JINX) (63.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (26.7%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 11.7% | 1,490 | [JINX](https://www.peeringdb.com/search?q=JINX) (10.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.7%) |
| [AS63949](https://asrank.caida.org/asns/63949) | Linode, LLC | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,717 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 624 | ZA | jnb01, jnb02, mpm02 |

### October 2025

With a crossing rate of $f_{\text{IXP}} = 2,432 / 4,914 = 49.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 49.5% of tests cross at least one IXP (2,432 / 4,914)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| bru04 | 0.0% | 0.00 | 1 |
| bru07 | 0.0% | 0.00 | 1 |
| jnb01 | 56.4% | 0.56 | 4,135 |
| jnb02 | 2.2% | 0.02 | 579 |
| lax04 | 0.0% | 0.00 | 18 |
| lax06 | 0.0% | 0.00 | 17 |
| lax10 | 0.0% | 0.00 | 3 |
| lga04 | 0.0% | 0.00 | 1 |
| lga08 | 0.0% | 0.00 | 1 |
| mpm02 | 55.1% | 0.55 | 156 |
| oma02 | 0.0% | 0.00 | 2 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 13 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **90.3%** | 670 | [JINX](https://www.peeringdb.com/search?q=JINX) (61.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (28.4%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **86.9%** | 130 | [JINX](https://www.peeringdb.com/search?q=JINX) (70.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (16.2%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **86.3%** | 619 | [JINX](https://www.peeringdb.com/search?q=JINX) (54.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (32.1%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **83.3%** | 1,249 | [JINX](https://www.peeringdb.com/search?q=JINX) (62.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (21.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 5.8% | 2,189 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.5%) |
| [AS16276](https://asrank.caida.org/asns/16276) | OVH SAS | 0.0% | 2 | -- |
| [AS62240](https://asrank.caida.org/asns/62240) | Clouvider Limited | 0.0% | 38 | -- |
| [AS63023](https://asrank.caida.org/asns/63023) | GTHost | 0.0% | 2 | -- |
| [AS63949](https://asrank.caida.org/asns/63949) | Linode, LLC | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,628 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 804 | ZA | jnb01, jnb02, mpm02 |

### November 2025

With a crossing rate of $f_{\text{IXP}} = 1,758 / 4,108 = 42.8\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 42.8% of tests cross at least one IXP (1,758 / 4,108)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 48.3% | 0.48 | 3,470 |
| jnb02 | 0.4% | 0.00 | 477 |
| mpm02 | 49.1% | 0.49 | 161 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 62 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **90.0%** | 521 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **87.9%** | 398 | [JINX](https://www.peeringdb.com/search?q=JINX) (56.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.2%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **87.8%** | 539 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (81.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (6.5%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 31.0% | 920 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (29.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.2%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 7.1% | 1,668 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,479 | ZA | jnb01, jnb02, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 278 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | mpm02 |

### December 2025

With a crossing rate of $f_{\text{IXP}} = 779 / 2,196 = 35.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 35.5% of tests cross at least one IXP (779 / 2,196)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 40.8% | 0.41 | 1,873 |
| jnb02 | 0.0% | 0.00 | 278 |
| mpm02 | 33.3% | 0.33 | 45 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 2 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **89.8%** | 236 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (76.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (13.6%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **88.4%** | 277 | [JINX](https://www.peeringdb.com/search?q=JINX) (69.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (18.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **84.9%** | 272 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 9.0% | 702 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (3.4%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 2.3% | 697 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (2.3%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 528 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 250 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 1 | DE | mpm02 |

### January 2026

With a crossing rate of $f_{\text{IXP}} = 1,315 / 3,036 = 43.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 43.3% of tests cross at least one IXP (1,315 / 3,036)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 49.0% | 0.49 | 2,562 |
| jnb02 | 2.2% | 0.02 | 357 |
| mpm02 | 44.4% | 0.44 | 117 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **100.0%** | 27 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (14.8%) |
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **98.5%** | 67 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (98.5%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **92.1%** | 38 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (47.4%), [JINX](https://www.peeringdb.com/search?q=JINX) (44.7%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **87.9%** | 306 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (60.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (27.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **86.4%** | 462 | [JINX](https://www.peeringdb.com/search?q=JINX) (58.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (27.1%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **83.9%** | 423 | [JINX](https://www.peeringdb.com/search?q=JINX) (45.2%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (36.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (2.4%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 13.7% | 473 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.8%), [JINX](https://www.peeringdb.com/search?q=JINX) (5.9%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 8.0% | 1,240 | [JINX](https://www.peeringdb.com/search?q=JINX) (7.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.9%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 685 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 618 | ZA | jnb01, jnb02, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 10 | ZA | mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | mpm02 |

### February 2026

With a crossing rate of $f_{\text{IXP}} = 1,872 / 4,425 = 42.3\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 42.3% of tests cross at least one IXP (1,872 / 4,425)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 48.0% | 0.48 | 3,720 |
| jnb02 | 1.7% | 0.02 | 544 |
| mpm02 | 49.1% | 0.49 | 161 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 69 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **95.4%** | 65 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (83.1%), [JINX](https://www.peeringdb.com/search?q=JINX) (12.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **88.9%** | 651 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (2.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **84.9%** | 489 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (64.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (20.2%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **84.3%** | 522 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (51.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (32.4%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.6%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 15.5% | 1,013 | [JINX](https://www.peeringdb.com/search?q=JINX) (13.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (1.7%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | 15.4% | 26 | [JINX](https://www.peeringdb.com/search?q=JINX) (15.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 9.2% | 1,590 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (7.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (2.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,402 | ZA | jnb01, jnb02, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 467 | ZA | jnb01, mpm02 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 3 | ZA | mpm02 |

### March 2026

With a crossing rate of $f_{\text{IXP}} = 2,263 / 4,226 = 53.5\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 53.5% of tests cross at least one IXP (2,263 / 4,226)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 59.9% | 0.60 | 3,752 |
| jnb02 | 0.7% | 0.01 | 449 |
| lhe152605 | 0.0% | 0.00 | 2 |
| mpm02 | 60.9% | 0.61 | 23 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **100.0%** | 33 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **100.0%** | 10 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **89.9%** | 626 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (89.9%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **86.3%** | 702 | [JINX](https://www.peeringdb.com/search?q=JINX) (85.8%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.6%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **80.6%** | 490 | [JINX](https://www.peeringdb.com/search?q=JINX) (49.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.6%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | 27.8% | 1,567 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (22.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (5.9%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 26.7% | 786 | [JINX](https://www.peeringdb.com/search?q=JINX) (20.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (6.7%) |
| [AS49273](https://asrank.caida.org/asns/49273) | Foreign Enterprise COSCOM Liabilit. | 0.0% | 2 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,172 | ZA | jnb01, jnb02, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,091 | ZA | jnb01 |

### April 2026

With a crossing rate of $f_{\text{IXP}} = 1,763 / 2,547 = 69.2\%$, a substantial share of school traffic touches an IXP, but a significant fraction is exchanged some other way — settlement-free private peering and paid transit both leave no IXP hop.

**Overall:** 69.2% of tests cross at least one IXP (1,763 / 2,547)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 72.5% | 0.73 | 2,409 |
| jnb02 | 0.0% | 0.00 | 118 |
| lhe152605 | 0.0% | 0.00 | 1 |
| mpm02 | 84.2% | 0.84 | 19 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 7 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **100.0%** | 7 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **96.2%** | 371 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (96.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **95.3%** | 381 | [JINX](https://www.peeringdb.com/search?q=JINX) (95.3%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **94.0%** | 832 | [JINX](https://www.peeringdb.com/search?q=JINX) (81.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (13.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **57.8%** | 320 | [JINX](https://www.peeringdb.com/search?q=JINX) (49.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.1%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 9.9% | 628 | [JINX](https://www.peeringdb.com/search?q=JINX) (9.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.2%) |
| [AS49273](https://asrank.caida.org/asns/49273) | Foreign Enterprise COSCOM Liabilit. | 0.0% | 1 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,264 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 499 | ZA | jnb01, mpm02 |

### May 2026

A crossing rate this high ($f_{\text{IXP}} = 2,007 / 2,648 = 75.8\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 75.8% of tests cross at least one IXP (2,007 / 2,648)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| ams05 | 0.0% | 0.00 | 3 |
| ams15830 | 100.0% | 1.00 | 1 |
| ams396982 | 0.0% | 0.00 | 2 |
| cpt01 | 100.0% | 1.00 | 1 |
| dub01 | 0.0% | 0.00 | 24 |
| jnb01 | 91.4% | 0.91 | 2,178 |
| jnb02 | 1.0% | 0.01 | 310 |
| lhr04 | 0.0% | 0.00 | 2 |
| lhr07 | 0.0% | 0.00 | 1 |
| mil06 | 0.0% | 0.00 | 1 |
| mil07 | 0.0% | 0.00 | 1 |
| mpm02 | 13.4% | 0.13 | 82 |
| oma396982 | 0.0% | 0.00 | 4 |
| yyz04 | 0.0% | 0.00 | 4 |
| yyz06 | 0.0% | 0.00 | 1 |
| zrh02 | 0.0% | 0.00 | 33 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 24 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **100.0%** | 34 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **85.9%** | 455 | [JINX](https://www.peeringdb.com/search?q=JINX) (85.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **85.5%** | 1,080 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (58.7%), [JINX](https://www.peeringdb.com/search?q=JINX) (26.8%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **83.3%** | 420 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (55.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (28.3%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **71.4%** | 385 | [JINX](https://www.peeringdb.com/search?q=JINX) (39.7%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (31.2%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.3%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 5.2% | 173 | [JINX](https://www.peeringdb.com/search?q=JINX) (4.0%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (1.2%) |
| [AS21859](https://asrank.caida.org/asns/21859) | Zenlayer Inc | 2.7% | 37 | [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) (2.7%) |
| [AS63023](https://asrank.caida.org/asns/63023) | GTHost | 0.0% | 35 | -- |
| [AS63949](https://asrank.caida.org/asns/63949) | Linode, LLC | 0.0% | 5 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,009 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 991 | ZA | jnb01 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 3 | GB | jnb02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | mpm02 |
| [AMS-IX](https://www.peeringdb.com/search?q=AMS-IX) | 1 | NL | ams15830 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1 | ZA | cpt01 |

### June 2026

A crossing rate this high ($f_{\text{IXP}} = 1,918 / 2,628 = 73.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 73.0% of tests cross at least one IXP (1,918 / 2,628)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 88.4% | 0.88 | 2,164 |
| jnb02 | 0.0% | 0.00 | 372 |
| mpm02 | 4.3% | 0.04 | 92 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **100.0%** | 20 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS329078](https://asrank.caida.org/asns/329078) | Abari Communications | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **86.3%** | 270 | [JINX](https://www.peeringdb.com/search?q=JINX) (86.3%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **81.8%** | 1,135 | [JINX](https://www.peeringdb.com/search?q=JINX) (73.6%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (8.2%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **80.7%** | 498 | [JINX](https://www.peeringdb.com/search?q=JINX) (79.9%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.8%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **79.7%** | 355 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (56.3%), [JINX](https://www.peeringdb.com/search?q=JINX) (23.4%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 14.9% | 343 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (14.9%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | 0.0% | 6 | -- |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [JINX](https://www.peeringdb.com/search?q=JINX) | 1,569 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 345 | ZA | jnb01 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 4 | DE | mpm02 |

### July 2026

A crossing rate this high ($f_{\text{IXP}} = 1,768 / 2,210 = 80.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 80.0% of tests cross at least one IXP (1,768 / 2,210)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 95.1% | 0.95 | 1,821 |
| jnb02 | 0.0% | 0.00 | 13 |
| jnb03 | 0.3% | 0.00 | 310 |
| mpm02 | 53.0% | 0.53 | 66 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **85.3%** | 354 | [JINX](https://www.peeringdb.com/search?q=JINX) (54.0%), [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) (18.9%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.5%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.7%), [TorIX](https://www.peeringdb.com/search?q=TorIX) (0.3%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **83.8%** | 1,103 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (60.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (23.3%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **82.9%** | 240 | [JINX](https://www.peeringdb.com/search?q=JINX) (82.5%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (0.4%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **81.8%** | 336 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (47.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (33.9%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **78.8%** | 52 | [JINX](https://www.peeringdb.com/search?q=JINX) (78.8%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 21.0% | 124 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (10.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (10.5%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 880 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 814 | ZA | jnb01 |
| [NAPAfrica IX Johannesburg: Peering](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg%3A%20Peering) | 67 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 6 | DE | mpm02 |
| [TorIX](https://www.peeringdb.com/search?q=TorIX) | 1 | CA | jnb03 |

### August 2026

A crossing rate this high ($f_{\text{IXP}} = 2,559 / 2,925 = 87.5\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 87.5% of tests cross at least one IXP (2,559 / 2,925)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 1 |
| jnb01 | 100.0% | 1.00 | 2,465 |
| jnb03 | 0.6% | 0.01 | 362 |
| mpm02 | 94.8% | 0.95 | 97 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 9 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS327750](https://asrank.caida.org/asns/327750) | Jenny Internet cc | **100.0%** | 1 | [JINX](https://www.peeringdb.com/search?q=JINX) (100.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **91.7%** | 278 | [JINX](https://www.peeringdb.com/search?q=JINX) (47.1%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (44.6%) |
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **90.0%** | 20 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.0%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **88.8%** | 260 | [JINX](https://www.peeringdb.com/search?q=JINX) (45.0%), [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (42.7%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.8%), [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) (0.4%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **88.3%** | 1,176 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (78.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (9.4%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **85.5%** | 62 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (43.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (41.9%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **85.4%** | 650 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.9%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.5%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **85.1%** | 469 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (48.6%), [JINX](https://www.peeringdb.com/search?q=JINX) (35.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.1%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,997 | ZA | jnb01, mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 554 | ZA | jnb01, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 5 | DE | mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 2 | GB | jnb03 |
| [NAPAfrica IX Cape Town](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Cape%20Town) | 1 | ZA | cpt01 |

### September 2026

A crossing rate this high ($f_{\text{IXP}} = 2,313 / 2,968 = 77.9\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 77.9% of tests cross at least one IXP (2,313 / 2,968)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 88.9% | 0.89 | 2,501 |
| jnb03 | 0.5% | 0.01 | 366 |
| mpm02 | 86.1% | 0.86 | 101 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37051](https://asrank.caida.org/asns/37051) | Government of Botswana | **100.0%** | 13 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 7 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS329078](https://asrank.caida.org/asns/329078) | Abari Communications | **100.0%** | 3 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **91.4%** | 58 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (91.4%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **89.7%** | 331 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (88.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (1.2%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.3%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **88.6%** | 501 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.4%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (1.2%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **86.4%** | 1,215 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.4%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **86.0%** | 250 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.0%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **85.7%** | 21 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (85.7%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 37.4% | 569 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (37.4%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,302 | ZA | jnb01, jnb03, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 6 | DE | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 4 | ZA | mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 1 | GB | jnb03 |

### October 2026

A crossing rate this high ($f_{\text{IXP}} = 1,931 / 2,757 = 70.0\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 70.0% of tests cross at least one IXP (1,931 / 2,757)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| jnb01 | 80.1% | 0.80 | 2,312 |
| jnb03 | 0.9% | 0.01 | 344 |
| mpm02 | 76.2% | 0.76 | 101 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **100.0%** | 16 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.5%), [JINX](https://www.peeringdb.com/search?q=JINX) (12.5%) |
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 27 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS329078](https://asrank.caida.org/asns/329078) | Abari Communications | **100.0%** | 1 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **92.5%** | 212 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (92.5%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **86.9%** | 335 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.0%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.9%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **86.8%** | 1,129 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.8%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **86.3%** | 401 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (2.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **80.0%** | 55 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (80.0%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | 5.2% | 581 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (5.2%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 1,918 | ZA | jnb01, jnb03, mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 8 | DE | mpm02 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 5 | ZA | mpm02 |

### November 2026

A crossing rate this high ($f_{\text{IXP}} = 2,360 / 2,677 = 88.2\%$) means the vast majority of school traffic passes through at least one Internet Exchange. That is consistent with an active peering fabric being used, though where those exchanges physically are matters as much as how often they are touched — check the IXP table below and the detour ratio before reading this as evidence of *local* interconnection.

**Overall:** 88.2% of tests cross at least one IXP (2,360 / 2,677)

| Server | IXP Rate | Avg IXPs | n |
|---|---|---|---|
| cpt01 | 100.0% | 1.00 | 61 |
| jnb01 | 100.0% | 1.00 | 2,265 |
| jnb03 | 1.3% | 0.01 | 316 |
| mpm02 | 85.7% | 0.86 | 35 |

| ASN | Organization | IXP Rate | n | IXPs Crossed (% of tests) |
|---|---|---|---|---|
| [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | **100.0%** | 42 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS329078](https://asrank.caida.org/asns/329078) | Abari Communications | **100.0%** | 2 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (100.0%) |
| [AS328459](https://asrank.caida.org/asns/328459) | VBN Services | **97.4%** | 38 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (97.4%) |
| [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | **91.7%** | 24 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (91.7%) |
| [AS14593](https://asrank.caida.org/asns/14593) | Space Exploration Technologies Cor. | **90.7%** | 463 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (90.3%), [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) (0.4%) |
| [AS14988](https://asrank.caida.org/asns/14988) | Botswana Telecommunications Corpor. | **88.0%** | 366 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (84.7%), [CINX](https://www.peeringdb.com/search?q=CINX) (2.2%), [JINX](https://www.peeringdb.com/search?q=JINX) (0.5%), [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) (0.5%) |
| [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS (Proprieta. | **87.4%** | 254 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.4%) |
| [AS36963](https://asrank.caida.org/asns/36963) | Orange Botswana (PTY) Ltd | **87.3%** | 542 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (87.3%) |
| [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | **86.7%** | 946 | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) (86.7%) |

| IXP | Hops | Countries | Servers |
|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,346 | ZA | cpt01, jnb01, jnb03, mpm02 |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 8 | ZA | cpt01 |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2 | ZA | mpm02 |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | DE | mpm02 |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 2 | GB | jnb03 |

---

## Transit Country Dependency

A transit country carries the traffic but is neither origin nor destination. Two views, both reported because they answer different questions: **IP geolocation** is where the hop physically sits, **AS registration** is where its operator is incorporated. A large gap between them is itself informative. More transit countries means more exposure to foreign outages and to more legal jurisdictions.

### January 2025

By IP geolocation, **ZA** is the most common transit country (2.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.3% | 91 |
| DE | 1.5% | 60 |
| US | 1.3% | 54 |
| FR | 1.3% | 54 |
| ES | 0.0% | 2 |
| KE | 0.0% | 2 |
| UK | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 24.2% | 977 |
| GB | 2.8% | 113 |
| ZA | 2.3% | 91 |
| US | 1.7% | 67 |
| EU | 0.1% | 3 |
| IT | 0.0% | 1 |

### February 2025

By IP geolocation, **ZA** is the most common transit country (2.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.9% | 399 |
| KE | 2.5% | 341 |
| ES | 0.1% | 11 |
| US | 0.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 17.9% | 2,455 |
| GB | 3.2% | 436 |
| ZA | 2.9% | 399 |
| US | 2.7% | 367 |
| EU | 0.1% | 7 |
| ES | 0.0% | 6 |

### March 2025

By IP geolocation, **ZA** is the most common transit country (2.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.3% | 449 |
| KE | 1.1% | 210 |
| DE | 0.4% | 84 |
| ZW | 0.2% | 43 |
| US | 0.1% | 13 |
| NL | 0.0% | 4 |
| ES | 0.0% | 4 |
| GB | 0.0% | 4 |
| FR | 0.0% | 4 |
| AT | 0.0% | 4 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MU | 3.3% | 631 |
| ZA | 2.3% | 449 |
| GB | 1.9% | 369 |
| US | 1.6% | 303 |
| FR | 0.2% | 45 |
| EU | 0.2% | 39 |
| SE | 0.0% | 4 |

### April 2025

By IP geolocation, **ZA** is the most common transit country (1.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 1.7% | 189 |
| ZW | 0.8% | 86 |
| GB | 0.3% | 36 |
| DE | 0.0% | 3 |
| NL | 0.0% | 1 |
| CA | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 3.2% | 347 |
| MU | 2.6% | 277 |
| GB | 2.1% | 232 |
| ZA | 1.8% | 194 |
| DE | 0.4% | 38 |
| NL | 0.3% | 35 |
| EU | 0.0% | 3 |

### May 2025

By IP geolocation, **ZA** is the most common transit country (1.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 1.6% | 263 |
| ZW | 1.3% | 202 |
| GB | 0.3% | 46 |
| FI | 0.1% | 15 |
| SE | 0.1% | 13 |
| NL | 0.1% | 13 |
| DE | 0.0% | 5 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 16.9% | 2,714 |
| MU | 4.0% | 650 |
| GB | 3.7% | 590 |
| ZA | 1.6% | 264 |
| EU | 0.5% | 73 |
| DE | 0.3% | 51 |
| IT | 0.2% | 38 |
| NL | 0.1% | 11 |

### June 2025

By IP geolocation, **ZA** is the most common transit country (2.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.3% | 386 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 15.8% | 2,616 |
| MU | 2.4% | 399 |
| ZA | 2.3% | 386 |
| GB | 0.8% | 128 |

### July 2025

By IP geolocation, **ZA** is the most common transit country (2.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.8% | 363 |
| MU | 0.0% | 3 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 17.5% | 2,266 |
| ZA | 2.8% | 363 |
| MU | 2.4% | 308 |
| GB | 0.5% | 61 |

### August 2025

By IP geolocation, **ZA** is the most common transit country (2.6% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 2.6% | 189 |
| RO | 0.1% | 4 |
| GB | 0.0% | 3 |
| KE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 16.2% | 1,180 |
| ZA | 2.6% | 189 |
| MU | 2.1% | 150 |
| GB | 0.3% | 25 |
| RO | 0.0% | 3 |
| DE | 0.0% | 3 |
| SE | 0.0% | 1 |
| EU | 0.0% | 1 |

### September 2025

By IP geolocation, **ZA** is the most common transit country (1.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 1.9% | 71 |
| ZW | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 11.9% | 454 |
| MU | 2.1% | 79 |
| GB | 1.9% | 73 |
| ZA | 1.9% | 71 |
| NL | 0.0% | 1 |
| MW | 0.0% | 1 |

### October 2025

By IP geolocation, **ZA** is the most common transit country (1.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 1.8% | 89 |
| ZW | 0.2% | 11 |
| NL | 0.0% | 2 |
| DE | 0.0% | 2 |
| GB | 0.0% | 2 |
| NA | 0.0% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 14.1% | 693 |
| GB | 3.3% | 160 |
| MU | 3.1% | 152 |
| ZA | 1.8% | 89 |
| SE | 0.3% | 17 |
| MW | 0.0% | 2 |
| NL | 0.0% | 1 |

### November 2025

By IP geolocation, **US** is the most common transit country (3.7% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 3.7% | 150 |
| ZA | 2.6% | 106 |
| NA | 0.0% | 1 |
| DE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 20.1% | 827 |
| MU | 5.0% | 205 |
| ZA | 2.6% | 106 |
| MW | 0.8% | 32 |
| GB | 0.7% | 27 |

### December 2025

By IP geolocation, **US** is the most common transit country (5.1% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 5.1% | 112 |
| ZA | 1.4% | 31 |
| DE | 0.0% | 1 |
| FR | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 23.8% | 522 |
| MU | 2.9% | 63 |
| GB | 1.5% | 34 |
| ZA | 1.4% | 31 |
| ZZ | 1.0% | 21 |
| MW | 0.3% | 6 |

### January 2026

By IP geolocation, **US** is the most common transit country (6.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 6.5% | 196 |
| ZA | 2.6% | 80 |
| DE | 0.3% | 10 |
| FR | 0.3% | 10 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 25.2% | 764 |
| MU | 5.9% | 180 |
| GB | 3.7% | 112 |
| ZA | 2.6% | 80 |
| ZZ | 2.5% | 77 |
| DE | 0.0% | 1 |

### February 2026

By IP geolocation, **US** is the most common transit country (11.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 11.9% | 526 |
| ZA | 2.6% | 115 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 25.4% | 1,123 |
| MU | 7.1% | 314 |
| ZZ | 5.0% | 223 |
| ZA | 2.6% | 115 |
| GB | 1.3% | 56 |
| MW | 0.3% | 13 |

### March 2026

By IP geolocation, **US** is the most common transit country (14.8% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 14.8% | 625 |
| ZA | 0.5% | 20 |
| GB | 0.1% | 4 |
| UZ | 0.0% | 2 |
| NL | 0.0% | 1 |
| DE | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 25.0% | 1,056 |
| MU | 5.7% | 240 |
| MW | 3.2% | 135 |
| GB | 1.6% | 68 |
| ZA | 0.5% | 20 |
| RU | 0.0% | 2 |
| UZ | 0.0% | 2 |

### April 2026

By IP geolocation, **US** is the most common transit country (12.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 12.9% | 328 |
| ZA | 0.7% | 19 |
| UZ | 0.0% | 1 |
| DE | 0.0% | 1 |
| PT | 0.0% | 1 |
| FR | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 18.9% | 482 |
| MU | 4.3% | 109 |
| MW | 0.8% | 21 |
| ZA | 0.7% | 19 |
| GB | 0.2% | 6 |
| RU | 0.0% | 1 |
| UZ | 0.0% | 1 |

### May 2026

By IP geolocation, **US** is the most common transit country (13.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 13.0% | 345 |
| ZA | 3.1% | 81 |
| DE | 1.5% | 41 |
| GB | 1.2% | 31 |
| FR | 0.2% | 6 |
| PT | 0.2% | 5 |
| NL | 0.2% | 4 |
| AT | 0.1% | 2 |
| CH | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 29.4% | 778 |
| MW | 22.2% | 587 |
| MU | 5.3% | 140 |
| ZA | 2.9% | 77 |
| GB | 0.6% | 17 |
| SE | 0.2% | 6 |
| EU | 0.2% | 5 |
| NL | 0.2% | 4 |
| SG | 0.2% | 4 |
| IT | 0.1% | 3 |

### June 2026

By IP geolocation, **US** is the most common transit country (14.5% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 14.5% | 382 |
| ZA | 3.4% | 90 |
| PT | 0.5% | 12 |
| DE | 0.4% | 11 |
| FR | 0.3% | 8 |
| NA | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 29.8% | 782 |
| MU | 8.3% | 218 |
| MW | 3.1% | 82 |
| ZA | 3.1% | 81 |
| GB | 1.0% | 25 |
| EU | 0.2% | 4 |
| DE | 0.1% | 3 |

### July 2026

By IP geolocation, **US** is the most common transit country (11.9% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 11.9% | 262 |
| ZA | 2.9% | 65 |
| KE | 2.1% | 46 |
| DE | 0.3% | 6 |
| FR | 0.3% | 6 |
| PT | 0.2% | 5 |
| CA | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 28.0% | 619 |
| MW | 26.4% | 584 |
| MU | 13.1% | 290 |
| ZA | 2.9% | 65 |
| GB | 0.4% | 9 |
| DE | 0.0% | 1 |

### August 2026

By IP geolocation, **ZA** is the most common transit country (3.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 3.3% | 97 |
| PT | 0.2% | 7 |
| DE | 0.2% | 5 |
| FR | 0.2% | 5 |
| ES | 0.1% | 4 |
| GB | 0.1% | 2 |
| US | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| MW | 29.6% | 867 |
| US | 25.8% | 756 |
| MU | 12.3% | 361 |
| ZA | 3.3% | 97 |
| ZZ | 0.8% | 23 |
| GB | 0.2% | 7 |

### September 2026

By IP geolocation, **US** is the most common transit country (5.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 5.0% | 148 |
| ZA | 3.4% | 101 |
| SG | 0.6% | 17 |
| DE | 0.2% | 6 |
| GB | 0.1% | 3 |
| ES | 0.1% | 3 |
| PT | 0.1% | 3 |
| FR | 0.1% | 2 |
| NL | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 27.0% | 800 |
| MU | 25.8% | 765 |
| MW | 15.4% | 456 |
| GB | 9.4% | 280 |
| ZZ | 3.8% | 113 |
| ZA | 3.4% | 101 |

### October 2026

By IP geolocation, **US** is the most common transit country (12.0% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 12.0% | 332 |
| ZA | 3.6% | 99 |
| IT | 0.9% | 26 |
| DE | 0.3% | 8 |
| PT | 0.2% | 5 |
| FR | 0.2% | 5 |
| ES | 0.1% | 2 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 25.0% | 688 |
| GB | 16.0% | 441 |
| MU | 12.7% | 351 |
| ZA | 3.6% | 99 |

### November 2026

By IP geolocation, **ZA** is the most common transit country (1.3% of international tests), but no single country dominates. Traffic is distributed across multiple transit nations.

**By IP Geolocation:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| ZA | 1.3% | 35 |
| ES | 0.1% | 2 |
| DE | 0.1% | 2 |
| PT | 0.1% | 2 |
| FR | 0.1% | 2 |
| GB | 0.1% | 2 |
| NA | 0.0% | 1 |

**By AS Registration Country:**

| Transit Country | % of Intl Tests | n |
|---|---|---|
| US | 27.3% | 730 |
| MU | 22.4% | 600 |
| GB | 3.4% | 90 |
| ZA | 1.3% | 35 |

---

## Country Traversal Graph

The transit tables answer *which* countries carry the traffic; this answers *in what order*. A country on many paths may not be a dependency in its own right — if it is only reachable through one neighbour, that neighbour is the real chokepoint.

**Entry structure** is the table to read. **Gated** means a country is entered from one foreign predecessor on ≥80% of paths, so removing that predecessor removes the route; entry straight from BW is marked *first hop* and carries no such meaning. *Always via* lists countries preceding it on every path without exception.

### January 2025

4,032 of 4,032 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 94.7% | 3,817 |
| `BW -> ZA -> MZ` | 2.3% | 91 |
| `BW -> ES` | 1.4% | 57 |
| `BW -> DE -> FR -> US -> ZA` | 1.3% | 54 |
| `BW -> DE -> ZA` | 0.1% | 6 |
| `BW -> ES -> FR` | 0.0% | 2 |
| `BW -> KE -> ZA` | 0.0% | 2 |
| `BW -> GB` | 0.0% | 1 |
| `BW -> UK -> GB` | 0.0% | 1 |
| `BW -> FR` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 96.9% | 3,908 |
| ZA → MZ | 2.3% | 91 |
| BW → DE | 1.5% | 60 |
| BW → ES | 1.5% | 59 |
| DE → FR | 1.3% | 54 |
| FR → US | 1.3% | 54 |
| US → ZA | 1.3% | 54 |
| DE → ZA | 0.1% | 6 |
| ES → FR | 0.0% | 2 |
| BW → KE | 0.0% | 2 |
| KE → ZA | 0.0% | 2 |
| BW → GB | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,970 | 4 | BW (98%) *(first hop)* | -- |
| MZ | 91 | 1 | ZA (100%) **gated** | ZA |
| DE | 60 | 1 | BW (100%) *(first hop)* | -- |
| ES | 59 | 1 | BW (100%) *(first hop)* | -- |
| FR | 57 | 3 | DE (95%) **gated** | -- |
| US | 54 | 1 | FR (100%) **gated** | DE, FR |
| GB | 2 | 2 | BW (50%) *(first hop)* | -- |
| KE | 2 | 1 | BW (100%) *(first hop)* | -- |
| UK | 1 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (100%), **FR** behind **DE** (95%), **US** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2025

13,701 of 13,701 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 92.9% | 12,732 |
| `BW -> ZA -> MZ` | 2.9% | 399 |
| `BW -> KE -> ZA` | 2.5% | 338 |
| `BW -> ES` | 1.5% | 203 |
| `BW -> FR` | 0.1% | 12 |
| `BW -> ES -> FR` | 0.1% | 11 |
| `BW -> DE` | 0.0% | 3 |
| `BW -> US -> KE -> ZA` | 0.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 95.8% | 13,131 |
| ZA → MZ | 2.9% | 399 |
| KE → ZA | 2.5% | 341 |
| BW → KE | 2.5% | 338 |
| BW → ES | 1.6% | 214 |
| BW → FR | 0.1% | 12 |
| ES → FR | 0.1% | 11 |
| BW → DE | 0.0% | 3 |
| BW → US | 0.0% | 3 |
| US → KE | 0.0% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 13,472 | 2 | BW (97%) *(first hop)* | -- |
| MZ | 399 | 1 | ZA (100%) **gated** | ZA |
| KE | 341 | 2 | BW (99%) *(first hop)* | -- |
| ES | 214 | 1 | BW (100%) *(first hop)* | -- |
| FR | 23 | 2 | BW (52%) *(first hop)* | -- |
| DE | 3 | 1 | BW (100%) *(first hop)* | -- |
| US | 3 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### March 2025

19,116 of 19,116 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 94.9% | 18,150 |
| `BW -> ZA -> MZ` | 2.3% | 449 |
| `BW -> KE -> ZA` | 1.1% | 201 |
| `BW -> MZ` | 0.6% | 123 |
| `BW -> DE -> US` | 0.3% | 63 |
| `BW -> NL` | 0.2% | 45 |
| `BW -> ZW -> ZA` | 0.2% | 43 |
| `BW -> DE -> QA` | 0.1% | 17 |
| `BW -> PL` | 0.1% | 12 |
| `BW -> US -> KE -> ZA` | 0.0% | 9 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 97.3% | 18,599 |
| ZA → MZ | 2.3% | 449 |
| KE → ZA | 1.1% | 210 |
| BW → KE | 1.1% | 201 |
| BW → MZ | 0.6% | 123 |
| BW → DE | 0.4% | 80 |
| DE → US | 0.3% | 63 |
| BW → NL | 0.2% | 45 |
| BW → ZW | 0.2% | 43 |
| ZW → ZA | 0.2% | 43 |
| DE → QA | 0.1% | 17 |
| BW → PL | 0.1% | 12 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 18,856 | 4 | BW (99%) *(first hop)* | -- |
| MZ | 572 | 2 | ZA (78%) | -- |
| KE | 210 | 2 | BW (96%) *(first hop)* | -- |
| DE | 84 | 2 | BW (95%) *(first hop)* | -- |
| US | 76 | 3 | DE (83%) **gated** | -- |
| NL | 49 | 2 | BW (92%) *(first hop)* | -- |
| ZW | 43 | 1 | BW (100%) *(first hop)* | -- |
| QA | 17 | 1 | DE (100%) **gated** | DE |
| PL | 12 | 1 | BW (100%) *(first hop)* | -- |
| FR | 4 | 1 | BW (100%) *(first hop)* | -- |
| AT | 4 | 1 | FR (100%) **gated** | FR |
| GB | 4 | 1 | DE (100%) **gated** | AT, DE, FR |

Gated relationships found: **US** behind **DE** (83%), **QA** behind **DE** (100%), **AT** behind **FR** (100%), **GB** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2025

10,805 of 10,805 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 95.0% | 10,266 |
| `BW -> ZA -> MZ` | 1.7% | 189 |
| `BW -> IN` | 1.1% | 116 |
| `BW -> MZ` | 1.0% | 107 |
| `BW -> ZW -> ZA` | 0.8% | 86 |
| `BW -> GB -> IE` | 0.3% | 35 |
| `BW -> GB` | 0.0% | 3 |
| `BW -> DE -> NL -> GB -> CA -> US` | 0.0% | 1 |
| `BW -> DE -> US` | 0.0% | 1 |
| `BW -> DE -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 96.8% | 10,455 |
| ZA → MZ | 1.7% | 189 |
| BW → IN | 1.1% | 116 |
| BW → MZ | 1.0% | 107 |
| BW → ZW | 0.8% | 86 |
| ZW → ZA | 0.8% | 86 |
| BW → GB | 0.4% | 38 |
| GB → IE | 0.3% | 35 |
| BW → DE | 0.0% | 3 |
| DE → NL | 0.0% | 1 |
| NL → GB | 0.0% | 1 |
| GB → CA | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 10,541 | 2 | BW (99%) *(first hop)* | -- |
| MZ | 297 | 3 | ZA (64%) | -- |
| IN | 116 | 1 | BW (100%) *(first hop)* | -- |
| ZW | 86 | 1 | BW (100%) *(first hop)* | -- |
| GB | 39 | 2 | BW (97%) *(first hop)* | -- |
| IE | 35 | 1 | GB (100%) **gated** | GB |
| DE | 3 | 1 | BW (100%) *(first hop)* | -- |
| US | 2 | 2 | CA (50%) | DE |
| NL | 1 | 1 | DE (100%) **gated** | DE |
| CA | 1 | 1 | GB (100%) **gated** | DE, GB, NL |

Gated relationships found: **IE** behind **GB** (100%), **NL** behind **DE** (100%), **CA** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2025

16,106 of 16,106 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 94.7% | 15,257 |
| `BW -> ZA -> MZ` | 1.6% | 263 |
| `BW -> MZ` | 1.4% | 220 |
| `BW -> ZW -> ZA` | 1.3% | 202 |
| `BW -> GB` | 0.6% | 98 |
| `BW -> GB -> IE` | 0.3% | 46 |
| `BW -> FI -> SE -> NL -> DE` | 0.1% | 13 |
| `BW -> DE -> US` | 0.0% | 5 |
| `BW -> FI -> DE` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 96.4% | 15,520 |
| ZA → MZ | 1.6% | 263 |
| BW → MZ | 1.4% | 220 |
| BW → ZW | 1.3% | 202 |
| ZW → ZA | 1.3% | 202 |
| BW → GB | 0.9% | 144 |
| GB → IE | 0.3% | 46 |
| BW → FI | 0.1% | 15 |
| FI → SE | 0.1% | 13 |
| SE → NL | 0.1% | 13 |
| NL → DE | 0.1% | 13 |
| BW → DE | 0.0% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 15,722 | 2 | BW (99%) *(first hop)* | -- |
| MZ | 483 | 2 | ZA (54%) | -- |
| ZW | 202 | 1 | BW (100%) *(first hop)* | -- |
| GB | 144 | 1 | BW (100%) *(first hop)* | -- |
| IE | 46 | 1 | GB (100%) **gated** | GB |
| DE | 20 | 3 | NL (65%) | -- |
| FI | 15 | 1 | BW (100%) *(first hop)* | -- |
| SE | 13 | 1 | FI (100%) **gated** | FI |
| NL | 13 | 1 | SE (100%) **gated** | FI, SE |
| US | 5 | 1 | DE (100%) **gated** | DE |

Gated relationships found: **IE** behind **GB** (100%), **SE** behind **FI** (100%), **NL** behind **SE** (100%), **US** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2025

16,536 of 16,536 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 97.6% | 16,147 |
| `BW -> ZA -> MZ` | 2.3% | 386 |
| `BW -> MZ` | 0.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 100.0% | 16,533 |
| ZA → MZ | 2.3% | 386 |
| BW → MZ | 0.0% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 16,533 | 1 | BW (100%) *(first hop)* | -- |
| MZ | 389 | 2 | ZA (99%) **gated** | -- |

Gated relationships found: **MZ** behind **ZA** (99%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2025

12,939 of 12,939 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 97.0% | 12,545 |
| `BW -> ZA -> MZ` | 2.8% | 360 |
| `BW -> MZ` | 0.2% | 31 |
| `BW -> MU -> ZA -> MZ` | 0.0% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 99.7% | 12,905 |
| ZA → MZ | 2.8% | 363 |
| BW → MZ | 0.2% | 31 |
| BW → MU | 0.0% | 3 |
| MU → ZA | 0.0% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 12,908 | 2 | BW (100%) *(first hop)* | -- |
| MZ | 394 | 2 | ZA (92%) **gated** | -- |
| MU | 3 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (92%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2025

7,263 of 7,263 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 96.6% | 7,014 |
| `BW -> ZA -> MZ` | 2.6% | 189 |
| `BW -> MZ` | 0.7% | 52 |
| `BW -> RO -> GB -> IE` | 0.0% | 3 |
| `BW -> ES` | 0.0% | 3 |
| `BW -> KE -> ZA` | 0.0% | 1 |
| `BW -> RO -> GB` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 99.2% | 7,203 |
| ZA → MZ | 2.6% | 189 |
| BW → MZ | 0.7% | 52 |
| BW → RO | 0.1% | 4 |
| RO → GB | 0.1% | 4 |
| GB → IE | 0.0% | 3 |
| BW → ES | 0.0% | 3 |
| BW → KE | 0.0% | 1 |
| KE → ZA | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 7,204 | 2 | BW (100%) *(first hop)* | -- |
| MZ | 241 | 2 | ZA (78%) | -- |
| RO | 4 | 1 | BW (100%) *(first hop)* | -- |
| GB | 4 | 1 | RO (100%) **gated** | RO |
| IE | 3 | 1 | GB (100%) **gated** | GB, RO |
| ES | 3 | 1 | BW (100%) *(first hop)* | -- |
| KE | 1 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **GB** behind **RO** (100%), **IE** behind **GB** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2025

3,822 of 3,822 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 96.8% | 3,699 |
| `BW -> ZA -> MZ` | 1.9% | 71 |
| `BW -> MZ` | 1.3% | 49 |
| `BW -> US` | 0.1% | 2 |
| `BW -> ZW -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 98.6% | 3,770 |
| ZA → MZ | 1.9% | 71 |
| BW → MZ | 1.3% | 49 |
| BW → US | 0.1% | 2 |
| BW → ZW | 0.0% | 1 |
| ZW → ZA | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 3,771 | 2 | BW (100%) *(first hop)* | -- |
| MZ | 120 | 2 | ZA (59%) | -- |
| US | 2 | 1 | BW (100%) *(first hop)* | -- |
| ZW | 1 | 1 | BW (100%) *(first hop)* | -- |


### October 2025

4,914 of 4,914 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 95.7% | 4,703 |
| `BW -> ZA -> MZ` | 1.8% | 87 |
| `BW -> MZ` | 1.4% | 67 |
| `BW -> US` | 0.8% | 40 |
| `BW -> ZW -> ZA` | 0.2% | 11 |
| `BW -> DE -> NL -> GB -> US` | 0.0% | 2 |
| `BW -> NA -> ZA -> MZ` | 0.0% | 2 |
| `BW -> BE` | 0.0% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 97.5% | 4,790 |
| ZA → MZ | 1.8% | 89 |
| BW → MZ | 1.4% | 67 |
| BW → US | 0.8% | 40 |
| BW → ZW | 0.2% | 11 |
| ZW → ZA | 0.2% | 11 |
| BW → DE | 0.0% | 2 |
| DE → NL | 0.0% | 2 |
| NL → GB | 0.0% | 2 |
| GB → US | 0.0% | 2 |
| BW → NA | 0.0% | 2 |
| NA → ZA | 0.0% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,803 | 3 | BW (100%) *(first hop)* | -- |
| MZ | 156 | 2 | ZA (57%) | -- |
| US | 42 | 2 | BW (95%) *(first hop)* | -- |
| ZW | 11 | 1 | BW (100%) *(first hop)* | -- |
| DE | 2 | 1 | BW (100%) *(first hop)* | -- |
| NL | 2 | 1 | DE (100%) **gated** | DE |
| GB | 2 | 1 | NL (100%) **gated** | DE, NL |
| NA | 2 | 1 | BW (100%) *(first hop)* | -- |
| BE | 2 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **NL** behind **DE** (100%), **GB** behind **NL** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2025

4,108 of 4,108 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 92.4% | 3,796 |
| `BW -> US -> ZA` | 3.7% | 150 |
| `BW -> ZA -> MZ` | 2.6% | 105 |
| `BW -> MZ` | 1.3% | 55 |
| `BW -> NA -> ZA` | 0.0% | 1 |
| `BW -> DE -> ZA -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 95.0% | 3,901 |
| BW → US | 3.7% | 150 |
| US → ZA | 3.7% | 150 |
| ZA → MZ | 2.6% | 106 |
| BW → MZ | 1.3% | 55 |
| BW → NA | 0.0% | 1 |
| NA → ZA | 0.0% | 1 |
| BW → DE | 0.0% | 1 |
| DE → ZA | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,053 | 4 | BW (96%) *(first hop)* | -- |
| MZ | 161 | 2 | ZA (66%) | -- |
| US | 150 | 1 | BW (100%) *(first hop)* | -- |
| NA | 1 | 1 | BW (100%) *(first hop)* | -- |
| DE | 1 | 1 | BW (100%) *(first hop)* | -- |


### December 2025

2,196 of 2,196 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 92.9% | 2,040 |
| `BW -> US -> ZA` | 5.1% | 111 |
| `BW -> ZA -> MZ` | 1.4% | 30 |
| `BW -> MZ` | 0.6% | 14 |
| `BW -> US -> ZA -> FR -> DE -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 94.3% | 2,070 |
| BW → US | 5.1% | 112 |
| US → ZA | 5.1% | 112 |
| ZA → MZ | 1.4% | 30 |
| BW → MZ | 0.6% | 14 |
| ZA → FR | 0.0% | 1 |
| FR → DE | 0.0% | 1 |
| DE → MZ | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,182 | 2 | BW (95%) *(first hop)* | -- |
| US | 112 | 1 | BW (100%) *(first hop)* | -- |
| MZ | 45 | 3 | ZA (67%) | -- |
| FR | 1 | 1 | ZA (100%) **gated** | US, ZA |
| DE | 1 | 1 | FR (100%) **gated** | FR, US, ZA |

Gated relationships found: **FR** behind **ZA** (100%), **DE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### January 2026

3,036 of 3,036 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 90.0% | 2,731 |
| `BW -> US -> ZA` | 6.2% | 188 |
| `BW -> ZA -> MZ` | 2.3% | 70 |
| `BW -> MZ` | 1.2% | 37 |
| `BW -> US -> ZA -> FR -> DE -> MZ` | 0.2% | 6 |
| `BW -> ZA -> FR -> DE -> MZ` | 0.1% | 2 |
| `BW -> ZA -> FR -> DE -> US -> MZ` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 92.4% | 2,805 |
| BW → US | 6.4% | 194 |
| US → ZA | 6.4% | 194 |
| ZA → MZ | 2.3% | 70 |
| BW → MZ | 1.2% | 37 |
| ZA → FR | 0.3% | 10 |
| FR → DE | 0.3% | 10 |
| DE → MZ | 0.3% | 8 |
| DE → US | 0.1% | 2 |
| US → MZ | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,999 | 2 | BW (94%) *(first hop)* | -- |
| US | 196 | 2 | BW (99%) *(first hop)* | -- |
| MZ | 117 | 4 | ZA (60%) | -- |
| FR | 10 | 1 | ZA (100%) **gated** | ZA |
| DE | 10 | 1 | FR (100%) **gated** | FR, ZA |

Gated relationships found: **FR** behind **ZA** (100%), **DE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### February 2026

4,425 of 4,425 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 84.5% | 3,738 |
| `BW -> US -> ZA` | 11.9% | 526 |
| `BW -> ZA -> MZ` | 2.6% | 115 |
| `BW -> MZ` | 1.0% | 46 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 87.1% | 3,853 |
| BW → US | 11.9% | 526 |
| US → ZA | 11.9% | 526 |
| ZA → MZ | 2.6% | 115 |
| BW → MZ | 1.0% | 46 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,379 | 2 | BW (88%) *(first hop)* | -- |
| US | 526 | 1 | BW (100%) *(first hop)* | -- |
| MZ | 161 | 2 | ZA (71%) | -- |


### March 2026

4,226 of 4,226 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 84.5% | 3,572 |
| `BW -> US -> ZA` | 14.8% | 625 |
| `BW -> ZA -> MZ` | 0.5% | 20 |
| `BW -> MZ` | 0.1% | 3 |
| `BW -> GB -> ZA` | 0.1% | 3 |
| `BW -> UZ -> PK` | 0.0% | 2 |
| `BW -> DE -> NL -> GB -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 85.0% | 3,592 |
| BW → US | 14.8% | 625 |
| US → ZA | 14.8% | 625 |
| ZA → MZ | 0.5% | 20 |
| GB → ZA | 0.1% | 4 |
| BW → MZ | 0.1% | 3 |
| BW → GB | 0.1% | 3 |
| BW → UZ | 0.0% | 2 |
| UZ → PK | 0.0% | 2 |
| BW → DE | 0.0% | 1 |
| DE → NL | 0.0% | 1 |
| NL → GB | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 4,221 | 3 | BW (85%) *(first hop)* | -- |
| US | 625 | 1 | BW (100%) *(first hop)* | -- |
| MZ | 23 | 2 | ZA (87%) **gated** | -- |
| GB | 4 | 2 | BW (75%) *(first hop)* | -- |
| UZ | 2 | 1 | BW (100%) *(first hop)* | -- |
| PK | 2 | 1 | UZ (100%) **gated** | UZ |
| DE | 1 | 1 | BW (100%) *(first hop)* | -- |
| NL | 1 | 1 | DE (100%) **gated** | DE |

Gated relationships found: **MZ** behind **ZA** (87%), **PK** behind **UZ** (100%), **NL** behind **DE** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### April 2026

2,547 of 2,547 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 86.4% | 2,200 |
| `BW -> US -> ZA` | 12.8% | 327 |
| `BW -> ZA -> MZ` | 0.7% | 18 |
| `BW -> UZ -> PK` | 0.0% | 1 |
| `BW -> US -> ZA -> PT -> FR -> DE -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 87.1% | 2,218 |
| BW → US | 12.9% | 328 |
| US → ZA | 12.9% | 328 |
| ZA → MZ | 0.7% | 18 |
| BW → UZ | 0.0% | 1 |
| UZ → PK | 0.0% | 1 |
| ZA → PT | 0.0% | 1 |
| PT → FR | 0.0% | 1 |
| FR → DE | 0.0% | 1 |
| DE → MZ | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,546 | 2 | BW (87%) *(first hop)* | -- |
| US | 328 | 1 | BW (100%) *(first hop)* | -- |
| MZ | 19 | 2 | ZA (95%) **gated** | ZA |
| UZ | 1 | 1 | BW (100%) *(first hop)* | -- |
| PK | 1 | 1 | UZ (100%) **gated** | UZ |
| PT | 1 | 1 | ZA (100%) **gated** | US, ZA |
| FR | 1 | 1 | PT (100%) **gated** | PT, US, ZA |
| DE | 1 | 1 | FR (100%) **gated** | FR, PT, US, ZA |

Gated relationships found: **MZ** behind **ZA** (95%), **PK** behind **UZ** (100%), **PT** behind **ZA** (100%), **FR** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### May 2026

2,648 of 2,648 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 81.3% | 2,153 |
| `BW -> US -> ZA` | 12.6% | 333 |
| `BW -> ZA -> MZ` | 2.8% | 74 |
| `BW -> DE -> CH` | 1.2% | 33 |
| `BW -> GB -> IE` | 0.9% | 24 |
| `BW -> NL` | 0.2% | 5 |
| `BW -> NL -> GB -> US` | 0.2% | 4 |
| `BW -> US -> CA` | 0.2% | 4 |
| `BW -> US -> ZA -> PT -> FR -> DE -> MZ` | 0.2% | 4 |
| `BW -> GB -> ZA` | 0.1% | 3 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 84.1% | 2,227 |
| BW → US | 13.0% | 345 |
| US → ZA | 12.8% | 340 |
| ZA → MZ | 2.8% | 74 |
| BW → DE | 1.3% | 34 |
| DE → CH | 1.2% | 33 |
| BW → GB | 1.1% | 28 |
| GB → IE | 0.9% | 24 |
| BW → NL | 0.3% | 9 |
| DE → MZ | 0.3% | 7 |
| FR → DE | 0.2% | 6 |
| ZA → PT | 0.2% | 5 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,570 | 3 | BW (87%) *(first hop)* | -- |
| US | 349 | 2 | BW (99%) *(first hop)* | -- |
| MZ | 82 | 3 | ZA (90%) **gated** | -- |
| DE | 41 | 3 | BW (83%) *(first hop)* | -- |
| GB | 34 | 3 | BW (82%) *(first hop)* | -- |
| CH | 34 | 2 | DE (97%) **gated** | -- |
| IE | 24 | 1 | GB (100%) **gated** | GB |
| NL | 10 | 2 | BW (90%) *(first hop)* | -- |
| FR | 6 | 2 | PT (67%) | US, ZA |
| CA | 5 | 2 | US (80%) **gated** | -- |
| PT | 5 | 1 | ZA (100%) **gated** | US, ZA |
| AT | 2 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (90%), **CH** behind **DE** (97%), **IE** behind **GB** (100%), **CA** behind **US** (80%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### June 2026

2,628 of 2,628 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 82.4% | 2,165 |
| `BW -> US -> ZA` | 14.1% | 370 |
| `BW -> ZA -> MZ` | 3.0% | 78 |
| `BW -> US -> ZA -> PT -> FR -> DE -> MZ` | 0.2% | 5 |
| `BW -> US -> ZA -> PT -> DE -> MZ` | 0.1% | 3 |
| `BW -> MZ` | 0.1% | 2 |
| `BW -> US -> ZA -> PT -> DE -> FR -> MZ` | 0.0% | 1 |
| `BW -> US -> ZA -> PT -> FR -> MZ` | 0.0% | 1 |
| `BW -> ZA -> US -> PT -> FR -> DE -> MZ` | 0.0% | 1 |
| `BW -> ZA -> US -> PT -> DE -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 85.4% | 2,245 |
| BW → US | 14.5% | 380 |
| US → ZA | 14.5% | 380 |
| ZA → MZ | 3.0% | 78 |
| ZA → PT | 0.4% | 10 |
| DE → MZ | 0.4% | 10 |
| PT → FR | 0.3% | 7 |
| FR → DE | 0.2% | 6 |
| PT → DE | 0.2% | 5 |
| FR → MZ | 0.1% | 2 |
| BW → MZ | 0.1% | 2 |
| ZA → US | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,626 | 3 | BW (85%) *(first hop)* | -- |
| US | 382 | 2 | BW (99%) *(first hop)* | -- |
| MZ | 92 | 4 | ZA (85%) **gated** | -- |
| PT | 12 | 2 | ZA (83%) **gated** | US, ZA |
| DE | 11 | 2 | FR (55%) | PT, US, ZA |
| FR | 8 | 2 | PT (88%) **gated** | PT, US, ZA |
| NA | 1 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (85%), **PT** behind **ZA** (83%), **FR** behind **PT** (88%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### July 2026

2,210 of 2,210 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 85.4% | 1,888 |
| `BW -> US -> ZA` | 9.7% | 214 |
| `BW -> ZA -> MZ` | 2.6% | 57 |
| `BW -> US -> KE -> ZA` | 1.8% | 39 |
| `BW -> US -> ZA -> KE -> PT -> FR -> DE -> MZ` | 0.2% | 4 |
| `BW -> KE -> ZA` | 0.1% | 2 |
| `BW -> US -> ZA -> MZ` | 0.1% | 2 |
| `BW -> US -> CA -> ZA` | 0.0% | 1 |
| `BW -> US -> ZA -> FR -> DE -> MZ` | 0.0% | 1 |
| `BW -> ZA -> US -> KE -> PT -> FR -> DE -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 88.1% | 1,946 |
| BW → US | 11.8% | 261 |
| US → ZA | 10.0% | 221 |
| ZA → MZ | 2.7% | 59 |
| KE → ZA | 1.9% | 41 |
| US → KE | 1.8% | 40 |
| FR → DE | 0.3% | 6 |
| DE → MZ | 0.3% | 6 |
| KE → PT | 0.2% | 5 |
| PT → FR | 0.2% | 5 |
| ZA → KE | 0.2% | 4 |
| BW → KE | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,209 | 4 | BW (88%) *(first hop)* | -- |
| US | 262 | 2 | BW (100%) *(first hop)* | -- |
| MZ | 66 | 3 | ZA (89%) **gated** | -- |
| KE | 46 | 3 | US (87%) **gated** | -- |
| FR | 6 | 2 | PT (83%) **gated** | US, ZA |
| DE | 6 | 1 | FR (100%) **gated** | FR, US, ZA |
| PT | 5 | 1 | KE (100%) **gated** | KE, US, ZA |
| CA | 1 | 1 | US (100%) **gated** | US |

Gated relationships found: **MZ** behind **ZA** (89%), **KE** behind **US** (87%), **FR** behind **PT** (83%), **DE** behind **FR** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### August 2026

2,925 of 2,925 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 96.5% | 2,823 |
| `BW -> ZA -> MZ` | 3.1% | 92 |
| `BW -> ZA -> PT -> ES -> FR -> DE -> MZ` | 0.1% | 4 |
| `BW -> PT -> ZA` | 0.1% | 2 |
| `BW -> GB -> ZA` | 0.1% | 2 |
| `BW -> ZA -> PT -> FR -> DE -> MZ` | 0.0% | 1 |
| `BW -> US -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 99.8% | 2,920 |
| ZA → MZ | 3.1% | 92 |
| ZA → PT | 0.2% | 5 |
| FR → DE | 0.2% | 5 |
| DE → MZ | 0.2% | 5 |
| PT → ES | 0.1% | 4 |
| ES → FR | 0.1% | 4 |
| BW → PT | 0.1% | 2 |
| PT → ZA | 0.1% | 2 |
| BW → GB | 0.1% | 2 |
| GB → ZA | 0.1% | 2 |
| PT → FR | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,925 | 4 | BW (100%) *(first hop)* | -- |
| MZ | 97 | 2 | ZA (95%) **gated** | ZA |
| PT | 7 | 2 | ZA (71%) | -- |
| FR | 5 | 2 | ES (80%) **gated** | PT, ZA |
| DE | 5 | 1 | FR (100%) **gated** | FR, PT, ZA |
| ES | 4 | 1 | PT (100%) **gated** | PT, ZA |
| GB | 2 | 1 | BW (100%) *(first hop)* | -- |
| US | 1 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (95%), **FR** behind **ES** (80%), **DE** behind **FR** (100%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### September 2026

2,968 of 2,968 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 91.5% | 2,717 |
| `BW -> US -> ZA` | 4.4% | 131 |
| `BW -> ZA -> MZ` | 3.2% | 95 |
| `BW -> US -> SG -> ZA` | 0.4% | 11 |
| `BW -> SG -> US -> ZA` | 0.1% | 3 |
| `BW -> ZA -> PT -> ES -> FR -> DE -> MZ` | 0.1% | 2 |
| `BW -> SG -> ZA` | 0.1% | 2 |
| `BW -> US -> GB -> ZA` | 0.0% | 1 |
| `BW -> GB -> NL -> ZA` | 0.0% | 1 |
| `BW -> SG -> ZA -> DE -> MZ` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 94.8% | 2,815 |
| BW → US | 4.9% | 145 |
| US → ZA | 4.6% | 136 |
| ZA → MZ | 3.2% | 95 |
| SG → ZA | 0.5% | 14 |
| US → SG | 0.4% | 11 |
| DE → MZ | 0.2% | 6 |
| BW → SG | 0.2% | 6 |
| ZA → PT | 0.1% | 3 |
| PT → ES | 0.1% | 3 |
| ZA → DE | 0.1% | 3 |
| SG → US | 0.1% | 3 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,968 | 5 | BW (95%) *(first hop)* | -- |
| US | 148 | 2 | BW (98%) *(first hop)* | -- |
| MZ | 101 | 2 | ZA (94%) **gated** | ZA |
| SG | 17 | 2 | US (65%) | -- |
| DE | 6 | 3 | ZA (50%) | ZA |
| GB | 3 | 2 | BW (67%) *(first hop)* | -- |
| PT | 3 | 1 | ZA (100%) **gated** | ZA |
| ES | 3 | 1 | PT (100%) **gated** | PT, ZA |
| FR | 2 | 1 | ES (100%) **gated** | ES, PT, ZA |
| NL | 1 | 1 | GB (100%) **gated** | GB |

Gated relationships found: **MZ** behind **ZA** (94%), **PT** behind **ZA** (100%), **ES** behind **PT** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### October 2026

2,757 of 2,757 international measurements yielded a usable ordered country path.

**No country is unavoidable:** every foreign country here is bypassed by at least some measured route.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 84.6% | 2,332 |
| `BW -> US -> ZA` | 10.8% | 298 |
| `BW -> ZA -> MZ` | 3.3% | 91 |
| `BW -> IT -> US -> ZA` | 0.9% | 26 |
| `BW -> US -> ZA -> DE -> MZ` | 0.1% | 3 |
| `BW -> US -> ZA -> PT -> FR -> DE -> MZ` | 0.1% | 3 |
| `BW -> MZ` | 0.1% | 2 |
| `BW -> US -> ZA -> PT -> ES -> FR -> DE -> MZ` | 0.1% | 2 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 87.9% | 2,423 |
| US → ZA | 12.0% | 332 |
| BW → US | 11.1% | 306 |
| ZA → MZ | 3.3% | 91 |
| BW → IT | 0.9% | 26 |
| IT → US | 0.9% | 26 |
| DE → MZ | 0.3% | 8 |
| ZA → PT | 0.2% | 5 |
| FR → DE | 0.2% | 5 |
| ZA → DE | 0.1% | 3 |
| PT → FR | 0.1% | 3 |
| BW → MZ | 0.1% | 2 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,755 | 2 | BW (88%) *(first hop)* | -- |
| US | 332 | 2 | BW (92%) *(first hop)* | -- |
| MZ | 101 | 3 | ZA (90%) **gated** | -- |
| IT | 26 | 1 | BW (100%) *(first hop)* | -- |
| DE | 8 | 2 | FR (62%) | US, ZA |
| PT | 5 | 1 | ZA (100%) **gated** | US, ZA |
| FR | 5 | 2 | PT (60%) | PT, US, ZA |
| ES | 2 | 1 | PT (100%) **gated** | PT, US, ZA |

Gated relationships found: **MZ** behind **ZA** (90%), **PT** behind **ZA** (100%), **ES** behind **PT** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


### November 2026

2,677 of 2,677 international measurements yielded a usable ordered country path.

**Unavoidable transit:** no measured path avoids **ZA**.

**Most common ordered paths (school → server):**

| Country sequence | % of Intl Paths | n |
|---|---|---|
| `BW -> ZA` | 98.6% | 2,639 |
| `BW -> ZA -> MZ` | 1.2% | 33 |
| `BW -> ZA -> PT -> ES -> FR -> DE -> MZ` | 0.1% | 2 |
| `BW -> GB -> ZA` | 0.1% | 2 |
| `BW -> NA -> ZA` | 0.0% | 1 |

**Country-to-country transitions:**

| Transition | % of Intl Paths | n |
|---|---|---|
| BW → ZA | 99.9% | 2,674 |
| ZA → MZ | 1.2% | 33 |
| ZA → PT | 0.1% | 2 |
| PT → ES | 0.1% | 2 |
| ES → FR | 0.1% | 2 |
| FR → DE | 0.1% | 2 |
| DE → MZ | 0.1% | 2 |
| BW → GB | 0.1% | 2 |
| GB → ZA | 0.1% | 2 |
| BW → NA | 0.0% | 1 |
| NA → ZA | 0.0% | 1 |

**Entry structure — how each country is reached:**

| Country | Paths | Entered from | Main predecessor | Always via |
|---|---|---|---|---|
| ZA | 2,677 | 3 | BW (100%) *(first hop)* | -- |
| MZ | 35 | 2 | ZA (94%) **gated** | ZA |
| PT | 2 | 1 | ZA (100%) **gated** | ZA |
| ES | 2 | 1 | PT (100%) **gated** | PT, ZA |
| FR | 2 | 1 | ES (100%) **gated** | ES, PT, ZA |
| DE | 2 | 1 | FR (100%) **gated** | ES, FR, PT, ZA |
| GB | 2 | 1 | BW (100%) *(first hop)* | -- |
| NA | 1 | 1 | BW (100%) *(first hop)* | -- |

Gated relationships found: **MZ** behind **ZA** (94%), **PT** behind **ZA** (100%), **ES** behind **PT** (100%), **FR** behind **ES** (100%). For these, the predecessor is the dependency that matters — the downstream country's share in the transit tables above is largely inherited from it rather than independently chosen.


---

## International Transit Concentration

This measures how centralized a country's international routing is. Chokepoint coverage is the share of international tests whose path includes the single most-traversed transit AS. The egress Herfindahl-Hirschman Index partitions tests by one representative egress operator each and is defined as

$$\mathrm{HHI} = \sum_{i} s_i^2$$

where $s_i$ is operator $i$'s share of tests. $\mathrm{HHI}$ near $1$ means a single operator carries essentially all traffic. Three egress views are reported: the first observed transit AS, the first AS outside the country (physical border), and the first foreign-registered AS (ownership).

### January 2025

Chokepoint coverage: **60.6%** of international tests traverse the single most-used transit AS (AS37678), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.505$, top operator AS37678 carries 66.5% of tests (452 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.505$, top operator AS37678 carries 66.5% of tests (454 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.563$, top operator AS37662 carries 73.8% of tests (2,831 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 2,444 | 60.6% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 977 | 24.2% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 113 | 2.8% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 91 | 2.3% |
| 5 | [AS2914](https://asrank.caida.org/asns/2914) | NTT Global IP Network | US | 55 | 1.4% |
| 6 | [AS20080](https://asrank.caida.org/asns/20080) | AMPATH | US | 54 | 1.3% |
| 7 | [AS13041](https://asrank.caida.org/asns/13041) | CSUC | ES | 53 | 1.3% |
| 8 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 2 | 0.0% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12430](https://asrank.caida.org/asns/12430) (VODAFONE ESPANA S.A.U.) | 57 | 0.93 | [AS13041](https://asrank.caida.org/asns/13041) (93%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 62 | 0.93 | [AS20080](https://asrank.caida.org/asns/20080) (87%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 697 | 0.94 | [AS37678](https://asrank.caida.org/asns/37678) (88%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 1,603 | 0.93 | [AS37678](https://asrank.caida.org/asns/37678) (97%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,129 | 0.65 | [AS37662](https://asrank.caida.org/asns/37662) (78%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 5 | 1.00 | [AS37662](https://asrank.caida.org/asns/37662) (100%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 371 | 0.00 | direct |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 103 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |


### February 2025

Chokepoint coverage: **67.5%** of international tests traverse the single most-used transit AS (AS37678), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.567$, top operator AS37678 carries 73.1% of tests (1,622 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.568$, top operator AS37678 carries 73.2% of tests (1,634 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.443$, top operator AS37662 carries 63.6% of tests (10,457 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 9,245 | 67.5% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 2,455 | 17.9% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 436 | 3.2% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 399 | 2.9% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 239 | 1.7% |
| 6 | [AS13041](https://asrank.caida.org/asns/13041) | CSUC | ES | 95 | 0.7% |
| 7 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 7 | 0.1% |
| 8 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 6 | 0.0% |
| 9 | [AS12956](https://asrank.caida.org/asns/12956) | Telxius Cable | ES | 6 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS3352](https://asrank.caida.org/asns/3352) (TELEFONICA DE ESPANA) | 114 | 1.00 | [AS12956](https://asrank.caida.org/asns/12956) (5%) |
| [AS12430](https://asrank.caida.org/asns/12430) (VODAFONE ESPANA S.A.U.) | 112 | 0.87 | [AS13041](https://asrank.caida.org/asns/13041) (85%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 341 | 0.65 | [AS30844](https://asrank.caida.org/asns/30844) (78%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 2,428 | 0.93 | [AS37678](https://asrank.caida.org/asns/37678) (88%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 5,359 | 0.90 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 3,865 | 0.45 | [AS37662](https://asrank.caida.org/asns/37662) (51%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 160 | 0.69 | [AS5713](https://asrank.caida.org/asns/5713) (81%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 1,231 | 0.00 | direct |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 88 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |


### March 2025

Chokepoint coverage: **65.8%** of international tests traverse the single most-used transit AS (AS37678), indicating notable dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.809$, top operator AS37678 carries 89.8% of tests (5,694 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.809$, top operator AS37678 carries 89.8% of tests (5,694 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.251$, top operator AS36994 carries 32.7% of tests (17,745 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 12,580 | 65.8% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 631 | 3.3% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 449 | 2.3% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 369 | 1.9% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 314 | 1.6% |
| 6 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 35 | 0.2% |
| 7 | [AS16637](https://asrank.caida.org/asns/16637) | MTN South Africa | ZA | 18 | 0.1% |
| 8 | [AS1273](https://asrank.caida.org/asns/1273) | Vodafone Global Network | EU | 4 | 0.0% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 4 | 0.0% |
| 10 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 4 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS12876](https://asrank.caida.org/asns/12876) (ONLINE S.A.S.) | 45 | 1.00 | [AS3356](https://asrank.caida.org/asns/3356) (78%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 226 | 0.47 | [AS30844](https://asrank.caida.org/asns/30844) (56%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 3,535 | 0.91 | [AS37678](https://asrank.caida.org/asns/37678) (87%) |
| [AS16276](https://asrank.caida.org/asns/16276) (OVH SAS) | 12 | 0.00 | direct |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 7,301 | 0.92 | [AS37678](https://asrank.caida.org/asns/37678) (96%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 6,080 | 0.75 | [AS37678](https://asrank.caida.org/asns/37678) (33%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 148 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 1,514 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS63023](https://asrank.caida.org/asns/63023) (GTHost) | 80 | 0.00 | direct |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 175 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |


### April 2025

Chokepoint coverage: **45.9%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.657$, top operator AS37678 carries 80.2% of tests (5,295 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.657$, top operator AS37678 carries 80.2% of tests (5,295 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.327$, top operator AS5713 carries 49.3% of tests (9,716 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 4,958 | 45.9% |
| 2 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 538 | 5.0% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 277 | 2.6% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 232 | 2.1% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 194 | 1.8% |
| 6 | [AS21320](https://asrank.caida.org/asns/21320) | GEANT IAS | NL | 35 | 0.3% |
| 7 | [AS20965](https://asrank.caida.org/asns/20965) | GEANT R&E | NL | 35 | 0.3% |
| 8 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8560](https://asrank.caida.org/asns/8560) (1&1 Internet SE) | 38 | 0.85 | [AS21320](https://asrank.caida.org/asns/21320) (92%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 298 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 1,255 | 0.81 | [AS37678](https://asrank.caida.org/asns/37678) (75%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 3,127 | 0.91 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 4,492 | 0.49 | [AS37678](https://asrank.caida.org/asns/37678) (11%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 377 | 0.98 | [AS5713](https://asrank.caida.org/asns/5713) (99%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 954 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS63949](https://asrank.caida.org/asns/63949) (Linode, LLC) | 116 | 0.00 | direct |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 146 | 0.96 | [AS30844](https://asrank.caida.org/asns/30844) (98%) |


### May 2025

Chokepoint coverage: **39.0%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.610$, top operator AS37678 carries 77.4% of tests (8,278 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.616$, top operator AS37678 carries 77.8% of tests (8,317 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.210$, top operator AS30844 carries 33.2% of tests (14,338 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 6,288 | 39.0% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 590 | 3.7% |
| 3 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 362 | 2.2% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 332 | 2.1% |
| 5 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 318 | 2.0% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 264 | 1.6% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 72 | 0.4% |
| 8 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 61 | 0.4% |
| 9 | [AS174](https://asrank.caida.org/asns/174) | Cogent Communications | US | 35 | 0.2% |
| 10 | [AS3320](https://asrank.caida.org/asns/3320) | Deutsche Telekom | DE | 13 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS8560](https://asrank.caida.org/asns/8560) (1&1 Internet SE) | 11 | 1.00 | [AS21320](https://asrank.caida.org/asns/21320) (100%) |
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 677 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (5%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 2,223 | 0.39 | [AS37678](https://asrank.caida.org/asns/37678) (42%) |
| [AS24940](https://asrank.caida.org/asns/24940) (Hetzner Online GmbH) | 15 | 1.00 | [AS3320](https://asrank.caida.org/asns/3320) (87%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 4,583 | 0.92 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 6,863 | 0.49 | [AS37678](https://asrank.caida.org/asns/37678) (11%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 27 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 1,470 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (0%) |
| [AS51167](https://asrank.caida.org/asns/51167) (Contabo GmbH) | 40 | 0.78 | [AS174](https://asrank.caida.org/asns/174) (88%) |
| [AS62240](https://asrank.caida.org/asns/62240) (Clouvider Limited) | 93 | 0.55 | [AS3257](https://asrank.caida.org/asns/3257) (66%) |
| [AS63023](https://asrank.caida.org/asns/63023) (GTHost) | 5 | 0.00 | direct |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 99 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |


### June 2025

Chokepoint coverage: **43.2%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.725$, top operator AS37678 carries 84.8% of tests (8,453 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.725$, top operator AS37678 carries 84.8% of tests (8,453 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.264$, top operator AS5713 carries 32.4% of tests (15,307 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 7,146 | 43.2% |
| 2 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 398 | 2.4% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 386 | 2.3% |
| 4 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 269 | 1.6% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 130 | 0.8% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 128 | 0.8% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 654 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 1,981 | 0.57 | [AS37678](https://asrank.caida.org/asns/37678) (48%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 5,317 | 0.95 | [AS37678](https://asrank.caida.org/asns/37678) (97%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 6,353 | 0.44 | [AS37678](https://asrank.caida.org/asns/37678) (11%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 128 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 2,032 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 71 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |


### July 2025

Chokepoint coverage: **38.5%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.669$, top operator AS37678 carries 81.1% of tests (7,261 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.677$, top operator AS37678 carries 81.6% of tests (7,293 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.311$, top operator AS5713 carries 36.3% of tests (11,868 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 4,979 | 38.5% |
| 2 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 389 | 3.0% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 363 | 2.8% |
| 4 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 270 | 2.1% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 61 | 0.5% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 38 | 0.3% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 773 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 1,993 | 0.57 | [AS37678](https://asrank.caida.org/asns/37678) (48%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 3,190 | 0.92 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 4,975 | 0.50 | [AS37678](https://asrank.caida.org/asns/37678) (12%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 213 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 1,789 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS327776](https://asrank.caida.org/asns/327776) (STATURE (PTY) LTD) | 6 | 1.00 | [AS30844](https://asrank.caida.org/asns/30844) (100%) |


### August 2025

Chokepoint coverage: **46.2%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.767$, top operator AS37678 carries 87.3% of tests (3,583 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.770$, top operator AS37678 carries 87.4% of tests (3,590 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.305$, top operator AS36994 carries 40.4% of tests (6,795 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 3,359 | 46.2% |
| 2 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 189 | 2.6% |
| 3 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 130 | 1.8% |
| 4 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 117 | 1.6% |
| 5 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 33 | 0.5% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 25 | 0.3% |
| 7 | [AS3356](https://asrank.caida.org/asns/3356) | Lumen AS3356 | US | 3 | 0.0% |
| 8 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 1 | 0.0% |
| 9 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 366 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (6%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 1,023 | 0.60 | [AS37678](https://asrank.caida.org/asns/37678) (46%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 2,385 | 0.92 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 2,590 | 0.63 | [AS37678](https://asrank.caida.org/asns/37678) (18%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 41 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 851 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |


### September 2025

Chokepoint coverage: **43.7%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.744$, top operator AS37678 carries 86.0% of tests (1,932 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.747$, top operator AS37678 carries 86.2% of tests (1,936 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.251$, top operator AS33763 carries 28.7% of tests (3,557 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 1,671 | 43.7% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 77 | 2.0% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 73 | 1.9% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 71 | 1.9% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 47 | 1.2% |
| 6 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 5 | 0.1% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 2 | 0.1% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 1 | 0.0% |
| 9 | [AS20940](https://asrank.caida.org/asns/20940) | Akamai Technologies | NL | 1 | 0.0% |
| 10 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 180 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 452 | 0.43 | [AS37678](https://asrank.caida.org/asns/37678) (51%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 1,213 | 0.93 | [AS37678](https://asrank.caida.org/asns/37678) (96%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,490 | 0.69 | [AS37678](https://asrank.caida.org/asns/37678) (15%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 485 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (3%) |


### October 2025

Chokepoint coverage: **36.0%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.675$, top operator AS37678 carries 81.6% of tests (2,814 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.685$, top operator AS37678 carries 82.2% of tests (2,831 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.277$, top operator AS33763 carries 34.6% of tests (4,527 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 1,768 | 36.0% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 149 | 3.0% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 122 | 2.5% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 89 | 1.8% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 20 | 0.4% |
| 6 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 17 | 0.3% |
| 7 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 15 | 0.3% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 3 | 0.1% |
| 9 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 2 | 0.0% |
| 10 | [AS6461](https://asrank.caida.org/asns/6461) | Zayo | US | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 130 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 670 | 0.38 | [AS37678](https://asrank.caida.org/asns/37678) (50%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 1,249 | 0.92 | [AS37678](https://asrank.caida.org/asns/37678) (91%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 2,189 | 0.83 | [AS37678](https://asrank.caida.org/asns/37678) (11%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 13 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 619 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS62240](https://asrank.caida.org/asns/62240) (Clouvider Limited) | 38 | 1.00 | [AS1299](https://asrank.caida.org/asns/1299) (45%) |


### November 2025

Chokepoint coverage: **22.8%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.559$, top operator AS37678 carries 73.0% of tests (2,853 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.569$, top operator AS37678 carries 73.6% of tests (2,864 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.359$, top operator AS33763 carries 49.3% of tests (3,769 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 938 | 22.8% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 174 | 4.2% |
| 3 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 106 | 2.6% |
| 4 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 39 | 0.9% |
| 5 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 32 | 0.8% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 31 | 0.8% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 27 | 0.7% |
| 8 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 7 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 398 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (8%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 539 | 0.46 | [AS37678](https://asrank.caida.org/asns/37678) (59%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 920 | 0.84 | [AS37678](https://asrank.caida.org/asns/37678) (42%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,668 | 0.72 | [AS37678](https://asrank.caida.org/asns/37678) (12%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 62 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 521 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (3%) |


### December 2025

Chokepoint coverage: **14.7%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.469$, top operator AS37678 carries 66.7% of tests (1,715 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.477$, top operator AS37678 carries 67.4% of tests (1,720 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.213$, top operator AS33763 carries 30.6% of tests (2,036 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 323 | 14.7% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 55 | 2.5% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 34 | 1.5% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 31 | 1.4% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 22 | 1.0% |
| 6 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 21 | 1.0% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 7 | 0.3% |
| 8 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 6 | 0.3% |
| 9 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 6 | 0.3% |
| 10 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 277 | 0.65 | [AS327999](https://asrank.caida.org/asns/327999) (8%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 236 | 0.44 | [AS37678](https://asrank.caida.org/asns/37678) (61%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 697 | 0.76 | [AS37678](https://asrank.caida.org/asns/37678) (14%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 702 | 0.59 | [AS37678](https://asrank.caida.org/asns/37678) (10%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 272 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (0%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 10 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### January 2026

Chokepoint coverage: **15.3%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.318$, top operator AS37678 carries 51.7% of tests (2,154 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.322$, top operator AS37678 carries 52.2% of tests (2,163 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.216$, top operator AS30844 carries 26.3% of tests (2,610 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 464 | 15.3% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 112 | 3.7% |
| 3 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 112 | 3.7% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 80 | 2.6% |
| 5 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 77 | 2.5% |
| 6 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 45 | 1.5% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 31 | 1.0% |
| 8 | [AS37100](https://asrank.caida.org/asns/37100) | SEACOM | MU | 10 | 0.3% |
| 9 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 1 | 0.0% |
| 10 | [AS60380](https://asrank.caida.org/asns/60380) | Michael Rottmann trading as P. | DE | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 462 | 0.59 | [AS327999](https://asrank.caida.org/asns/327999) (17%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 423 | 0.32 | [AS37678](https://asrank.caida.org/asns/37678) (36%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 27 | 0.00 | direct |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 473 | 0.77 | [AS37678](https://asrank.caida.org/asns/37678) (27%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,240 | 0.60 | [AS37678](https://asrank.caida.org/asns/37678) (11%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 67 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 306 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 38 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### February 2026

Chokepoint coverage: **16.4%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.312$, top operator AS37678 carries 50.0% of tests (3,000 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.315$, top operator AS37678 carries 50.2% of tests (3,006 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.251$, top operator AS33763 carries 33.5% of tests (3,712 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 725 | 16.4% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 253 | 5.7% |
| 3 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 223 | 5.0% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 115 | 2.6% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 76 | 1.7% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 56 | 1.3% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 53 | 1.2% |
| 8 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 38 | 0.9% |
| 9 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 13 | 0.3% |
| 10 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 7 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 651 | 0.80 | [AS327999](https://asrank.caida.org/asns/327999) (34%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 522 | 0.47 | [AS37678](https://asrank.caida.org/asns/37678) (61%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 26 | 0.00 | direct |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 1,013 | 0.39 | [AS33763](https://asrank.caida.org/asns/33763) (14%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,590 | 0.56 | [AS37678](https://asrank.caida.org/asns/37678) (13%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 69 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 489 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 65 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### March 2026

Chokepoint coverage: **19.9%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.390$, top operator AS37678 carries 58.7% of tests (2,863 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.393$, top operator AS37678 carries 59.0% of tests (2,869 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.265$, top operator AS33763 carries 39.6% of tests (3,663 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 841 | 19.9% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 223 | 5.3% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 135 | 3.2% |
| 4 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 124 | 2.9% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 68 | 1.6% |
| 6 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 62 | 1.5% |
| 7 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 20 | 0.5% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 17 | 0.4% |
| 9 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 2 | 0.0% |
| 10 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 2 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 702 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 490 | 0.59 | [AS37678](https://asrank.caida.org/asns/37678) (65%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 786 | 0.50 | [AS33763](https://asrank.caida.org/asns/33763) (24%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,567 | 0.45 | [AS37678](https://asrank.caida.org/asns/37678) (23%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 33 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 10 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 626 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (0%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 10 | 0.82 | [AS37678](https://asrank.caida.org/asns/37678) (90%) |


### April 2026

Chokepoint coverage: **37.5%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.744$, top operator AS37678 carries 85.8% of tests (1,436 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.756$, top operator AS37678 carries 86.5% of tests (1,446 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.419$, top operator AS33763 carries 60.8% of tests (2,389 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 956 | 37.5% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 98 | 3.8% |
| 3 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 28 | 1.1% |
| 4 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 21 | 0.8% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 19 | 0.7% |
| 6 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 11 | 0.4% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 6 | 0.2% |
| 8 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 2 | 0.1% |
| 9 | [AS3216](https://asrank.caida.org/asns/3216) | VimpelCom | RU | 1 | 0.0% |
| 10 | [AS38193](https://asrank.caida.org/asns/38193) | Trans World Associates | PK | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 381 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 320 | 0.67 | [AS37678](https://asrank.caida.org/asns/37678) (48%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 628 | 0.56 | [AS33763](https://asrank.caida.org/asns/33763) (11%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 832 | 0.90 | [AS37678](https://asrank.caida.org/asns/37678) (92%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 7 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 371 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 7 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### May 2026

Chokepoint coverage: **22.5%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.307$, top operator AS37678 carries 38.9% of tests (1,119 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.310$, top operator AS37678 carries 39.1% of tests (1,127 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.414$, top operator AS37187 carries 61.8% of tests (1,711 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 596 | 22.5% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 587 | 22.2% |
| 3 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 128 | 4.8% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 77 | 2.9% |
| 5 | [AS3257](https://asrank.caida.org/asns/3257) | GTT Communications | US | 57 | 2.2% |
| 6 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 53 | 2.0% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 17 | 0.6% |
| 8 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 10 | 0.4% |
| 9 | [AS1299](https://asrank.caida.org/asns/1299) | Arelion | SE | 6 | 0.2% |
| 10 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 6 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 455 | 0.38 | [AS36994](https://asrank.caida.org/asns/36994) (1%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 385 | 0.42 | [AS37678](https://asrank.caida.org/asns/37678) (44%) |
| [AS21859](https://asrank.caida.org/asns/21859) (Zenlayer Inc) | 37 | 0.48 | [AS3257](https://asrank.caida.org/asns/3257) (65%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 173 | 0.88 | [AS37678](https://asrank.caida.org/asns/37678) (17%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,080 | 0.44 | [AS37187](https://asrank.caida.org/asns/37187) (54%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 24 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 420 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS63023](https://asrank.caida.org/asns/63023) (GTHost) | 35 | 0.94 | [AS3257](https://asrank.caida.org/asns/3257) (94%) |
| [AS63949](https://asrank.caida.org/asns/63949) (Linode, LLC) | 5 | 1.00 | [AS20940](https://asrank.caida.org/asns/20940) (80%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 34 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### June 2026

Chokepoint coverage: **41.9%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.509$, top operator AS37678 carries 69.7% of tests (1,046 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.515$, top operator AS37678 carries 70.1% of tests (1,055 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.261$, top operator AS33763 carries 42.4% of tests (2,149 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 1,102 | 41.9% |
| 2 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 203 | 7.7% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 82 | 3.1% |
| 4 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 81 | 3.1% |
| 5 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 71 | 2.7% |
| 6 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 25 | 1.0% |
| 7 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 15 | 0.6% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 12 | 0.5% |
| 9 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 9 | 0.3% |
| 10 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 6 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 498 | 0.34 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 355 | 0.41 | [AS37678](https://asrank.caida.org/asns/37678) (45%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 6 | 0.00 | direct |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 343 | 0.43 | [AS33763](https://asrank.caida.org/asns/33763) (17%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,135 | 0.68 | [AS37678](https://asrank.caida.org/asns/37678) (79%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 270 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 20 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### July 2026

Chokepoint coverage: **30.6%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.314$, top operator AS37678 carries 41.9% of tests (606 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.314$, top operator AS37678 carries 41.9% of tests (608 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.409$, top operator AS37187 carries 60.1% of tests (1,278 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 677 | 30.6% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 584 | 26.4% |
| 3 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 175 | 7.9% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 114 | 5.2% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 65 | 2.9% |
| 6 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 50 | 2.3% |
| 7 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 9 | 0.4% |
| 8 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 6 | 0.3% |
| 9 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 4 | 0.2% |
| 10 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 3 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 354 | 0.47 | [AS37662](https://asrank.caida.org/asns/37662) (20%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 336 | 0.45 | [AS33763](https://asrank.caida.org/asns/33763) (47%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 124 | 0.46 | [AS37678](https://asrank.caida.org/asns/37678) (15%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,103 | 0.42 | [AS37187](https://asrank.caida.org/asns/37187) (48%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 240 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (2%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 52 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### August 2026

Chokepoint coverage: **30.5%** of international tests traverse the single most-used transit AS (AS23058), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.269$, top operator AS37187 carries 42.1% of tests (1,008 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.278$, top operator AS37187 carries 42.8% of tests (1,039 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.383$, top operator AS37187 carries 58.8% of tests (1,552 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 892 | 30.5% |
| 2 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 867 | 29.6% |
| 3 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 556 | 19.0% |
| 4 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 239 | 8.2% |
| 5 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 122 | 4.2% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 97 | 3.3% |
| 7 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 63 | 2.2% |
| 8 | [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | BW | 30 | 1.0% |
| 9 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 23 | 0.8% |
| 10 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 7 | 0.2% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 469 | 0.65 | [AS37662](https://asrank.caida.org/asns/37662) (41%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 260 | 0.45 | [AS37678](https://asrank.caida.org/asns/37678) (50%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 650 | 0.62 | [AS37678](https://asrank.caida.org/asns/37678) (15%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,176 | 0.50 | [AS37187](https://asrank.caida.org/asns/37187) (67%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 20 | 0.82 | [AS5713](https://asrank.caida.org/asns/5713) (90%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 9 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 278 | 0.67 | [AS37014](https://asrank.caida.org/asns/37014) (11%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 62 | 0.91 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |


### September 2026

Chokepoint coverage: **19.8%** of international tests traverse the single most-used transit AS (AS23058), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.171$, top operator AS37662 carries 25.2% of tests (890 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.173$, top operator AS37662 carries 25.3% of tests (902 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.208$, top operator AS37662 carries 31.6% of tests (1,313 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS23058](https://asrank.caida.org/asns/23058) | Discovery Health | ZA | 589 | 19.8% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 578 | 19.5% |
| 3 | [AS37187](https://asrank.caida.org/asns/37187) | Skyband | MW | 456 | 15.4% |
| 4 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 442 | 14.9% |
| 5 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 280 | 9.4% |
| 6 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 167 | 5.6% |
| 7 | [AS327999](https://asrank.caida.org/asns/327999) |  | ZZ | 113 | 3.8% |
| 8 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 101 | 3.4% |
| 9 | [AS5713](https://asrank.caida.org/asns/5713) | Telkom SA | ZA | 21 | 0.7% |
| 10 | [AS327996](https://asrank.caida.org/asns/327996) | Accelerit | ZA | 20 | 0.7% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 501 | 0.49 | [AS37662](https://asrank.caida.org/asns/37662) (43%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 331 | 0.32 | [AS33763](https://asrank.caida.org/asns/33763) (40%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 21 | 0.00 | direct |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 569 | 0.46 | [AS37678](https://asrank.caida.org/asns/37678) (12%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,215 | 0.24 | [AS37187](https://asrank.caida.org/asns/37187) (34%) |
| [AS37051](https://asrank.caida.org/asns/37051) (Government of Botswana) | 13 | 1.00 | [AS5713](https://asrank.caida.org/asns/5713) (100%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 7 | 0.00 | direct |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 250 | 0.55 | [AS36994](https://asrank.caida.org/asns/36994) (7%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 58 | 0.90 | [AS37678](https://asrank.caida.org/asns/37678) (95%) |


### October 2026

Chokepoint coverage: **36.2%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.370$, top operator AS37678 carries 54.4% of tests (988 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.371$, top operator AS37678 carries 54.6% of tests (993 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.358$, top operator AS30844 carries 53.2% of tests (1,952 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 998 | 36.2% |
| 2 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 441 | 16.0% |
| 3 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 182 | 6.6% |
| 4 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 153 | 5.5% |
| 5 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 99 | 3.6% |
| 6 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 11 | 0.4% |
| 7 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 5 | 0.2% |
| 8 | [AS36937](https://asrank.caida.org/asns/36937) | Liquid Telecom SA | ZA | 3 | 0.1% |
| 9 | [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | BW | 1 | 0.0% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 401 | 0.89 | [AS37662](https://asrank.caida.org/asns/37662) (33%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 335 | 0.34 | [AS33763](https://asrank.caida.org/asns/33763) (42%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 16 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (12%) |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 581 | 0.61 | [AS37678](https://asrank.caida.org/asns/37678) (13%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 1,129 | 0.54 | [AS37678](https://asrank.caida.org/asns/37678) (67%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 27 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (15%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 212 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (4%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 55 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |


### November 2026

Chokepoint coverage: **42.0%** of international tests traverse the single most-used transit AS (AS37678), indicating limited dependence.

- Egress, first observed transit: $\mathrm{HHI}=0.424$, top operator AS37678 carries 60.8% of tests (847 tests without one)
- Egress, first out-of-country: $\mathrm{HHI}=0.448$, top operator AS37678 carries 62.3% of tests (891 tests without one)
- Egress, first foreign-registered: $\mathrm{HHI}=0.392$, top operator AS37662 carries 54.6% of tests (1,998 tests without one)

| Rank | Transit ASN | Organization | Reg. | Tests | Coverage |
|---|---|---|---|---|---|
| 1 | [AS37678](https://asrank.caida.org/asns/37678) | BOTSWANA FIBRE NETWORKS | BW | 1,125 | 42.0% |
| 2 | [AS37662](https://asrank.caida.org/asns/37662) | WIOCC | MU | 388 | 14.5% |
| 3 | [AS33763](https://asrank.caida.org/asns/33763) | Internet Technologies Namibia | MU | 190 | 7.1% |
| 4 | [AS30844](https://asrank.caida.org/asns/30844) | Liquid Intelligent Technologi. | GB | 90 | 3.4% |
| 5 | [AS37014](https://asrank.caida.org/asns/37014) | Mascom Wireless Ltd | BW | 37 | 1.4% |
| 6 | [AS36994](https://asrank.caida.org/asns/36994) | Vodacom | ZA | 35 | 1.3% |
| 7 | [AS3741](https://asrank.caida.org/asns/3741) | NTT DATA | ZA | 6 | 0.2% |
| 8 | [AS37395](https://asrank.caida.org/asns/37395) | Abari Communications | BW | 2 | 0.1% |
| 9 | [AS6939](https://asrank.caida.org/asns/6939) | Hurricane Electric | US | 2 | 0.1% |

**Egress concentration by source ASN (first-transit HHI):**

| Source ASN | Intl n | Egress HHI | Top egress |
|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) (Space Exploration Techno.) | 463 | 0.95 | [AS37662](https://asrank.caida.org/asns/37662) (80%) |
| [AS14988](https://asrank.caida.org/asns/14988) (Botswana Telecommunicati.) | 366 | 0.38 | [AS33763](https://asrank.caida.org/asns/33763) (48%) |
| [AS33763](https://asrank.caida.org/asns/33763) (Internet Technologies Na.) | 24 | 0.00 | direct |
| [AS36963](https://asrank.caida.org/asns/36963) (Orange Botswana (PTY) Ltd) | 542 | 0.71 | [AS37678](https://asrank.caida.org/asns/37678) (11%) |
| [AS37014](https://asrank.caida.org/asns/37014) (Mascom Wireless Ltd) | 946 | 0.93 | [AS37678](https://asrank.caida.org/asns/37678) (96%) |
| [AS37395](https://asrank.caida.org/asns/37395) (Abari Communications) | 42 | 1.00 | [AS36994](https://asrank.caida.org/asns/36994) (7%) |
| [AS37678](https://asrank.caida.org/asns/37678) (BOTSWANA FIBRE NETWORKS .) | 254 | 1.00 | [AS37014](https://asrank.caida.org/asns/37014) (15%) |
| [AS328459](https://asrank.caida.org/asns/328459) (VBN Services) | 38 | 1.00 | [AS37678](https://asrank.caida.org/asns/37678) (100%) |

---

## Loss Rate Analysis

Loss is the NDT test's end-to-end packet loss. Longer and more dispersed paths usually lose more; loss concentrated on *short* paths points at the last mile rather than the backbone. Geographic distance is the traceroute's own length, summed between geolocated hops, so it already includes detours.

These tables pool every test in the period, so they describe the population rather than any one school.

### January 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.1025), and lowest for **4 AS hops** (mean loss 0.0129). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 34 | 0.0391 | 0.1025 | [0.0000, 0.0874] |
| 2 | 638 | 0.0310 | 0.0841 | [0.0004, 0.1166] |
| 3 | 1,800 | 0.0005 | 0.0356 | [0.0000, 0.0385] |
| 4 | 54 | 0.0010 | 0.0129 | [0.0001, 0.0096] |
| 5 | 65 | 0.0022 | 0.0350 | [0.0000, 0.0267] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.0854), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 1 | 23 | 0.0854 | 0.0854 |
| 50–200 km | 1 | 71 | 0.0377 | 0.0377 |
| 200–1,000 km | 3,267 | 322 | 0.0014 | 0.0507 |
| 1,000–5,000 km | 699 | 1,095 | 0.0044 | 0.0306 |
| $>5{,}000$ km | 8 | 8,486 | 0.0006 | 0.0008 |

### February 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.1128), and lowest for **5 AS hops** (mean loss 0.0282). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 109 | 0.0350 | 0.1128 | [0.0001, 0.2268] |
| 2 | 1,870 | 0.0023 | 0.0700 | [0.0000, 0.0927] |
| 3 | 6,274 | 0.0013 | 0.0341 | [0.0000, 0.0356] |
| 5 | 252 | 0.0009 | 0.0282 | [0.0000, 0.0198] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0451), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 11,781 | 322 | 0.0011 | 0.0451 |
| 1,000–5,000 km | 1,567 | 1,095 | 0.0018 | 0.0226 |
| $>5{,}000$ km | 341 | 5,209 | 0.0032 | 0.0210 |

### March 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.2166), and lowest for **5 AS hops** (mean loss 0.0303). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 173 | 0.0004 | 0.0412 | [0.0000, 0.0041] |
| 2 | 2,139 | 0.0013 | 0.0702 | [0.0000, 0.0858] |
| 3 | 8,673 | 0.0025 | 0.0368 | [0.0000, 0.0425] |
| 4 | 8 | 0.1531 | 0.2166 | [0.1397, 0.3360] |
| 5 | 317 | 0.0028 | 0.0303 | [0.0001, 0.0409] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0432), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 67 | 15 | 0.0000 | 0.0015 |
| 200–1,000 km | 14,311 | 322 | 0.0009 | 0.0432 |
| 1,000–5,000 km | 4,467 | 1,095 | 0.0064 | 0.0421 |
| $>5{,}000$ km | 197 | 5,879 | 0.0084 | 0.0247 |

### April 2025

Loss rates are highest for paths traversing **1 AS hops** (mean loss 0.1867), and lowest for **5 AS hops** (mean loss 0.0263). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 1 | 82 | 0.2160 | 0.1867 | [0.0057, 0.3427] |
| 2 | 1,440 | 0.0112 | 0.0884 | [0.0004, 0.1333] |
| 3 | 3,416 | 0.0066 | 0.0525 | [0.0002, 0.0913] |
| 4 | 50 | 0.0002 | 0.0293 | [0.0000, 0.0089] |
| 5 | 145 | 0.0039 | 0.0263 | [0.0000, 0.0234] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0513), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 132 | 2 | 0.0000 | 0.0282 |
| 200–1,000 km | 9,266 | 297 | 0.0020 | 0.0513 |
| 1,000–5,000 km | 1,404 | 1,070 | 0.0071 | 0.0478 |
| $>5{,}000$ km | 2 | 12,387 | 0.0001 | 0.0001 |

### May 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0963), and lowest for **4 AS hops** (mean loss 0.0203). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 2,543 | 0.0377 | 0.0963 | [0.0001, 0.1423] |
| 3 | 5,220 | 0.0020 | 0.0461 | [0.0000, 0.0586] |
| 4 | 87 | 0.0000 | 0.0203 | [0.0000, 0.0001] |
| 5 | 189 | 0.0017 | 0.0270 | [0.0000, 0.0116] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0932), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 32 | 24 | 0.0000 | 0.0001 |
| 50–200 km | 66 | 71 | 0.0003 | 0.0003 |
| 200–1,000 km | 15,003 | 297 | 0.0012 | 0.0439 |
| 1,000–5,000 km | 1,000 | 1,371 | 0.0648 | 0.0932 |

### June 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0884), and lowest for **5 AS hops** (mean loss 0.0429). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,156 | 0.0119 | 0.0884 | [0.0002, 0.1359] |
| 3 | 6,280 | 0.0150 | 0.0650 | [0.0005, 0.1142] |
| 4 | 134 | 0.0088 | 0.0614 | [0.0013, 0.1114] |
| 5 | 51 | 0.0222 | 0.0429 | [0.0008, 0.0778] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0600), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 14,659 | 296 | 0.0040 | 0.0600 |
| 1,000–5,000 km | 1,877 | 1,069 | 0.0145 | 0.0520 |

### July 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0969), and lowest for **4 AS hops** (mean loss 0.0543). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 3,032 | 0.0491 | 0.0969 | [0.0002, 0.1560] |
| 3 | 4,019 | 0.0235 | 0.0615 | [0.0010, 0.1045] |
| 4 | 175 | 0.0232 | 0.0543 | [0.0039, 0.0747] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.2345), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 12,754 | 316 | 0.0083 | 0.0615 |
| 1,000–5,000 km | 182 | 1,104 | 0.0109 | 0.0646 |
| $>5{,}000$ km | 3 | 6,935 | 0.2345 | 0.2345 |

### August 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0930), and lowest for **3 AS hops** (mean loss 0.0580). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,516 | 0.0237 | 0.0930 | [0.0001, 0.1570] |
| 3 | 2,723 | 0.0148 | 0.0580 | [0.0011, 0.1044] |
| 4 | 120 | 0.0146 | 0.0622 | [0.0006, 0.0909] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0631), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 7,085 | 298 | 0.0103 | 0.0631 |
| 1,000–5,000 km | 173 | 1,185 | 0.0003 | 0.0235 |
| $>5{,}000$ km | 5 | 5,667 | 0.0036 | 0.0611 |

### September 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0970), and lowest for **4 AS hops** (mean loss 0.0493). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 715 | 0.0279 | 0.0970 | [0.0002, 0.1605] |
| 3 | 1,245 | 0.0108 | 0.0647 | [0.0000, 0.1230] |
| 4 | 36 | 0.0132 | 0.0493 | [0.0000, 0.1148] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0725), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2 | 44 | 0.0291 | 0.0291 |
| 200–1,000 km | 3,662 | 305 | 0.0048 | 0.0610 |
| 1,000–5,000 km | 158 | 1,161 | 0.0206 | 0.0725 |

### October 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.1012), and lowest for **4 AS hops** (mean loss 0.0572). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 806 | 0.0219 | 0.1012 | [0.0000, 0.1773] |
| 3 | 1,415 | 0.0151 | 0.0632 | [0.0000, 0.1168] |
| 4 | 47 | 0.0218 | 0.0572 | [0.0009, 0.1012] |
| 5 | 5 | 0.1233 | 0.0906 | [0.0263, 0.1423] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0694), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 38 | 21 | 0.0009 | 0.0024 |
| 50–200 km | 4 | 117 | 0.0020 | 0.0049 |
| 200–1,000 km | 4,709 | 298 | 0.0030 | 0.0543 |
| 1,000–5,000 km | 159 | 1,146 | 0.0065 | 0.0694 |
| $>5{,}000$ km | 4 | 7,149 | 0.0004 | 0.0405 |

### November 2025

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0922), and lowest for **5 AS hops** (mean loss 0.0110). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 906 | 0.0095 | 0.0922 | [0.0001, 0.1149] |
| 3 | 776 | 0.0082 | 0.0511 | [0.0000, 0.0708] |
| 4 | 21 | 0.0109 | 0.0333 | [0.0000, 0.0451] |
| 5 | 31 | 0.0071 | 0.0110 | [0.0032, 0.0098] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0866), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,912 | 297 | 0.0032 | 0.0532 |
| 1,000–5,000 km | 45 | 1,139 | 0.0222 | 0.0866 |
| $>5{,}000$ km | 19 | 27,714 | 0.0354 | 0.0453 |

### December 2025

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.1049), and lowest for **3 AS hops** (mean loss 0.0535). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 501 | 0.0041 | 0.0628 | [0.0001, 0.0638] |
| 3 | 221 | 0.0182 | 0.0535 | [0.0007, 0.0925] |
| 4 | 4 | 0.1011 | 0.1049 | [0.0397, 0.1663] |
| 5 | 9 | 0.0113 | 0.0597 | [0.0052, 0.1142] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0785), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,049 | 297 | 0.0033 | 0.0427 |
| 1,000–5,000 km | 35 | 1,139 | 0.0258 | 0.0785 |
| $>5{,}000$ km | 12 | 27,714 | 0.0179 | 0.0441 |

### January 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0668), and lowest for **5 AS hops** (mean loss 0.0052). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 710 | 0.0057 | 0.0668 | [0.0002, 0.0834] |
| 3 | 337 | 0.0071 | 0.0470 | [0.0003, 0.0763] |
| 4 | 31 | 0.0062 | 0.0424 | [0.0004, 0.0239] |
| 5 | 1 | 0.0052 | 0.0052 | [0.0052, 0.0052] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1182), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,685 | 297 | 0.0018 | 0.0431 |
| 1,000–5,000 km | 153 | 1,139 | 0.1280 | 0.1182 |
| $>5{,}000$ km | 5 | 26,464 | 0.0319 | 0.1085 |

### February 2026

Loss rates are highest for paths traversing **2 AS hops** (mean loss 0.0697), and lowest for **5 AS hops** (mean loss 0.0085). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 883 | 0.0053 | 0.0697 | [0.0001, 0.0829] |
| 3 | 780 | 0.0111 | 0.0517 | [0.0007, 0.0602] |
| 4 | 38 | 0.0139 | 0.0522 | [0.0034, 0.0571] |
| 5 | 9 | 0.0054 | 0.0085 | [0.0027, 0.0103] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0888), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,797 | 297 | 0.0049 | 0.0486 |
| 1,000–5,000 km | 102 | 1,103 | 0.0019 | 0.0523 |
| $>5{,}000$ km | 23 | 27,714 | 0.0090 | 0.0888 |

### March 2026

Loss rates are highest for paths traversing **6 AS hops** (mean loss 0.1026), and lowest for **4 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 1,239 | 0.0053 | 0.0564 | [0.0003, 0.0525] |
| 3 | 519 | 0.0031 | 0.0462 | [0.0000, 0.0501] |
| 4 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| 5 | 5 | 0.0098 | 0.0357 | [0.0049, 0.0134] |
| 6 | 2 | 0.1026 | 0.1026 | [0.0513, 0.1539] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.0718), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 3,518 | 297 | 0.0031 | 0.0524 |
| 1,000–5,000 km | 79 | 1,220 | 0.0100 | 0.0636 |
| $>5{,}000$ km | 4 | 17,912 | 0.0000 | 0.0718 |

### April 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.2210), and lowest for **3 AS hops** (mean loss 0.0399). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 737 | 0.0069 | 0.0724 | [0.0005, 0.0779] |
| 3 | 176 | 0.0006 | 0.0399 | [0.0000, 0.0481] |
| 5 | 7 | 0.2277 | 0.2210 | [0.1903, 0.2885] |

Geographically, loss is highest in the **200–1,000 km** distance bucket (mean loss 0.0649), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,173 | 297 | 0.0045 | 0.0649 |
| 1,000–5,000 km | 46 | 1,378 | 0.0005 | 0.0307 |
| $>5{,}000$ km | 1 | 27,693 | 0.0015 | 0.0015 |

### May 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.1552), and lowest for **6 AS hops** (mean loss 0.0016). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 839 | 0.0063 | 0.0758 | [0.0003, 0.0829] |
| 3 | 237 | 0.0034 | 0.0563 | [0.0000, 0.0717] |
| 4 | 3 | 0.0042 | 0.0060 | [0.0021, 0.0089] |
| 5 | 5 | 0.0847 | 0.1552 | [0.0090, 0.2943] |
| 6 | 2 | 0.0016 | 0.0016 | [0.0009, 0.0024] |

Geographically, loss is highest in the **50–200 km** distance bucket (mean loss 0.1028), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 6 | 12 | 0.0003 | 0.0007 |
| 50–200 km | 34 | 78 | 0.1068 | 0.1028 |
| 200–1,000 km | 2,148 | 297 | 0.0038 | 0.0621 |
| 1,000–5,000 km | 112 | 1,125 | 0.0022 | 0.0391 |
| $>5{,}000$ km | 7 | 8,549 | 0.0000 | 0.0537 |

### June 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0609), and lowest for **4 AS hops** (mean loss 0.0019). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 679 | 0.0029 | 0.0210 | [0.0001, 0.0146] |
| 3 | 241 | 0.0070 | 0.0609 | [0.0003, 0.0819] |
| 4 | 4 | 0.0001 | 0.0019 | [0.0000, 0.0019] |
| 5 | 6 | 0.0011 | 0.0074 | [0.0001, 0.0069] |
| 6 | 2 | 0.0036 | 0.0036 | [0.0018, 0.0053] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0753), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,172 | 297 | 0.0022 | 0.0436 |
| 1,000–5,000 km | 74 | 1,060 | 0.0319 | 0.0753 |

### July 2026

Loss rates are highest for paths traversing **3 AS hops** (mean loss 0.0749), and lowest for **6 AS hops** (mean loss 0.0065). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 438 | 0.0046 | 0.0578 | [0.0004, 0.0733] |
| 3 | 291 | 0.0545 | 0.0749 | [0.0016, 0.1114] |
| 4 | 29 | 0.0177 | 0.0414 | [0.0009, 0.0699] |
| 5 | 6 | 0.0175 | 0.0458 | [0.0019, 0.0951] |
| 6 | 2 | 0.0065 | 0.0065 | [0.0051, 0.0080] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.0938), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 1,884 | 297 | 0.0044 | 0.0613 |
| 1,000–5,000 km | 62 | 1,117 | 0.0816 | 0.0938 |
| $>5{,}000$ km | 2 | 6,151 | 0.0000 | 0.0000 |

### August 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0613), and lowest for **2 AS hops** (mean loss 0.0196). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 954 | 0.0018 | 0.0196 | [0.0000, 0.0088] |
| 3 | 604 | 0.0057 | 0.0458 | [0.0008, 0.0289] |
| 4 | 23 | 0.0150 | 0.0606 | [0.0012, 0.0662] |
| 5 | 19 | 0.0088 | 0.0613 | [0.0000, 0.0512] |
| 6 | 8 | 0.0135 | 0.0468 | [0.0012, 0.0161] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1275), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,869 | 296 | 0.0021 | 0.0338 |
| 1,000–5,000 km | 47 | 1,004 | 0.0157 | 0.0744 |
| $>5{,}000$ km | 9 | 20,881 | 0.0209 | 0.1275 |

### September 2026

Loss rates are highest for paths traversing **4 AS hops** (mean loss 0.0685), and lowest for **6 AS hops** (mean loss 0.0000). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 540 | 0.0018 | 0.0321 | [0.0000, 0.0200] |
| 3 | 625 | 0.0049 | 0.0438 | [0.0009, 0.0449] |
| 4 | 46 | 0.0126 | 0.0685 | [0.0007, 0.0627] |
| 5 | 16 | 0.0067 | 0.0401 | [0.0038, 0.0529] |
| 6 | 1 | 0.0000 | 0.0000 | [0.0000, 0.0000] |

Geographically, loss is highest in the **$<50$ km** distance bucket (mean loss 0.3587), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 2 | 21 | 0.3587 | 0.3587 |
| 200–1,000 km | 2,728 | 296 | 0.0028 | 0.0393 |
| 1,000–5,000 km | 82 | 1,403 | 0.1218 | 0.1332 |
| $>5{,}000$ km | 7 | 17,918 | 0.0570 | 0.0947 |

### October 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0555), and lowest for **4 AS hops** (mean loss 0.0081). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 468 | 0.0029 | 0.0191 | [0.0002, 0.0146] |
| 3 | 346 | 0.0092 | 0.0215 | [0.0027, 0.0219] |
| 4 | 9 | 0.0024 | 0.0081 | [0.0000, 0.0132] |
| 5 | 9 | 0.0087 | 0.0555 | [0.0070, 0.1120] |

Geographically, loss is highest in the **1,000–5,000 km** distance bucket (mean loss 0.1257), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| 200–1,000 km | 2,320 | 296 | 0.0023 | 0.0313 |
| 1,000–5,000 km | 105 | 1,403 | 0.1199 | 0.1257 |
| $>5{,}000$ km | 1 | 27,714 | 0.0076 | 0.0076 |

### November 2026

Loss rates are highest for paths traversing **5 AS hops** (mean loss 0.0674), and lowest for **2 AS hops** (mean loss 0.0233). A clear monotonic increase with path length would implicate backbone transit; a spike at short paths suggests last-mile or access network issues.

**Loss Rate by AS Path Length:**

| AS Count | n | Median Loss | Mean Loss | IQR |
|---|---|---|---|---|
| 2 | 792 | 0.0021 | 0.0233 | [0.0000, 0.0187] |
| 3 | 754 | 0.0089 | 0.0518 | [0.0020, 0.0490] |
| 4 | 3 | 0.0020 | 0.0255 | [0.0010, 0.0382] |
| 5 | 6 | 0.0467 | 0.0674 | [0.0136, 0.1070] |

Geographically, loss is highest in the **$>5{,}000$ km** distance bucket (mean loss 0.1534), pointing to where in the routing chain congestion or quality degradation is most pronounced.


**Loss Rate by Geographic Distance:**

| Distance | n | Median Dist (km) | Median Loss | Mean Loss |
|---|---|---|---|---|
| $<50$ km | 22 | 21 | 0.0000 | 0.0075 |
| 200–1,000 km | 2,515 | 329 | 0.0050 | 0.0429 |
| 1,000–5,000 km | 134 | 1,139 | 0.0953 | 0.1072 |
| $>5{,}000$ km | 4 | 18,636 | 0.1006 | 0.1534 |

---

## Per-School Performance

RTT, throughput and loss per school IP. Schools in the top quartile of both RTT and loss are flagged underserved. The cuts are this country's own 75th percentiles, so roughly a quarter of schools sit above each one by construction and "% underserved" is not comparable across countries.

For an absolute yardstick: ~$80$–$100$ ms is the threshold of perceivable delay and ~$230$–$250$ ms human reaction time, beyond which an application feels unresponsive (Mohan et al., [*Pruning Edge Research with Latency Shears*](https://doi.org/10.1145/3422604.3425943), HotNets 2020).

### January 2025

10.7% of schools (9 of 84) are underserved (RTT $\geq 40.9$ ms and loss $\geq 0.1251$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **84**
- Underserved (top quartile RTT + loss): **9** (10.7%)
- Thresholds: RTT $\geq 40.9$ ms, loss $\geq 0.1251$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37014](https://asrank.caida.org/asns/37014) | 26 | 26.7 | 5.3 | 0.1034 | 1 |
| [AS37678](https://asrank.caida.org/asns/37678) | 26 | 31.3 | 51.5 | 0.0295 | 5 |
| [AS14988](https://asrank.caida.org/asns/14988) | 20 | 36.8 | 3.9 | 0.0151 | 3 |
| [AS36963](https://asrank.caida.org/asns/36963) | 5 | 20.8 | 15.3 | 0.0166 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 5 | 374.8 | 3.9 | 0.0009 | 0 |
| [AS12430](https://asrank.caida.org/asns/12430) | 1 | 13.5 | 202.4 | 0.0000 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.3 | 98.3 | 0.1202 | 0 |

### February 2025

Only 6.2% of schools (13 of 211) are underserved (RTT $\geq 44.3$ ms and loss $\geq 0.1234$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **211**
- Underserved (top quartile RTT + loss): **13** (6.2%)
- Thresholds: RTT $\geq 44.3$ ms, loss $\geq 0.1234$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 51 | 17.7 | 31.1 | 0.0054 | 4 |
| [AS37014](https://asrank.caida.org/asns/37014) | 48 | 32.4 | 2.5 | 0.1181 | 2 |
| [AS14988](https://asrank.caida.org/asns/14988) | 47 | 35.2 | 9.7 | 0.1076 | 7 |
| [AS36963](https://asrank.caida.org/asns/36963) | 38 | 34.7 | 5.5 | 0.0562 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 19 | 118.9 | 49.8 | 0.0058 | 0 |
| [AS37051](https://asrank.caida.org/asns/37051) | 4 | 7.5 | 7.1 | 0.0000 | 0 |
| [AS3352](https://asrank.caida.org/asns/3352) | 2 | 3.2 | 340.7 | 0.0000 | 0 |
| [AS12430](https://asrank.caida.org/asns/12430) | 1 | 15.0 | 208.9 | 0.0000 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.4 | 97.7 | 0.1194 | 0 |

### March 2025

Only 3.1% of schools (7 of 228) are underserved (RTT $\geq 47.1$ ms and loss $\geq 0.1196$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **228**
- Underserved (top quartile RTT + loss): **7** (3.1%)
- Thresholds: RTT $\geq 47.1$ ms, loss $\geq 0.1196$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | 65 | 34.1 | 4.1 | 0.1000 | 3 |
| [AS37014](https://asrank.caida.org/asns/37014) | 45 | 27.8 | 2.6 | 0.0982 | 0 |
| [AS37678](https://asrank.caida.org/asns/37678) | 44 | 21.9 | 28.6 | 0.0002 | 2 |
| [AS36963](https://asrank.caida.org/asns/36963) | 40 | 45.0 | 3.1 | 0.0024 | 2 |
| [AS14593](https://asrank.caida.org/asns/14593) | 19 | 120.1 | 59.9 | 0.0154 | 0 |
| [AS63023](https://asrank.caida.org/asns/63023) | 6 | 110.0 | 8.7 | 0.0006 | 0 |
| [AS37051](https://asrank.caida.org/asns/37051) | 6 | 7.5 | 7.4 | 0.0000 | 0 |
| [AS12876](https://asrank.caida.org/asns/12876) | 1 | 0.8 | 5.0 | 0.0000 | 0 |
| [AS16276](https://asrank.caida.org/asns/16276) | 1 | 1.2 | 21.6 | 0.0005 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.2 | 98.8 | 0.1207 | 0 |

### April 2025

10.5% of schools (18 of 172) are underserved (RTT $\geq 33.7$ ms and loss $\geq 0.1478$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **172**
- Underserved (top quartile RTT + loss): **18** (10.5%)
- Thresholds: RTT $\geq 33.7$ ms, loss $\geq 0.1478$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37014](https://asrank.caida.org/asns/37014) | 53 | 26.7 | 2.6 | 0.1231 | 1 |
| [AS14988](https://asrank.caida.org/asns/14988) | 44 | 36.4 | 3.8 | 0.1177 | 10 |
| [AS37678](https://asrank.caida.org/asns/37678) | 40 | 18.1 | 27.2 | 0.0033 | 5 |
| [AS14593](https://asrank.caida.org/asns/14593) | 17 | 25.2 | 169.8 | 0.0044 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 8 | 21.0 | 4.2 | 0.1079 | 2 |
| [AS37051](https://asrank.caida.org/asns/37051) | 7 | 8.1 | 11.3 | 0.0001 | 0 |
| [AS8560](https://asrank.caida.org/asns/8560) | 1 | 16.8 | 3.1 | 0.0000 | 0 |
| [AS63949](https://asrank.caida.org/asns/63949) | 1 | 110.6 | 1.6 | 0.0000 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.3 | 98.7 | 0.1193 | 0 |

### May 2025

Only 9.0% of schools (17 of 188) are underserved (RTT $\geq 38.8$ ms and loss $\geq 0.1207$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **188**
- Underserved (top quartile RTT + loss): **17** (9.0%)
- Thresholds: RTT $\geq 38.8$ ms, loss $\geq 0.1207$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | 52 | 42.8 | 4.0 | 0.0727 | 9 |
| [AS37678](https://asrank.caida.org/asns/37678) | 48 | 23.6 | 22.5 | 0.0003 | 5 |
| [AS37014](https://asrank.caida.org/asns/37014) | 46 | 34.5 | 3.6 | 0.1126 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 31 | 24.8 | 72.0 | 0.0089 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 5 | 21.8 | 16.4 | 0.0755 | 1 |
| [AS8560](https://asrank.caida.org/asns/8560) | 1 | 17.4 | 1.4 | 0.0000 | 0 |
| [AS24940](https://asrank.caida.org/asns/24940) | 1 | 121.4 | 6.2 | 0.2767 | 1 |
| [AS37051](https://asrank.caida.org/asns/37051) | 1 | 7.7 | 6.7 | 0.0000 | 0 |
| [AS51167](https://asrank.caida.org/asns/51167) | 1 | 13.3 | 22.0 | 0.0000 | 0 |
| [AS62240](https://asrank.caida.org/asns/62240) | 1 | 1.1 | 22.1 | 0.0001 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.4 | 98.8 | 0.1192 | 0 |

### June 2025

13.0% of schools (22 of 169) are underserved (RTT $\geq 35.8$ ms and loss $\geq 0.1151$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **169**
- Underserved (top quartile RTT + loss): **22** (13.0%)
- Thresholds: RTT $\geq 35.8$ ms, loss $\geq 0.1151$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 53 | 21.9 | 20.6 | 0.0005 | 5 |
| [AS37014](https://asrank.caida.org/asns/37014) | 43 | 26.2 | 2.5 | 0.1128 | 6 |
| [AS14988](https://asrank.caida.org/asns/14988) | 34 | 38.4 | 2.4 | 0.1064 | 11 |
| [AS14593](https://asrank.caida.org/asns/14593) | 28 | 24.2 | 32.4 | 0.0043 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 5 | 22.1 | 10.6 | 0.0298 | 0 |
| [AS37051](https://asrank.caida.org/asns/37051) | 5 | 7.6 | 9.7 | 0.0000 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.2 | 98.3 | 0.1211 | 0 |

### July 2025

14.1% of schools (27 of 191) are underserved (RTT $\geq 32.0$ ms and loss $\geq 0.1716$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **191**
- Underserved (top quartile RTT + loss): **27** (14.1%)
- Thresholds: RTT $\geq 32.0$ ms, loss $\geq 0.1716$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 48 | 18.6 | 27.9 | 0.0007 | 1 |
| [AS37014](https://asrank.caida.org/asns/37014) | 46 | 23.5 | 2.1 | 0.1426 | 5 |
| [AS14988](https://asrank.caida.org/asns/14988) | 44 | 36.1 | 2.9 | 0.1341 | 19 |
| [AS14593](https://asrank.caida.org/asns/14593) | 33 | 22.7 | 75.7 | 0.0444 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 15 | 21.9 | 0.8 | 0.2056 | 2 |
| [AS37051](https://asrank.caida.org/asns/37051) | 4 | 7.7 | 8.4 | 0.0000 | 0 |
| [AS327776](https://asrank.caida.org/asns/327776) | 1 | 8.0 | 93.1 | 0.1202 | 0 |

### August 2025

Only 9.6% of schools (13 of 136) are underserved (RTT $\geq 26.0$ ms and loss $\geq 0.1356$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **136**
- Underserved (top quartile RTT + loss): **13** (9.6%)
- Thresholds: RTT $\geq 26.0$ ms, loss $\geq 0.1356$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37014](https://asrank.caida.org/asns/37014) | 39 | 23.5 | 2.1 | 0.1426 | 7 |
| [AS37678](https://asrank.caida.org/asns/37678) | 37 | 17.3 | 28.8 | 0.0001 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 27 | 21.1 | 90.0 | 0.0305 | 0 |
| [AS14988](https://asrank.caida.org/asns/14988) | 22 | 31.6 | 4.3 | 0.0802 | 6 |
| [AS36963](https://asrank.caida.org/asns/36963) | 8 | 20.6 | 14.5 | 0.0237 | 0 |
| [AS37051](https://asrank.caida.org/asns/37051) | 3 | 7.7 | 9.9 | 0.0000 | 0 |

### September 2025

Only 9.5% of schools (9 of 95) are underserved (RTT $\geq 25.9$ ms and loss $\geq 0.1152$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **95**
- Underserved (top quartile RTT + loss): **9** (9.5%)
- Thresholds: RTT $\geq 25.9$ ms, loss $\geq 0.1152$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 31 | 16.5 | 18.6 | 0.0002 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 27 | 25.7 | 2.1 | 0.0694 | 5 |
| [AS14988](https://asrank.caida.org/asns/14988) | 17 | 28.0 | 15.5 | 0.0813 | 4 |
| [AS14593](https://asrank.caida.org/asns/14593) | 12 | 19.8 | 80.4 | 0.0651 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 8 | 18.7 | 5.0 | 0.0530 | 0 |

### October 2025

12.0% of schools (11 of 92) are underserved (RTT $\geq 25.0$ ms and loss $\geq 0.0718$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **92**
- Underserved (top quartile RTT + loss): **11** (12.0%)
- Thresholds: RTT $\geq 25.0$ ms, loss $\geq 0.0718$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 42 | 16.3 | 19.0 | 0.0002 | 1 |
| [AS14988](https://asrank.caida.org/asns/14988) | 19 | 28.4 | 3.7 | 0.0378 | 4 |
| [AS36963](https://asrank.caida.org/asns/36963) | 11 | 25.9 | 5.1 | 0.0612 | 3 |
| [AS37014](https://asrank.caida.org/asns/37014) | 10 | 24.4 | 2.0 | 0.0815 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 8 | 21.2 | 79.6 | 0.0640 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.0 | 46.3 | 0.0756 | 0 |
| [AS62240](https://asrank.caida.org/asns/62240) | 1 | 0.3 | 27.1 | 0.0009 | 0 |

### November 2025

Only 7.3% of schools (6 of 82) are underserved (RTT $\geq 26.6$ ms and loss $\geq 0.0775$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **82**
- Underserved (top quartile RTT + loss): **6** (7.3%)
- Thresholds: RTT $\geq 26.6$ ms, loss $\geq 0.0775$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 29 | 17.0 | 27.3 | 0.0000 | 1 |
| [AS14988](https://asrank.caida.org/asns/14988) | 19 | 50.3 | 4.0 | 0.0324 | 3 |
| [AS37014](https://asrank.caida.org/asns/37014) | 15 | 24.8 | 3.4 | 0.1010 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 11 | 23.6 | 64.1 | 0.0622 | 1 |
| [AS36963](https://asrank.caida.org/asns/36963) | 7 | 20.0 | 24.6 | 0.0022 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.0 | 41.1 | 0.0749 | 0 |

### December 2025

Only 9.6% of schools (5 of 52) are underserved (RTT $\geq 39.8$ ms and loss $\geq 0.0835$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **52**
- Underserved (top quartile RTT + loss): **5** (9.6%)
- Thresholds: RTT $\geq 39.8$ ms, loss $\geq 0.0835$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | 16 | 37.5 | 5.6 | 0.0438 | 2 |
| [AS37678](https://asrank.caida.org/asns/37678) | 13 | 17.4 | 19.7 | 0.0006 | 3 |
| [AS14593](https://asrank.caida.org/asns/14593) | 9 | 23.3 | 91.1 | 0.0027 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 9 | 29.3 | 4.0 | 0.0020 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 4 | 19.6 | 38.5 | 0.0010 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 102.1 | 1.3 | 0.0000 | 0 |

### January 2026

Only 7.0% of schools (6 of 86) are underserved (RTT $\geq 33.9$ ms and loss $\geq 0.1293$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **86**
- Underserved (top quartile RTT + loss): **6** (7.0%)
- Thresholds: RTT $\geq 33.9$ ms, loss $\geq 0.1293$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | 32 | 33.3 | 7.1 | 0.1162 | 5 |
| [AS37678](https://asrank.caida.org/asns/37678) | 19 | 18.6 | 20.6 | 0.0012 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 14 | 25.3 | 3.9 | 0.0159 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 14 | 24.0 | 64.6 | 0.0006 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 4 | 18.7 | 22.9 | 0.0004 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 9.8 | 24.9 | 0.0000 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.4 | 43.6 | 0.0776 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 93.5 | 1.5 | 0.0000 | 0 |

### February 2026

12.5% of schools (13 of 104) are underserved (RTT $\geq 26.8$ ms and loss $\geq 0.0876$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **104**
- Underserved (top quartile RTT + loss): **13** (12.5%)
- Thresholds: RTT $\geq 26.8$ ms, loss $\geq 0.0876$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 38 | 18.9 | 39.4 | 0.0001 | 1 |
| [AS14988](https://asrank.caida.org/asns/14988) | 22 | 30.4 | 15.9 | 0.0650 | 8 |
| [AS14593](https://asrank.caida.org/asns/14593) | 19 | 22.3 | 66.4 | 0.0025 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 13 | 30.9 | 4.6 | 0.0712 | 4 |
| [AS37014](https://asrank.caida.org/asns/37014) | 9 | 19.6 | 6.6 | 0.0008 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 9.6 | 26.9 | 0.0510 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.5 | 43.5 | 0.0782 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 128.5 | 1.3 | 0.0000 | 0 |

### March 2026

18.2% of schools (25 of 137) are underserved (RTT $\geq 33.3$ ms and loss $\geq 0.1266$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **137**
- Underserved (top quartile RTT + loss): **25** (18.2%)
- Thresholds: RTT $\geq 33.3$ ms, loss $\geq 0.1266$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 43 | 18.3 | 53.4 | 0.0006 | 3 |
| [AS14988](https://asrank.caida.org/asns/14988) | 29 | 35.7 | 15.6 | 0.1317 | 11 |
| [AS14593](https://asrank.caida.org/asns/14593) | 23 | 22.8 | 126.9 | 0.0014 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 21 | 26.2 | 6.5 | 0.0588 | 1 |
| [AS36963](https://asrank.caida.org/asns/36963) | 17 | 36.9 | 5.1 | 0.1408 | 10 |
| [AS37051](https://asrank.caida.org/asns/37051) | 2 | 7.2 | 7.2 | 0.0001 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.7 | 35.9 | 0.0773 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 343.4 | 0.6 | 0.0000 | 0 |

### April 2026

13.6% of schools (9 of 66) are underserved (RTT $\geq 38.1$ ms and loss $\geq 0.1547$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **66**
- Underserved (top quartile RTT + loss): **9** (13.6%)
- Thresholds: RTT $\geq 38.1$ ms, loss $\geq 0.1547$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | 20 | 40.2 | 13.8 | 0.1574 | 8 |
| [AS37678](https://asrank.caida.org/asns/37678) | 17 | 20.2 | 21.8 | 0.0019 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 11 | 21.8 | 4.7 | 0.0594 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 9 | 22.2 | 205.3 | 0.0009 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 7 | 37.6 | 5.2 | 0.1438 | 1 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.0 | 28.4 | 0.0781 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 23.0 | 15.4 | 0.0003 | 0 |

### May 2026

15.2% of schools (14 of 92) are underserved (RTT $\geq 27.8$ ms and loss $\geq 0.1011$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **92**
- Underserved (top quartile RTT + loss): **14** (15.2%)
- Thresholds: RTT $\geq 27.8$ ms, loss $\geq 0.1011$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 25 | 19.0 | 40.6 | 0.0003 | 4 |
| [AS14988](https://asrank.caida.org/asns/14988) | 23 | 29.5 | 15.5 | 0.1346 | 10 |
| [AS14593](https://asrank.caida.org/asns/14593) | 17 | 22.6 | 90.2 | 0.0053 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 11 | 25.6 | 6.5 | 0.0540 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 7 | 31.8 | 28.4 | 0.0068 | 0 |
| [AS21859](https://asrank.caida.org/asns/21859) | 5 | 10.0 | 27.1 | 0.0002 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.2 | 42.0 | 0.0779 | 0 |
| [AS63023](https://asrank.caida.org/asns/63023) | 1 | 1.0 | 15.1 | 0.1066 | 0 |
| [AS63949](https://asrank.caida.org/asns/63949) | 1 | 11.1 | 36.2 | 0.0000 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 26.3 | 13.6 | 0.0008 | 0 |

### June 2026

15.3% of schools (11 of 72) are underserved (RTT $\geq 27.3$ ms and loss $\geq 0.0704$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **72**
- Underserved (top quartile RTT + loss): **11** (15.3%)
- Thresholds: RTT $\geq 27.3$ ms, loss $\geq 0.0704$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 24 | 16.0 | 66.7 | 0.0042 | 0 |
| [AS14988](https://asrank.caida.org/asns/14988) | 18 | 36.6 | 4.0 | 0.1779 | 10 |
| [AS14593](https://asrank.caida.org/asns/14593) | 16 | 22.7 | 91.6 | 0.0034 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 6 | 22.8 | 33.3 | 0.0011 | 1 |
| [AS36963](https://asrank.caida.org/asns/36963) | 6 | 23.3 | 47.2 | 0.0077 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 142.0 | 0.3 | 0.0000 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 74.9 | 5.0 | 0.0000 | 0 |

### July 2026

16.3% of schools (14 of 86) are underserved (RTT $\geq 31.0$ ms and loss $\geq 0.1085$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **86**
- Underserved (top quartile RTT + loss): **14** (16.3%)
- Thresholds: RTT $\geq 31.0$ ms, loss $\geq 0.1085$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 20 | 22.0 | 76.5 | 0.0018 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 20 | 23.8 | 6.9 | 0.0268 | 1 |
| [AS14988](https://asrank.caida.org/asns/14988) | 17 | 36.0 | 6.1 | 0.1513 | 12 |
| [AS37678](https://asrank.caida.org/asns/37678) | 16 | 16.1 | 50.6 | 0.0037 | 1 |
| [AS36963](https://asrank.caida.org/asns/36963) | 12 | 27.1 | 5.1 | 0.0910 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 22.8 | 11.7 | 0.0010 | 0 |

### August 2026

13.9% of schools (11 of 79) are underserved (RTT $\geq 26.7$ ms and loss $\geq 0.0873$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **79**
- Underserved (top quartile RTT + loss): **11** (13.9%)
- Thresholds: RTT $\geq 26.7$ ms, loss $\geq 0.0873$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37678](https://asrank.caida.org/asns/37678) | 20 | 17.6 | 67.7 | 0.0011 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 18 | 25.6 | 3.4 | 0.0158 | 2 |
| [AS14988](https://asrank.caida.org/asns/14988) | 15 | 33.9 | 9.7 | 0.1101 | 7 |
| [AS14593](https://asrank.caida.org/asns/14593) | 12 | 21.1 | 169.9 | 0.0059 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 9 | 20.7 | 4.8 | 0.0796 | 2 |
| [AS37051](https://asrank.caida.org/asns/37051) | 3 | 7.7 | 3.6 | 0.0000 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.3 | 40.2 | 0.0621 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 22.9 | 8.8 | 0.0008 | 0 |

### September 2026

17.4% of schools (15 of 86) are underserved (RTT $\geq 27.7$ ms and loss $\geq 0.0766$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **86**
- Underserved (top quartile RTT + loss): **15** (17.4%)
- Thresholds: RTT $\geq 27.7$ ms, loss $\geq 0.0766$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14593](https://asrank.caida.org/asns/14593) | 21 | 20.9 | 259.3 | 0.0046 | 0 |
| [AS14988](https://asrank.caida.org/asns/14988) | 19 | 32.5 | 4.1 | 0.1406 | 10 |
| [AS37678](https://asrank.caida.org/asns/37678) | 18 | 18.7 | 73.7 | 0.0001 | 1 |
| [AS37014](https://asrank.caida.org/asns/37014) | 16 | 27.0 | 2.6 | 0.0233 | 3 |
| [AS36963](https://asrank.caida.org/asns/36963) | 7 | 17.0 | 14.7 | 0.0032 | 1 |
| [AS37051](https://asrank.caida.org/asns/37051) | 2 | 8.4 | 4.2 | 0.0000 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 10.4 | 3.0 | 0.0000 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.7 | 39.8 | 0.0618 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 24.3 | 9.2 | 0.0001 | 0 |

### October 2026

11.9% of schools (8 of 67) are underserved (RTT $\geq 32.4$ ms and loss $\geq 0.0406$), indicating a meaningful minority experiencing poor path quality.

- Schools with $\geq 5$ tests: **67**
- Underserved (top quartile RTT + loss): **8** (11.9%)
- Thresholds: RTT $\geq 32.4$ ms, loss $\geq 0.0406$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS14988](https://asrank.caida.org/asns/14988) | 18 | 37.5 | 9.6 | 0.0726 | 6 |
| [AS37678](https://asrank.caida.org/asns/37678) | 17 | 17.4 | 73.1 | 0.0001 | 0 |
| [AS14593](https://asrank.caida.org/asns/14593) | 16 | 21.3 | 251.1 | 0.0085 | 0 |
| [AS37014](https://asrank.caida.org/asns/37014) | 12 | 30.4 | 11.0 | 0.0096 | 2 |
| [AS36963](https://asrank.caida.org/asns/36963) | 1 | 15.3 | 92.7 | 0.0021 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 11.5 | 6.1 | 0.0000 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 11.6 | 42.6 | 0.0670 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 22.0 | 12.9 | 0.0002 | 0 |

### November 2026

Only 9.9% of schools (8 of 81) are underserved (RTT $\geq 34.9$ ms and loss $\geq 0.0893$), suggesting generally adequate path quality across the school population.

- Schools with $\geq 5$ tests: **81**
- Underserved (top quartile RTT + loss): **8** (9.9%)
- Thresholds: RTT $\geq 34.9$ ms, loss $\geq 0.0893$

**Per-ASN School Stats (median of school medians):**

| ASN | Schools | Median RTT (ms) | Median Tput (Mbps) | Median Loss | Underserved |
|---|---|---|---|---|---|
| [AS37014](https://asrank.caida.org/asns/37014) | 23 | 33.9 | 4.7 | 0.0202 | 1 |
| [AS14988](https://asrank.caida.org/asns/14988) | 17 | 38.7 | 4.3 | 0.1199 | 6 |
| [AS37678](https://asrank.caida.org/asns/37678) | 17 | 17.6 | 58.5 | 0.0024 | 1 |
| [AS14593](https://asrank.caida.org/asns/14593) | 16 | 21.4 | 302.8 | 0.0056 | 0 |
| [AS36963](https://asrank.caida.org/asns/36963) | 5 | 23.8 | 5.2 | 0.0668 | 0 |
| [AS33763](https://asrank.caida.org/asns/33763) | 1 | 11.9 | 14.7 | 0.0000 | 0 |
| [AS37395](https://asrank.caida.org/asns/37395) | 1 | 12.2 | 38.5 | 0.0675 | 0 |
| [AS328459](https://asrank.caida.org/asns/328459) | 1 | 23.6 | 10.5 | 0.0001 | 0 |

---

## School-Level Study

Traceroutes here are attributed to GIGA schools by joining the M-Lab NDT test UUID, which both the traceroute record and the Giga Meter API carry, so each measurement is tied to the school that produced it rather than to its address. Schools are identified by opaque `giga_id_school` UUIDs; the API exposes no name or coordinates.

### November 2026

**Coverage.** 2,439 of 2,677 traceroutes (91.1%) were attributed to a school, covering 61 of 69 schools active on Giga Meter this period. Unattributed traceroutes are tests the Giga Meter backend has no record of; everything below describes the attributed subset only.

**One IP is not one school.** 426 client IPs carry 61 schools: counting IPs overstates the school count by $6.98\times$. 39 IPs (9.2%) serve more than one school (up to 9), and 36 schools (59.0%) appear on more than one IP (up to 53). Both errors are present at once and they do not cancel: any per-school figure elsewhere in this report that counts client IPs — including *Per-School Performance* above — is distorted.

**Performance.** Of 50 schools with at least 5 attributed tests, median RTT across schools is 21 ms and 6 (12.0%) fall in the top quartile of both RTT and loss.

**Routing.** Schools cross an IXP on 86.3% of their tests on average, and take a median of 3 distinct AS paths over the period.

**Where the variation lives.** Which ISP a school is on explains 12% of the variance in school median RTT (log scale; 5 ISPs, 47 schools), leaving 88% unexplained. Most of the gap between schools therefore sits *within* an ISP: two schools on the same contract get materially different service, which points at routing or the local loop rather than at the operator. This is a descriptive split, not a significance test, and with few ISPs the ISP share is biased upward.

**Does routing track performance?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| IXP crossing rate vs median RTT | $+0.01$ | $0.970$ | 50 | no |
| Transit countries vs median RTT | $-0.11$ | $0.447$ | 50 | no |
| Path churn vs median loss | $+0.27$ | $0.057$ | 50 | no |

**Reading the IXP sign.** Schools that cross an exchange more often are the *slower* ones here. The obvious explanation is destination: a test sent abroad both crosses more IXPs and takes longer, so the raw row can just be measuring how often a school was routed out of the country.

There is no domestic server configured for this country, so that confound cannot be removed here and the row must not be read as a routing effect.

Correlation across schools is not causal in either direction: schools differ in distance to the server as well as in routing.

**Which exchanges.** School traffic crossed 5 distinct IXPs; 2,142 attributed tests cross at least one. Naming them matters: a path through the country's own exchange is a different fact from one through a hub on another continent.

| IXP | Tests | Share of attributed tests | Schools | Reached mainly via |
|---|---|---|---|---|
| [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2,128 | 87.2% | 61 | Mascom Wireless Ltd ([AS37014](https://asrank.caida.org/asns/37014)), Orange Botswana (PTY) Ltd ([AS36963](https://asrank.caida.org/asns/36963)) |
| [CINX](https://www.peeringdb.com/search?q=CINX) | 8 | 0.3% | 4 | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) |
| [JINX](https://www.peeringdb.com/search?q=JINX) | 2 | 0.1% | 1 | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) |
| [DE-CIX Frankfurt](https://www.peeringdb.com/search?q=DE-CIX%20Frankfurt) | 2 | 0.1% | 2 | Space Exploration Technologies Corporation ([AS14593](https://asrank.caida.org/asns/14593)) |
| [LINX LON1](https://www.peeringdb.com/search?q=LINX%20LON1) | 2 | 0.1% | 1 | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) |

**Worst-served schools.** Ranked by median RTT, with the routing context needed to separate a bad route from a bad link. A high IXP rate with high RTT is a school whose traffic reaches an exchange and is still slow; a long path with few IXPs is a school being carried abroad unnecessarily.

| School | Operator | City | Tests | RTT (ms) | Tput (Mbps) | Loss | IXP rate | Main IXP | AS hops | Underserved |
|---|---|---|---|---|---|---|---|---|---|---|
| `f620814c` | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) | Tshabong-Kgalagadi-BW | 34 | 106 | 0.7 | 0.074 | 74% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 | yes |
| `7cfc105c` | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) | Gaborone-Gaborone-BW | 40 | 56 | 2.6 | 0.014 | 90% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 |  |
| `30490f10` | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) | Gaborone-Gaborone-BW | 29 | 51 | 4.2 | 0.065 | 86% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | yes |
| `ca476413` | Orange Botswana (PTY) Ltd ([AS36963](https://asrank.caida.org/asns/36963)) | Gaborone-Gaborone-BW | 8 | 47 | 6.4 | 0.055 | 62% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `cd8aa47f` | Botswana Telecommunications Corporation ([AS37678](https://asrank.caida.org/asns/37678)) | Molepolole-Kweneng-BW | 11 | 46 | 1.2 | 0.301 | 82% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 3 | yes |
| `b963d441` | Mascom Wireless Ltd ([AS37014](https://asrank.caida.org/asns/37014)) | Gaborone-Gaborone-BW | 88 | 37 | 31.5 | 0.019 | 90% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `2f376e6a` | Orange Botswana (PTY) Ltd ([AS36963](https://asrank.caida.org/asns/36963)) | Gaborone-Gaborone-BW | 9 | 32 | 51.0 | 0.014 | 89% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `a83e6b83` | Mascom Wireless Ltd ([AS37014](https://asrank.caida.org/asns/37014)) | Kanye-Southern-BW | 7 | 31 | 36.7 | 0.002 | 100% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `ec92ae68` | Mascom Wireless Ltd ([AS37014](https://asrank.caida.org/asns/37014)) | Gaborone-Gaborone-BW | 21 | 31 | 1.1 | 0.027 | 95% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 |  |
| `706a6c4d` | Botswana Telecommunications Corporation ([AS14988](https://asrank.caida.org/asns/14988)) | Mopipi-Central-BW | 24 | 30 | 0.5 | 0.347 | 88% | [NAPAfrica IX Johannesburg](https://www.peeringdb.com/search?q=NAPAfrica%20IX%20Johannesburg) | 2 | yes |

Within-ISP spread. A wide RTT interquartile range or IXP-rate spread among schools on one ISP points at routing or peering rather than the access link.

| Operator | ASN | Schools | Median RTT (ms) | RTT IQR (ms) | IXP rate | Underserved |
|---|---|---|---|---|---|---|
| Mascom Wireless Ltd | [AS37014](https://asrank.caida.org/asns/37014) | 16 | 19 | 7 | 87% ± 7% | 0 |
| Botswana Telecommunications Corporation | [AS14988](https://asrank.caida.org/asns/14988) | 9 | 27 | 28 | 86% ± 9% | 4 |
| Orange Botswana (PTY) Ltd | [AS36963](https://asrank.caida.org/asns/36963) | 8 | 20 | 9 | 83% ± 11% | 0 |
| Space Exploration Technologies Corporation | [AS14593](https://asrank.caida.org/asns/14593) | 7 | 22 | 2 | 86% ± 10% | 0 |
| Botswana Telecommunications Corporation | [AS37678](https://asrank.caida.org/asns/37678) | 7 | 20 | 5 | 87% ± 7% | 2 |

---

## Wi-Fi and School Performance

Every other section measures the network between the school and an M-Lab server. This one looks at the link inside the school: the Giga Meter client reports the Wi-Fi it was connected to when the test ran, so a poor result can be checked against the radio that carried it. No network name, MAC address or interface name is retained — only band, generation, signal, rate and security.

### November 2026

**Coverage.** 1,116 of 2,439 attributed tests (45.8%) reported a Wi-Fi link, across 29 schools. Tests on Ethernet report nothing here, so this is a subset and not a census of school networks.

**Are these measurements at the school?** **6% of Wi-Fi tests (69, across 8 schools) ran over a phone hotspot**, judged from the network name before it was discarded. Those tests measure a cellular link, not the school's connection; the client was a median 0.21 km from the school GIGA has registered, but 0 km at the 90th percentile and 113 km at worst, with 29 tests beyond 10 km.

This is the largest caveat on the school-level numbers above, and it is not corrected for anywhere in this report. The hotspot share is a lower bound: the test only catches network names carrying a handset brand, so a tethered phone named after its owner is counted as school Wi-Fi.

**The estate.** Modal configuration per school, over the 25 schools with at least 5 Wi-Fi tests.

| Attribute | Value | Schools | Share |
|---|---|---|---|
| Generation | 802.11n | 14 | 56% |
| Generation | 802.11ac | 6 | 24% |
| Generation | 802.11ax | 5 | 20% |
| Band | 2.4 GHz | 16 | 64% |
| Band | 5 GHz | 9 | 36% |
| Security | WPA2 | 16 | 64% |
| Security | Open | 9 | 36% |

9 schools run open or legacy-encrypted Wi-Fi (WEP or the original WPA), both of which are broken and trivially readable by anyone in range.

**Is the Wi-Fi the bottleneck?** Median negotiated radio rate is 144 Mb/s against a median measured 28.2 Mb/s — a ratio of 0.19. Only 16.7% of tests reached 50% of the negotiated rate, the point past which a TCP transfer is plausibly radio-limited, so for most schools the radio is not what limits the result — the constraint is upstream, and the connectivity numbers in this report can be read at face value.

55 tests exceeded their own radio rate, which is impossible on a single link and means the reported Wi-Fi was not the path under test. They are excluded from the share above rather than allowed to inflate it.

**Does the radio track the result?** Spearman rank correlation across schools, one point per school.

| Relationship | $\rho$ | $p$ | Schools | $p<0.05$ |
|---|---|---|---|---|
| Signal strength vs throughput | $-0.00$ | $0.985$ | 25 | no |
| Signal strength vs RTT | $+0.06$ | $0.781$ | 25 | no |
| Signal strength vs loss | $+0.54$ | $0.005$ | 25 | yes |
| Radio rate vs throughput | $+0.53$ | $0.006$ | 25 | yes |

Signal strength and the client's "quality" percentage are the same measurement rescaled, so only the dBm value is used. A correlation between radio rate and throughput is expected but not causal on its own: a school with newer Wi-Fi tends to have a better connection behind it too.

**Where throughput variation lives.** Of the spread in school median throughput, band explains 14% (2 groups, 25 schools); Wi-Fi generation explains 28% (3 groups, 25 schools). Compare that with the ISP share reported in the school study: the school's own equipment is not a rounding error next to its provider. Descriptive only, and biased upward when there are few groups.

| Band | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median signal (dBm) | Median RTT (ms) |
|---|---|---|---|---|---|
| 2.4 GHz | 16 | 19.0 | 100 | -57 | 21 |
| 5 GHz | 9 | 62.1 | 433 | -54 | 22 |

| Generation | Schools | Median throughput (Mb/s) | Median radio rate (Mb/s) | Median RTT (ms) |
|---|---|---|---|---|
| 802.11n | 14 | 19.0 | 100 | 23 |
| 802.11ac | 6 | 48.1 | 406 | 20 |
| 802.11ax | 5 | 58.5 | 286 | 20 |

---

## Temporal Patterns

How RTT, throughput and loss shift by hour and day of week. A large diurnal swing means capacity, not routing — fine at 03:00 and poor at 11:00 is contention, fixed by an upgrade rather than a peering change. A flat profile means the opposite: the problem is structural, so look at *Path Quality* and the transit sections.

### January 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **30.3 ms** between the best hour (23:00, 13.7 ms) and the worst (06:00, 43.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (472 tests); quietest: 01:00 (5)
- Median RTT: best at 23:00 (13.7 ms), worst at 06:00 (43.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 716 | 20.3 | 27.4 | 0.0029 |
| Tuesday | 694 | 20.4 | 20.5 | 0.0015 |
| Wednesday | 739 | 20.9 | 19.5 | 0.0027 |
| Thursday | 664 | 22.5 | 23.9 | 0.0023 |
| Friday | 700 | 21.2 | 14.0 | 0.0017 |
| Saturday | 287 | 20.2 | 15.0 | 0.0003 |
| Sunday | 232 | 17.5 | 19.6 | 0.0001 |

- Tests/day: mean=269, min=20, max=577
- IPs/day: mean=28

### February 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **23.0 ms** between the best hour (23:00, 14.8 ms) and the worst (21:00, 37.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,540 tests); quietest: 01:00 (29)
- Median RTT: best at 23:00 (14.8 ms), worst at 21:00 (37.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,505 | 21.0 | 15.5 | 0.0011 |
| Tuesday | 2,196 | 21.2 | 16.1 | 0.0012 |
| Wednesday | 2,586 | 20.2 | 17.1 | 0.0017 |
| Thursday | 2,063 | 20.9 | 15.6 | 0.0009 |
| Friday | 2,118 | 27.2 | 14.0 | 0.0017 |
| Saturday | 1,199 | 20.9 | 15.1 | 0.0008 |
| Sunday | 1,034 | 20.8 | 14.8 | 0.0008 |

- Tests/day: mean=381, min=2, max=813
- IPs/day: mean=32

### March 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **23.9 ms** between the best hour (23:00, 14.7 ms) and the worst (22:00, 38.7 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,359 tests); quietest: 03:00 (30)
- Median RTT: best at 23:00 (14.7 ms), worst at 22:00 (38.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,456 | 24.8 | 12.8 | 0.0021 |
| Tuesday | 3,555 | 21.8 | 16.3 | 0.0015 |
| Wednesday | 3,413 | 21.6 | 15.5 | 0.0029 |
| Thursday | 2,830 | 22.8 | 11.4 | 0.0021 |
| Friday | 3,192 | 25.7 | 10.5 | 0.0017 |
| Saturday | 1,452 | 22.7 | 14.7 | 0.0011 |
| Sunday | 1,218 | 20.3 | 15.8 | 0.0008 |

- Tests/day: mean=490, min=12, max=1,133
- IPs/day: mean=31

### April 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **32.3 ms** between the best hour (05:00, 8.9 ms) and the worst (03:00, 41.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (1,421 tests); quietest: 03:00 (2)
- Median RTT: best at 05:00 (8.9 ms), worst at 03:00 (41.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,128 | 21.4 | 13.8 | 0.0023 |
| Tuesday | 2,129 | 20.6 | 15.6 | 0.0018 |
| Wednesday | 2,186 | 19.5 | 12.4 | 0.0019 |
| Thursday | 1,835 | 20.3 | 12.0 | 0.0043 |
| Friday | 1,311 | 22.5 | 14.0 | 0.0020 |
| Saturday | 647 | 23.5 | 9.1 | 0.0023 |
| Sunday | 569 | 25.1 | 9.2 | 0.0025 |

- Tests/day: mean=284, min=7, max=828
- IPs/day: mean=23

### May 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **26.5 ms** between the best hour (05:00, 9.3 ms) and the worst (03:00, 35.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,699 tests); quietest: 04:00 (22)
- Median RTT: best at 05:00 (9.3 ms), worst at 03:00 (35.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,203 | 22.5 | 16.2 | 0.0015 |
| Tuesday | 3,459 | 20.2 | 16.2 | 0.0027 |
| Wednesday | 2,773 | 20.4 | 18.4 | 0.0012 |
| Thursday | 2,204 | 22.2 | 15.7 | 0.0019 |
| Friday | 2,231 | 23.7 | 16.9 | 0.0011 |
| Saturday | 1,142 | 23.7 | 15.8 | 0.0007 |
| Sunday | 1,094 | 22.3 | 16.3 | 0.0007 |

- Tests/day: mean=413, min=6, max=1,240
- IPs/day: mean=25

### June 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **33.2 ms** between the best hour (04:00, 10.7 ms) and the worst (21:00, 44.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (2,738 tests); quietest: 01:00 (7)
- Median RTT: best at 04:00 (10.7 ms), worst at 21:00 (44.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 3,579 | 22.9 | 10.9 | 0.0051 |
| Tuesday | 2,999 | 22.6 | 14.4 | 0.0043 |
| Wednesday | 3,063 | 22.7 | 10.6 | 0.0050 |
| Thursday | 2,754 | 22.2 | 13.5 | 0.0052 |
| Friday | 2,119 | 21.1 | 17.6 | 0.0041 |
| Saturday | 981 | 21.7 | 13.8 | 0.0038 |
| Sunday | 1,041 | 22.7 | 12.5 | 0.0065 |

- Tests/day: mean=435, min=1, max=1,196
- IPs/day: mean=24

### July 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **45.3 ms** between the best hour (06:00, 7.7 ms) and the worst (05:00, 53.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,942 tests); quietest: 05:00 (2)
- Median RTT: best at 06:00 (7.7 ms), worst at 05:00 (53.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 2,794 | 21.8 | 25.6 | 0.0088 |
| Tuesday | 2,182 | 20.8 | 22.6 | 0.0043 |
| Wednesday | 2,571 | 21.2 | 23.9 | 0.0080 |
| Thursday | 2,238 | 21.5 | 22.6 | 0.0044 |
| Friday | 1,633 | 22.8 | 17.7 | 0.0195 |
| Saturday | 757 | 23.6 | 20.3 | 0.0128 |
| Sunday | 764 | 22.5 | 21.2 | 0.0124 |

- Tests/day: mean=332, min=1, max=1,025
- IPs/day: mean=27

### August 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (14.9 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (1,048 tests); quietest: 01:00 (6)
- Median RTT: best at 04:00 (9.9 ms), worst at 20:00 (24.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,306 | 20.9 | 19.8 | 0.0094 |
| Tuesday | 1,274 | 20.2 | 20.2 | 0.0063 |
| Wednesday | 1,188 | 20.8 | 19.6 | 0.0101 |
| Thursday | 1,118 | 21.0 | 21.1 | 0.0110 |
| Friday | 1,181 | 22.0 | 21.2 | 0.0107 |
| Saturday | 674 | 21.5 | 23.9 | 0.0088 |
| Sunday | 522 | 21.3 | 22.4 | 0.0109 |

- Tests/day: mean=186, min=17, max=444
- IPs/day: mean=32

### September 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **37.9 ms** between the best hour (06:00, 12.1 ms) and the worst (03:00, 49.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (487 tests); quietest: 03:00 (1)
- Median RTT: best at 06:00 (12.1 ms), worst at 03:00 (49.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 619 | 21.0 | 22.4 | 0.0077 |
| Tuesday | 771 | 21.1 | 24.0 | 0.0034 |
| Wednesday | 725 | 19.9 | 22.4 | 0.0055 |
| Thursday | 717 | 20.0 | 24.6 | 0.0031 |
| Friday | 533 | 21.8 | 22.8 | 0.0056 |
| Saturday | 223 | 23.0 | 18.8 | 0.0086 |
| Sunday | 234 | 22.3 | 20.9 | 0.0094 |

- Tests/day: mean=123, min=6, max=261
- IPs/day: mean=29

### October 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **25.6 ms** between the best hour (03:00, 5.4 ms) and the worst (06:00, 31.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (697 tests); quietest: 03:00 (4)
- Median RTT: best at 03:00 (5.4 ms), worst at 06:00 (31.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 904 | 19.9 | 22.3 | 0.0027 |
| Tuesday | 855 | 20.2 | 26.0 | 0.0036 |
| Wednesday | 774 | 21.5 | 26.6 | 0.0027 |
| Thursday | 981 | 20.9 | 25.9 | 0.0026 |
| Friday | 870 | 20.7 | 25.6 | 0.0022 |
| Saturday | 275 | 22.9 | 10.6 | 0.0085 |
| Sunday | 255 | 23.0 | 10.2 | 0.0193 |

- Tests/day: mean=154, min=13, max=254
- IPs/day: mean=33

### November 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (17.5 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (585 tests); quietest: 04:00 (6)
- Median RTT: best at 05:00 (12.3 ms), worst at 21:00 (29.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 849 | 20.5 | 36.5 | 0.0034 |
| Tuesday | 733 | 20.9 | 27.6 | 0.0036 |
| Wednesday | 672 | 21.6 | 34.6 | 0.0032 |
| Thursday | 719 | 19.0 | 36.3 | 0.0039 |
| Friday | 645 | 19.4 | 31.8 | 0.0030 |
| Saturday | 235 | 19.9 | 30.6 | 0.0044 |
| Sunday | 255 | 18.8 | 33.1 | 0.0027 |

- Tests/day: mean=133, min=6, max=262
- IPs/day: mean=32

### December 2025

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **23.3 ms** between the best hour (02:00, 12.4 ms) and the worst (21:00, 35.8 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **09:00** (262 tests); quietest: 03:00 (6)
- Median RTT: best at 02:00 (12.4 ms), worst at 21:00 (35.8 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 434 | 17.6 | 44.0 | 0.0036 |
| Tuesday | 411 | 18.2 | 51.5 | 0.0050 |
| Wednesday | 380 | 19.0 | 64.0 | 0.0025 |
| Thursday | 343 | 18.0 | 66.2 | 0.0057 |
| Friday | 290 | 16.0 | 58.4 | 0.0048 |
| Saturday | 168 | 14.0 | 65.8 | 0.0017 |
| Sunday | 170 | 14.5 | 60.1 | 0.0030 |

- Tests/day: mean=61, min=1, max=184
- IPs/day: mean=17

### January 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **20.6 ms** between the best hour (04:00, 11.6 ms) and the worst (22:00, 32.2 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (415 tests); quietest: 04:00 (2)
- Median RTT: best at 04:00 (11.6 ms), worst at 22:00 (32.2 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 484 | 19.3 | 43.1 | 0.0032 |
| Tuesday | 528 | 18.9 | 45.4 | 0.0029 |
| Wednesday | 559 | 19.6 | 37.6 | 0.0011 |
| Thursday | 576 | 20.0 | 36.5 | 0.0020 |
| Friday | 533 | 20.2 | 33.5 | 0.0026 |
| Saturday | 211 | 23.4 | 23.3 | 0.0025 |
| Sunday | 145 | 22.8 | 23.9 | 0.0039 |

- Tests/day: mean=84, min=1, max=235
- IPs/day: mean=26

### February 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (14.0 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (650 tests); quietest: 22:00 (5)
- Median RTT: best at 01:00 (12.3 ms), worst at 21:00 (26.3 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 849 | 17.8 | 43.5 | 0.0034 |
| Tuesday | 789 | 18.8 | 47.6 | 0.0033 |
| Wednesday | 839 | 19.4 | 40.2 | 0.0029 |
| Thursday | 749 | 19.6 | 40.2 | 0.0047 |
| Friday | 699 | 19.5 | 35.6 | 0.0044 |
| Saturday | 267 | 20.0 | 48.6 | 0.0283 |
| Sunday | 233 | 17.1 | 75.6 | 0.0170 |

- Tests/day: mean=143, min=2, max=242
- IPs/day: mean=42

### March 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **43.9 ms** between the best hour (01:00, 12.6 ms) and the worst (05:00, 56.6 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (632 tests); quietest: 05:00 (5)
- Median RTT: best at 01:00 (12.6 ms), worst at 05:00 (56.6 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 1,057 | 19.2 | 43.4 | 0.0036 |
| Tuesday | 897 | 19.9 | 51.5 | 0.0034 |
| Wednesday | 581 | 21.6 | 40.7 | 0.0048 |
| Thursday | 596 | 19.2 | 45.3 | 0.0035 |
| Friday | 583 | 19.2 | 50.7 | 0.0021 |
| Saturday | 256 | 19.6 | 58.7 | 0.0077 |
| Sunday | 256 | 18.4 | 35.9 | 0.0068 |

- Tests/day: mean=108, min=1, max=401
- IPs/day: mean=37

### April 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **81.9 ms** between the best hour (23:00, 14.1 ms) and the worst (22:00, 96.0 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (339 tests); quietest: 06:00 (2)
- Median RTT: best at 23:00 (14.1 ms), worst at 22:00 (96.0 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 368 | 19.1 | 59.0 | 0.0040 |
| Tuesday | 475 | 19.1 | 51.6 | 0.0030 |
| Wednesday | 537 | 20.8 | 40.1 | 0.0035 |
| Thursday | 482 | 19.8 | 55.8 | 0.0059 |
| Friday | 320 | 19.9 | 57.6 | 0.0034 |
| Saturday | 182 | 20.0 | 48.0 | 0.0090 |
| Sunday | 183 | 19.8 | 67.0 | 0.0061 |

- Tests/day: mean=82, min=6, max=182
- IPs/day: mean=28

### May 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (11.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (567 tests); quietest: 02:00 (2)
- Median RTT: best at 00:00 (18.6 ms), worst at 02:00 (29.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 514 | 19.7 | 42.4 | 0.0052 |
| Tuesday | 560 | 20.0 | 36.2 | 0.0024 |
| Wednesday | 494 | 20.1 | 44.0 | 0.0048 |
| Thursday | 384 | 19.4 | 45.5 | 0.0032 |
| Friday | 430 | 20.4 | 33.6 | 0.0037 |
| Saturday | 139 | 20.6 | 53.0 | 0.0118 |
| Sunday | 127 | 21.3 | 19.7 | 0.0067 |

- Tests/day: mean=74, min=1, max=154
- IPs/day: mean=27

### June 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **25.8 ms** between the best hour (06:00, 12.6 ms) and the worst (05:00, 38.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (461 tests); quietest: 05:00 (3)
- Median RTT: best at 06:00 (12.6 ms), worst at 05:00 (38.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 579 | 18.8 | 45.1 | 0.0025 |
| Tuesday | 549 | 19.0 | 51.6 | 0.0013 |
| Wednesday | 539 | 19.8 | 46.8 | 0.0032 |
| Thursday | 382 | 19.0 | 50.1 | 0.0028 |
| Friday | 387 | 18.6 | 45.0 | 0.0012 |
| Saturday | 105 | 23.5 | 53.7 | 0.0290 |
| Sunday | 87 | 20.9 | 68.2 | 0.0168 |

- Tests/day: mean=75, min=1, max=151
- IPs/day: mean=26

### July 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (13.3 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (330 tests); quietest: 06:00 (5)
- Median RTT: best at 00:00 (17.2 ms), worst at 23:00 (30.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 386 | 18.5 | 35.8 | 0.0033 |
| Tuesday | 404 | 19.3 | 33.6 | 0.0051 |
| Wednesday | 435 | 18.9 | 35.8 | 0.0026 |
| Thursday | 395 | 20.1 | 34.6 | 0.0031 |
| Friday | 341 | 20.0 | 25.4 | 0.0027 |
| Saturday | 121 | 21.3 | 19.8 | 0.0136 |
| Sunday | 128 | 23.3 | 13.4 | 0.0596 |

- Tests/day: mean=57, min=2, max=219
- IPs/day: mean=20

### August 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **41.7 ms** between the best hour (23:00, 13.7 ms) and the worst (01:00, 55.4 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (452 tests); quietest: 06:00 (1)
- Median RTT: best at 23:00 (13.7 ms), worst at 01:00 (55.4 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 585 | 18.4 | 47.5 | 0.0025 |
| Tuesday | 520 | 18.3 | 55.4 | 0.0023 |
| Wednesday | 528 | 18.4 | 55.9 | 0.0019 |
| Thursday | 444 | 18.2 | 60.9 | 0.0024 |
| Friday | 451 | 17.5 | 58.4 | 0.0017 |
| Saturday | 199 | 16.0 | 63.3 | 0.0024 |
| Sunday | 198 | 16.8 | 53.9 | 0.0007 |

- Tests/day: mean=75, min=5, max=156
- IPs/day: mean=26

### September 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (16.4 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (373 tests); quietest: 01:00 (2)
- Median RTT: best at 23:00 (14.3 ms), worst at 05:00 (30.7 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 493 | 18.6 | 55.1 | 0.0044 |
| Tuesday | 618 | 18.1 | 44.7 | 0.0038 |
| Wednesday | 573 | 18.5 | 54.3 | 0.0027 |
| Thursday | 536 | 18.2 | 47.0 | 0.0028 |
| Friday | 447 | 17.8 | 51.8 | 0.0024 |
| Saturday | 160 | 18.2 | 62.5 | 0.0201 |
| Sunday | 141 | 18.8 | 41.2 | 0.0156 |

- Tests/day: mean=87, min=1, max=178
- IPs/day: mean=28

### October 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

There is a pronounced diurnal RTT swing of **38.8 ms** between the best hour (01:00, 14.1 ms) and the worst (20:00, 52.9 ms), consistent with shared-infrastructure congestion during peak hours.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (342 tests); quietest: 04:00 (3)
- Median RTT: best at 01:00 (14.1 ms), worst at 20:00 (52.9 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 506 | 17.8 | 52.3 | 0.0037 |
| Tuesday | 515 | 18.2 | 53.9 | 0.0023 |
| Wednesday | 501 | 18.3 | 57.2 | 0.0022 |
| Thursday | 459 | 18.6 | 57.3 | 0.0053 |
| Friday | 452 | 17.9 | 65.1 | 0.0041 |
| Saturday | 172 | 16.6 | 89.4 | 0.0057 |
| Sunday | 152 | 18.6 | 52.3 | 0.0091 |

- Tests/day: mean=73, min=1, max=199
- IPs/day: mean=22

### November 2026

_Day-of-week and hour-of-day are in local time (Africa/Gaborone)._

RTT variation across the day is modest (16.8 ms peak-to-trough), suggesting relatively stable path quality regardless of time of day.

**Hour-of-Day (local time):**

- Peak usage: **08:00** (319 tests); quietest: 04:00 (4)
- Median RTT: best at 01:00 (13.6 ms), worst at 22:00 (30.5 ms)

**Day-of-Week Performance:**

| Day | Tests | Median RTT (ms) | Median Tput (Mbps) | Median Loss |
|---|---|---|---|---|
| Monday | 565 | 20.0 | 45.0 | 0.0060 |
| Tuesday | 453 | 19.6 | 48.9 | 0.0042 |
| Wednesday | 457 | 20.2 | 48.1 | 0.0045 |
| Thursday | 418 | 21.2 | 43.5 | 0.0059 |
| Friday | 433 | 20.5 | 49.8 | 0.0045 |
| Saturday | 165 | 20.3 | 62.2 | 0.0150 |
| Sunday | 186 | 19.5 | 63.5 | 0.0099 |

- Tests/day: mean=76, min=2, max=134
- IPs/day: mean=28

---

## Path Quality

**Reachability** — the share of traceroutes reaching the destination AS. Not packet loss: a test can show zero loss yet stop short, because middleboxes drop traceroute probes while forwarding real traffic.

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$ — measured path distance over the school-to-server great-circle distance. $\rho = 1.0$ is direct; high values mean traffic physically travels much farther than it needs to, usually tromboning out of and back into the country, and that directly explains excess latency.

**Path stability** — how often a school→server pair keeps the same AS route. Generally desirable, though load balancing lowers it with nothing wrong.

### January 2025

Reachability is low at 64.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 64.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bcn01 | 5.3% | 57 |
| jnb01 | 64.1% | 3,516 |
| jnb02 | 74.4% | 363 |
| lhr04 | 0.0% | 1 |
| lhr07 | 0.0% | 1 |
| mpm02 | 71.4% | 91 |
| mrs01 | 0.0% | 1 |
| mrs02 | 0.0% | 2 |

The median detour ratio $\rho = 1.12$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 4.10$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=4.10, median=1.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bcn01 | 83.49 | 88.63 | 57 |
| jnb01 | 2.94 | 1.12 | 3,516 |
| jnb02 | 3.56 | 2.95 | 363 |
| lhr04 | 3.01 | 3.01 | 1 |
| lhr07 | 1.00 | 1.00 | 1 |
| mpm02 | 1.17 | 1.07 | 91 |
| mrs01 | 1.06 | 1.06 | 1 |
| mrs02 | 1.18 | 1.18 | 2 |

Path stability is high: 98.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.01. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 139
- Mean distinct AS paths per flow: 1.01
- Flows with a single stable path: 98.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 987 / 4,032 measurements have a reverse traceroute (24.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 2.9

### February 2025

Reachability is low at 62.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 62.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bcn01 | 53.2% | 203 |
| ber02 | 100.0% | 3 |
| jnb01 | 61.9% | 12,258 |
| jnb02 | 67.4% | 815 |
| mpm02 | 63.2% | 399 |
| mrs01 | 0.0% | 6 |
| mrs02 | 50.0% | 12 |
| mrs04 | 0.0% | 5 |

The median detour ratio $\rho = 1.12$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.57$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.57, median=1.12
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bcn01 | 67.75 | 79.40 | 203 |
| ber02 | 27.69 | 26.20 | 3 |
| jnb01 | 1.55 | 1.12 | 12,258 |
| jnb02 | 2.24 | 2.90 | 815 |
| mpm02 | 1.19 | 1.07 | 399 |
| mrs01 | 1.06 | 1.06 | 6 |
| mrs02 | 2.68 | 2.66 | 12 |
| mrs04 | 3.76 | 4.42 | 5 |

Path stability is high: 92.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 300
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,736 / 13,701 measurements have a reverse traceroute (20.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 2.9

### March 2025

Reachability is low at 59.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 59.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 35 |
| ams11 | 100.0% | 10 |
| doh02 | 100.0% | 17 |
| jnb01 | 59.0% | 17,520 |
| jnb02 | 59.3% | 887 |
| mpm02 | 56.8% | 572 |
| oma02 | 100.0% | 63 |
| waw02 | 0.0% | 12 |

The median detour ratio $\rho = 1.46$ indicates moderate routing inefficiency. Typical paths are about 46\% longer than the geographic optimum.

The mean is $\rho = 2.59$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.59, median=1.46
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.23 | 1.24 | 35 |
| ams11 | 1.24 | 1.24 | 10 |
| doh02 | 1.00 | 1.00 | 17 |
| jnb01 | 2.64 | 2.26 | 17,520 |
| jnb02 | 2.50 | 1.03 | 887 |
| mpm02 | 1.32 | 1.07 | 572 |
| oma02 | 1.00 | 1.00 | 63 |
| waw02 | 1.13 | 1.13 | 12 |

Path stability is high: 92.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.09. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 332
- Mean distinct AS paths per flow: 1.09
- Flows with a single stable path: 92.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 2,486 / 19,116 measurements have a reverse traceroute (13.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 2.8

### April 2025

Reachability is low at 47.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 47.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bom02 | 0.0% | 38 |
| bom04 | 0.0% | 78 |
| cmh02 | 100.0% | 1 |
| dub01 | 100.0% | 35 |
| jnb01 | 47.6% | 9,967 |
| jnb02 | 49.1% | 385 |
| lhr04 | 100.0% | 3 |
| mpm02 | 53.9% | 297 |
| ord02 | 100.0% | 1 |

The median detour ratio $\rho = 1.04$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 2.01$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=2.01, median=1.04
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bom02 | 1.00 | 1.00 | 38 |
| bom04 | 1.00 | 1.00 | 78 |
| cmh02 | 1.00 | 1.00 | 1 |
| dub01 | 2.97 | 2.97 | 35 |
| jnb01 | 1.93 | 1.04 | 9,967 |
| jnb02 | 1.55 | 1.03 | 385 |
| lhr04 | 1.00 | 1.00 | 3 |
| mpm02 | 5.42 | 1.07 | 297 |
| ord02 | 1.08 | 1.08 | 1 |

Path stability is high: 96.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.04. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 251
- Mean distinct AS paths per flow: 1.04
- Flows with a single stable path: 96.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,105 / 10,805 measurements have a reverse traceroute (10.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.8, reverse: 2.8

### May 2025

Reachability is low at 49.9%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 49.9% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dub01 | 100.0% | 46 |
| fra03 | 100.0% | 13 |
| fra08 | 100.0% | 2 |
| jnb01 | 48.7% | 13,472 |
| jnb02 | 54.4% | 1,987 |
| lhr04 | 100.0% | 60 |
| lhr07 | 100.0% | 38 |
| mpm02 | 48.7% | 483 |
| oma02 | 100.0% | 5 |

The median detour ratio $\rho = 1.04$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.38, median=1.04
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dub01 | 2.50 | 2.52 | 46 |
| fra03 | 1.72 | 1.72 | 13 |
| fra08 | 1.17 | 1.17 | 2 |
| jnb01 | 1.33 | 1.04 | 13,472 |
| jnb02 | 1.31 | 1.03 | 1,987 |
| lhr04 | 2.95 | 3.02 | 60 |
| lhr07 | 1.26 | 1.01 | 38 |
| mpm02 | 2.63 | 1.07 | 483 |
| oma02 | 1.00 | 1.00 | 5 |

Path stability is high: 95.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 325
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,087 / 16,106 measurements have a reverse traceroute (6.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.8

### June 2025

Reachability is low at 58.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 58.5% | 14,118 |
| jnb02 | 56.2% | 2,029 |
| mpm02 | 57.3% | 389 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.43, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.44 | 1.03 | 14,118 |
| jnb02 | 1.39 | 1.03 | 2,029 |
| mpm02 | 1.14 | 1.10 | 389 |

Path stability is high: 93.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.07. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 283
- Mean distinct AS paths per flow: 1.07
- Flows with a single stable path: 93.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,905 / 16,536 measurements have a reverse traceroute (11.5%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.7

### July 2025

Reachability is low at 55.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 55.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 56.1% | 10,991 |
| jnb02 | 54.4% | 1,554 |
| mpm02 | 54.3% | 394 |

The median detour ratio $\rho = 1.06$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.24, median=1.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.18 | 1.09 | 10,991 |
| jnb02 | 1.33 | 1.03 | 1,554 |
| mpm02 | 2.64 | 1.10 | 394 |

Path stability is high: 94.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.06. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 301
- Mean distinct AS paths per flow: 1.06
- Flows with a single stable path: 94.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 1,343 / 12,939 measurements have a reverse traceroute (10.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.7

### August 2025

Reachability is low at 60.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 60.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| dub01 | 100.0% | 3 |
| jnb01 | 60.3% | 6,154 |
| jnb02 | 58.1% | 861 |
| lhr04 | 0.0% | 1 |
| mad04 | 100.0% | 1 |
| mad06 | 100.0% | 2 |
| mpm02 | 58.1% | 241 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.49, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| dub01 | 503.89 | 501.23 | 3 |
| jnb01 | 1.28 | 1.03 | 6,154 |
| jnb02 | 1.31 | 1.03 | 861 |
| lhr04 | 12.68 | 12.68 | 1 |
| mad04 | 3.29 | 3.29 | 1 |
| mad06 | 3.18 | 3.18 | 2 |
| mpm02 | 1.12 | 1.10 | 241 |

Path stability is high: 91.2% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 226
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 91.2%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 815 / 7,263 measurements have a reverse traceroute (11.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.7, reverse: 2.7

### September 2025

Reachability is low at 52.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 52.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 52.8% | 3,417 |
| jnb02 | 49.1% | 283 |
| mpm02 | 44.2% | 120 |
| nuq04 | 0.0% | 1 |
| nuq08 | 0.0% | 1 |

The median detour ratio $\rho = 1.06$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.39, median=1.06
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 1.39 | 1.06 | 3,417 |
| jnb02 | 1.39 | 1.03 | 283 |
| mpm02 | 1.23 | 1.10 | 120 |
| nuq04 | 2.68 | 2.68 | 1 |
| nuq08 | 2.56 | 2.56 | 1 |

Path stability is high: 97.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.03. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 159
- Mean distinct AS paths per flow: 1.03
- Flows with a single stable path: 97.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 462 / 3,822 measurements have a reverse traceroute (12.1%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.6, reverse: 2.7

### October 2025

Reachability is low at 46.3%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 46.3% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| bru04 | 0.0% | 1 |
| bru07 | 0.0% | 1 |
| jnb01 | 45.8% | 4,135 |
| jnb02 | 47.2% | 579 |
| lax04 | 100.0% | 18 |
| lax06 | 100.0% | 17 |
| lax10 | 100.0% | 3 |
| lga04 | 0.0% | 1 |
| lga08 | 0.0% | 1 |
| mpm02 | 42.3% | 156 |
| oma02 | 100.0% | 2 |

The median detour ratio $\rho = 1.04$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.47, median=1.04
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| bru04 | 1.02 | 1.02 | 1 |
| bru07 | 1.02 | 1.02 | 1 |
| jnb01 | 1.50 | 1.06 | 4,135 |
| jnb02 | 1.28 | 1.03 | 579 |
| lax04 | 1.08 | 1.08 | 18 |
| lax06 | 1.55 | 1.58 | 17 |
| lax10 | 1.08 | 1.08 | 3 |
| lga04 | 1.91 | 1.91 | 1 |
| lga08 | 1.23 | 1.23 | 1 |
| mpm02 | 1.28 | 1.10 | 156 |
| oma02 | 1.30 | 1.30 | 2 |

Path stability is high: 86.3% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.15. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 183
- Mean distinct AS paths per flow: 1.15
- Flows with a single stable path: 86.3%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 463 / 4,914 measurements have a reverse traceroute (9.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.6, reverse: 2.9

### November 2025

Reachability is low at 42.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 42.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 40.6% | 3,470 |
| jnb02 | 53.7% | 477 |
| mpm02 | 42.9% | 161 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 5.30$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=5.30, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 5.40 | 1.03 | 3,470 |
| jnb02 | 5.88 | 1.03 | 477 |
| mpm02 | 1.24 | 1.01 | 161 |

Path stability is high: 95.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.05. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 158
- Mean distinct AS paths per flow: 1.05
- Flows with a single stable path: 95.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 418 / 4,108 measurements have a reverse traceroute (10.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.5

### December 2025

Reachability is low at 33.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 33.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 30.0% | 1,873 |
| jnb02 | 57.9% | 278 |
| mpm02 | 28.9% | 45 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 6.84$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=6.84, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 6.94 | 1.03 | 1,873 |
| jnb02 | 6.87 | 1.03 | 278 |
| mpm02 | 2.75 | 1.01 | 45 |

Path stability is high: 90.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.10. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 115
- Mean distinct AS paths per flow: 1.10
- Flows with a single stable path: 90.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 240 / 2,196 measurements have a reverse traceroute (10.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 1.5, reverse: 2.2

### January 2026

Reachability is low at 35.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 35.6% | 2,562 |
| jnb02 | 35.0% | 357 |
| mpm02 | 36.8% | 117 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 8.52$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=8.52, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 8.44 | 1.03 | 2,562 |
| jnb02 | 9.67 | 1.03 | 357 |
| mpm02 | 6.86 | 1.10 | 117 |

Path stability is high: 87.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.13. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 182
- Mean distinct AS paths per flow: 1.13
- Flows with a single stable path: 87.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 151 / 3,036 measurements have a reverse traceroute (5.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.4

### February 2026

Reachability is low at 38.6%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 38.6% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 39.1% | 3,720 |
| jnb02 | 36.9% | 544 |
| mpm02 | 34.2% | 161 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 14.58$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=14.58, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 15.14 | 1.03 | 3,720 |
| jnb02 | 14.69 | 1.03 | 544 |
| mpm02 | 1.15 | 1.01 | 161 |

Path stability is high: 83.8% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.21. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 210
- Mean distinct AS paths per flow: 1.21
- Flows with a single stable path: 83.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 0 / 4,425 measurements have a reverse traceroute (0.0%)

### March 2026

Reachability is low at 41.8%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 41.8% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 41.8% | 3,752 |
| jnb02 | 42.8% | 449 |
| lhe152605 | 0.0% | 2 |
| mpm02 | 30.4% | 23 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 18.07$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=18.07, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 17.25 | 1.03 | 3,752 |
| jnb02 | 25.88 | 1.03 | 449 |
| lhe152605 | 2.44 | 2.44 | 2 |
| mpm02 | 1.08 | 1.10 | 23 |

Path stability is high: 90.6% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.14. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 235
- Mean distinct AS paths per flow: 1.14
- Flows with a single stable path: 90.6%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 34 / 4,226 measurements have a reverse traceroute (0.8%)

### April 2026

Reachability is low at 36.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 36.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 36.3% | 2,409 |
| jnb02 | 32.2% | 118 |
| lhe152605 | 0.0% | 1 |
| mpm02 | 36.8% | 19 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 15.87$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.87, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 16.01 | 1.03 | 2,409 |
| jnb02 | 14.63 | 1.03 | 118 |
| lhe152605 | 2.44 | 2.44 | 1 |
| mpm02 | 6.12 | 1.10 | 19 |

Path stability is high: 94.5% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.08. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 146
- Mean distinct AS paths per flow: 1.08
- Flows with a single stable path: 94.5%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 234 / 2,547 measurements have a reverse traceroute (9.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 1.7, reverse: 2.2

### May 2026

Reachability is low at 41.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 41.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| ams05 | 100.0% | 3 |
| ams15830 | 100.0% | 1 |
| ams396982 | 100.0% | 2 |
| cpt01 | 0.0% | 1 |
| dub01 | 100.0% | 24 |
| jnb01 | 39.9% | 2,178 |
| jnb02 | 42.9% | 310 |
| lhr04 | 100.0% | 2 |
| lhr07 | 100.0% | 1 |
| mil06 | 0.0% | 1 |
| mil07 | 100.0% | 1 |
| mpm02 | 13.4% | 82 |
| oma396982 | 100.0% | 4 |
| yyz04 | 75.0% | 4 |
| yyz06 | 100.0% | 1 |
| zrh02 | 100.0% | 33 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 16.75$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.75, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| ams05 | 1.73 | 1.05 | 3 |
| ams15830 | 1425.71 | 1425.71 | 1 |
| ams396982 | 1.05 | 1.05 | 2 |
| cpt01 | 1.30 | 1.30 | 1 |
| dub01 | 2.27 | 2.27 | 24 |
| jnb01 | 16.31 | 1.03 | 2,178 |
| jnb02 | 18.92 | 1.03 | 310 |
| lhr04 | 108.36 | 108.36 | 2 |
| lhr07 | 1.01 | 1.01 | 1 |
| mil06 | 3.73 | 3.73 | 1 |
| mil07 | 1.19 | 1.19 | 1 |
| mpm02 | 7.79 | 1.01 | 82 |
| oma396982 | 1.31 | 1.31 | 4 |
| yyz04 | 82.11 | 82.12 | 4 |
| yyz06 | 3.20 | 3.20 | 1 |
| zrh02 | 8.68 | 8.68 | 33 |

Path stability is high: 85.9% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.17. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 177
- Mean distinct AS paths per flow: 1.17
- Flows with a single stable path: 85.9%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 185 / 2,648 measurements have a reverse traceroute (7.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.0, reverse: 2.3

### June 2026

Reachability is low at 35.5%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 35.5% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 36.1% | 2,164 |
| jnb02 | 37.4% | 372 |
| mpm02 | 13.0% | 92 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 22.05$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=22.05, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 21.79 | 1.03 | 2,164 |
| jnb02 | 25.97 | 1.03 | 372 |
| mpm02 | 12.35 | 1.01 | 92 |

Path stability is high: 92.4% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.12. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 157
- Mean distinct AS paths per flow: 1.12
- Flows with a single stable path: 92.4%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 194 / 2,628 measurements have a reverse traceroute (7.4%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.5

### July 2026

Reachability is low at 34.7%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 34.7% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 34.9% | 1,821 |
| jnb02 | 15.4% | 13 |
| jnb03 | 37.7% | 310 |
| mpm02 | 16.7% | 66 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 16.59$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=16.59, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 17.03 | 1.03 | 1,821 |
| jnb02 | 1.26 | 1.03 | 13 |
| jnb03 | 16.02 | 1.03 | 310 |
| mpm02 | 10.14 | 1.08 | 66 |

Path stability is high: 83.7% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.20. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 147
- Mean distinct AS paths per flow: 1.20
- Flows with a single stable path: 83.7%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 197 / 2,210 measurements have a reverse traceroute (8.9%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.3, reverse: 2.5

### August 2026

Reachability is low at 55.0%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 55.0% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 100.0% | 1 |
| jnb01 | 55.2% | 2,465 |
| jnb03 | 55.0% | 362 |
| mpm02 | 49.5% | 97 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.34, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 1.22 | 1.22 | 1 |
| jnb01 | 1.24 | 1.03 | 2,465 |
| jnb03 | 1.66 | 1.03 | 362 |
| mpm02 | 2.65 | 1.08 | 97 |

Path stability is high: 84.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.18. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 163
- Mean distinct AS paths per flow: 1.18
- Flows with a single stable path: 84.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 517 / 2,925 measurements have a reverse traceroute (17.7%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.2, reverse: 2.2

### September 2026

Reachability is low at 41.4%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 41.4% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 41.2% | 2,501 |
| jnb03 | 45.6% | 366 |
| mpm02 | 29.7% | 101 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 7.51$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=7.51, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 7.87 | 1.03 | 2,501 |
| jnb03 | 6.04 | 1.03 | 366 |
| mpm02 | 3.96 | 1.10 | 101 |

Path stability is moderate: 59.8% of flows use a single AS path, with an average of 1.57 distinct paths per flow. Some churn in routing paths may reflect load balancing or peering changes.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 184
- Mean distinct AS paths per flow: 1.57
- Flows with a single stable path: 59.8%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 511 / 2,968 measurements have a reverse traceroute (17.2%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.1, reverse: 2.4

### October 2026

Reachability is low at 30.2%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 30.2% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| jnb01 | 29.1% | 2,312 |
| jnb03 | 39.5% | 344 |
| mpm02 | 22.8% | 101 |

The median detour ratio $\rho = 1.03$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

The mean is $\rho = 15.39$, far above the median: a minority of paths are far more circuitous than the typical route. Read the per-server medians below rather than the means.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=15.39, median=1.03
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| jnb01 | 15.74 | 1.03 | 2,312 |
| jnb03 | 15.29 | 1.03 | 344 |
| mpm02 | 7.70 | 1.10 | 101 |

Path stability is high: 80.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.21. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 150
- Mean distinct AS paths per flow: 1.21
- Flows with a single stable path: 80.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 518 / 2,757 measurements have a reverse traceroute (18.8%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 1.7, reverse: 2.2

### November 2026

Reachability is low at 58.1%. More than a quarter of traceroutes fail to reach the destination AS. This is a significant signal that warrants investigation of routing or firewall policies on affected server paths.

**Reachability:** 58.1% of traceroutes reach the destination ASN

| Server | Reachability | n |
|---|---|---|
| cpt01 | 50.8% | 61 |
| jnb01 | 60.0% | 2,265 |
| jnb03 | 47.5% | 316 |
| mpm02 | 42.9% | 35 |

The median detour ratio $\rho = 1.04$ is close to the theoretical minimum of 1.0, suggesting that typical school traffic follows geographically efficient routes.

**Geographic Detour Ratio** (path distance / great-circle distance):

- Overall: mean=1.29, median=1.04
- A ratio of 1.0 = perfectly direct; higher = more circuitous routing

| Server | Mean Detour | Median Detour | n |
|---|---|---|---|
| cpt01 | 3.05 | 3.29 | 61 |
| jnb01 | 1.18 | 1.03 | 2,265 |
| jnb03 | 1.60 | 1.08 | 316 |
| mpm02 | 2.75 | 1.07 | 35 |

Path stability is high: 90.0% of school-server flows use a single consistent AS path, and the mean number of distinct paths per flow is 1.11. Stable routing simplifies troubleshooting and suggests well-established peering relationships.

**Path Stability** (school→server flows with $\geq 3$ tests):

- Flows analyzed: 170
- Mean distinct AS paths per flow: 1.11
- Flows with a single stable path: 90.0%

**Reverse Path** (school → server, from Reverse Traceroute) — the opposite direction to everything above, available for a subset only. A low match rate is normal: routing is commonly asymmetric, which is why findings above need not hold for traffic leaving the school.

- 483 / 2,677 measurements have a reverse traceroute (18.0%)
- Forward/reverse AS path match: 0.0%
- Mean forward AS length: 2.3, reverse: 2.2

---

## RTT Decomposition

RTT decomposition attributes total round-trip latency to individual transit autonomous systems and countries by computing the incremental delay added at each hop. This pinpoints which network operators or geographic segments contribute the most to observed latency. The detour ratio $\rho = d_{\text{path}} / d_{\text{gc}}$ (path distance over great-circle distance) contextualises whether latency stems from physical distance or routing inefficiency.

### January 2025

The single largest RTT contributor is **AS2018**, adding a mean of **11.3 ms** per traceroute (44.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 11.3 | 1.9 | 44.2% | 3,516 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.8 | 8.0 | 41.8% | 2,815 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 1,526 |
| [AS37662](https://asrank.caida.org/asns/37662) | 8.0 | 7.7 | 38.2% | 977 |
| [AS14988](https://asrank.caida.org/asns/14988) | 21.2 | 16.7 | 30.6% | 526 |
| [AS30844](https://asrank.caida.org/asns/30844) | 8.6 | 8.5 | 96.7% | 113 |
| [AS327776](https://asrank.caida.org/asns/327776) | 0.6 | 0.0 | 6.6% | 103 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.0 | 6.9 | 26.2% | 91 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.3 | 6.9% | 91 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.0 | 0.1% | 62 |

By country, **ZA** contributes the most to RTT with a mean of 4.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.4 | 0.9 | 15,478 |
| BW | 1.8 | 0.3 | 9,272 |
| MZ | 5.6 | 4.5 | 182 |
| DE | 6.3 | 0.0 | 180 |
| US | 28.6 | 0.2 | 162 |
| ES | 5.8 | 1.1 | 127 |
| us | 13.1 | 12.2 | 108 |
| fr | 6.7 | 6.6 | 54 |

### February 2025

The single largest RTT contributor is **AS2018**, adding a mean of **8.8 ms** per traceroute (40.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 8.8 | 2.0 | 40.1% | 12,238 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.0 | 8.0 | 40.1% | 10,455 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 4,982 |
| [AS37662](https://asrank.caida.org/asns/37662) | 9.2 | 8.0 | 36.1% | 2,451 |
| [AS14988](https://asrank.caida.org/asns/14988) | 24.7 | 17.0 | 46.2% | 1,738 |
| [AS30844](https://asrank.caida.org/asns/30844) | 42.9 | 55.2 | 57.3% | 432 |
| [AS36994](https://asrank.caida.org/asns/36994) | 10.4 | 6.8 | 31.3% | 395 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 7.2% | 395 |
| [AS14593](https://asrank.caida.org/asns/14593) | 7.2 | 2.9 | 5.5% | 337 |
| [AS5713](https://asrank.caida.org/asns/5713) | 15.0 | 6.7 | 68.3% | 239 |

By country, **ZA** contributes the most to RTT with a mean of 4.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.0 | 0.8 | 54,340 |
| BW | 2.1 | 0.4 | 31,844 |
| KE | 5.6 | 2.0 | 1,113 |
| ES | 2.7 | 0.4 | 802 |
| MZ | 6.3 | 5.7 | 794 |
| FR | 5.2 | 0.7 | 85 |
| DE | 3.6 | 0.0 | 9 |
| US | 0.0 | 0.0 | 3 |

### March 2025

The single largest RTT contributor is **AS2018**, adding a mean of **8.9 ms** per traceroute (40.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 8.9 | 1.8 | 40.4% | 17,437 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.8 | 7.6 | 37.6% | 13,984 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 6,815 |
| [AS14988](https://asrank.caida.org/asns/14988) | 24.8 | 14.4 | 51.1% | 2,376 |
| [AS37662](https://asrank.caida.org/asns/37662) | 12.2 | 7.0 | 24.4% | 627 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.3 | 2.3 | 7.4% | 568 |
| [AS36994](https://asrank.caida.org/asns/36994) | 10.3 | 6.7 | 25.8% | 445 |
| [AS30844](https://asrank.caida.org/asns/30844) | 28.3 | 8.3 | 68.9% | 369 |
| [AS5713](https://asrank.caida.org/asns/5713) | 10.3 | 6.7 | 57.7% | 314 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4.0 | 0.1 | 2.9% | 226 |

By country, **ZA** contributes the most to RTT with a mean of 3.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.7 | 0.8 | 74,004 |
| BW | 2.3 | 0.3 | 37,582 |
| MZ | 5.8 | 2.4 | 1,013 |
| KE | 4.9 | 0.4 | 693 |
| DE | 56.5 | 14.0 | 164 |
| NL | 0.8 | 0.0 | 134 |
| ZW | 0.0 | 0.0 | 86 |
| US | 8.6 | 0.4 | 41 |

### April 2025

The single largest RTT contributor is **AS2018**, adding a mean of **8.4 ms** per traceroute (39.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 8.4 | 1.8 | 39.7% | 9,891 |
| [AS37678](https://asrank.caida.org/asns/37678) | 11.2 | 8.3 | 42.3% | 5,853 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 3,064 |
| [AS14988](https://asrank.caida.org/asns/14988) | 26.1 | 23.5 | 53.5% | 571 |
| [AS5713](https://asrank.caida.org/asns/5713) | 7.8 | 7.0 | 69.7% | 538 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.2 | 0.2 | 0.9% | 298 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.3 | 8.2% | 295 |
| [AS37662](https://asrank.caida.org/asns/37662) | 7.2 | 7.7 | 27.8% | 275 |
| [AS30844](https://asrank.caida.org/asns/30844) | 9.4 | 8.3 | 73.3% | 232 |
| [AS36994](https://asrank.caida.org/asns/36994) | 12.5 | 7.0 | 31.3% | 192 |

By country, **ZA** contributes the most to RTT with a mean of 3.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.6 | 0.8 | 42,755 |
| BW | 1.7 | 0.1 | 11,416 |
| MZ | 6.2 | 2.4 | 491 |
| GB | 1.7 | 0.4 | 304 |
| IN | 8.2 | 0.9 | 232 |
| IE | 1.6 | 0.3 | 135 |
| ZW | 0.5 | 0.5 | 86 |
| DE | 15.5 | 0.0 | 7 |

### May 2025

The single largest RTT contributor is **AS2018**, adding a mean of **5.4 ms** per traceroute (25.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.4 | 1.7 | 25.9% | 13,327 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.3 | 8.1 | 39.8% | 7,637 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 4,458 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.6 | 2.6 | 18.3% | 1,983 |
| [AS14988](https://asrank.caida.org/asns/14988) | 27.7 | 20.5 | 52.1% | 1,087 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.2 | 0.3 | 0.9% | 673 |
| [AS30844](https://asrank.caida.org/asns/30844) | 10.4 | 11.9 | 39.0% | 570 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.1 | 7.1% | 480 |
| [AS5713](https://asrank.caida.org/asns/5713) | 5.5 | 5.2 | 26.4% | 362 |
| [AS37662](https://asrank.caida.org/asns/37662) | 6.0 | 6.7 | 20.3% | 329 |

By country, **ZA** contributes the most to RTT with a mean of 2.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.4 | 0.8 | 64,122 |
| BW | 3.1 | 0.0 | 10,456 |
| MZ | 4.3 | 2.3 | 725 |
| GB | 1.9 | 0.2 | 705 |
| ZW | 0.5 | 0.5 | 198 |
| IE | 4.8 | 0.2 | 110 |
| DE | 21.0 | 0.9 | 49 |
| FI | 0.0 | 0.0 | 26 |

### June 2025

The single largest RTT contributor is **AS2018**, adding a mean of **6.9 ms** per traceroute (31.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 6.9 | 5.4 | 31.8% | 14,029 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.2 | 7.7 | 40.7% | 9,119 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 5,230 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.2 | 2.5 | 16.6% | 2,015 |
| [AS14988](https://asrank.caida.org/asns/14988) | 13.1 | 8.3 | 29.7% | 1,587 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.2 | 0.2 | 0.9% | 654 |
| [AS5713](https://asrank.caida.org/asns/5713) | 5.6 | 5.7 | 39.4% | 398 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 7.2% | 387 |
| [AS36994](https://asrank.caida.org/asns/36994) | 10.9 | 7.5 | 33.7% | 384 |
| [AS33763](https://asrank.caida.org/asns/33763) | 49.7 | 30.0 | 144.1% | 269 |

By country, **ZA** contributes the most to RTT with a mean of 3.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.0 | 0.8 | 64,293 |
| BW | 2.0 | 0.0 | 20,280 |
| MZ | 2.2 | 2.2 | 387 |

### July 2025

The single largest RTT contributor is **AS2018**, adding a mean of **9.5 ms** per traceroute (47.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 9.5 | 4.3 | 47.9% | 10,945 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.4 | 7.6 | 39.3% | 6,717 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 3,037 |
| [AS14988](https://asrank.caida.org/asns/14988) | 9.4 | 7.9 | 27.4% | 1,615 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.4 | 2.5 | 18.3% | 1,538 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.3 | 1.1% | 773 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 6.6% | 394 |
| [AS5713](https://asrank.caida.org/asns/5713) | 5.6 | 5.3 | 49.4% | 389 |
| [AS36994](https://asrank.caida.org/asns/36994) | 11.8 | 10.8 | 34.4% | 363 |
| [AS33763](https://asrank.caida.org/asns/33763) | 45.0 | 29.0 | 137.8% | 268 |

By country, **ZA** contributes the most to RTT with a mean of 3.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.2 | 0.8 | 58,425 |
| BW | 1.9 | 0.0 | 8,229 |
| MZ | 2.2 | 2.2 | 394 |
| MU | 13.4 | 13.4 | 3 |

### August 2025

The single largest RTT contributor is **AS2018**, adding a mean of **5.6 ms** per traceroute (28.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.6 | 2.0 | 28.2% | 6,111 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.4 | 7.5 | 41.2% | 4,177 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 2,263 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.4 | 2.1 | 19.4% | 858 |
| [AS14988](https://asrank.caida.org/asns/14988) | 9.9 | 7.9 | 35.4% | 846 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.3 | 1.4% | 363 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 7.3% | 240 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8.9 | 7.3 | 29.4% | 189 |
| [AS5713](https://asrank.caida.org/asns/5713) | 8.1 | 5.2 | 42.4% | 130 |
| [AS33763](https://asrank.caida.org/asns/33763) | 20.6 | 11.5 | 73.7% | 117 |

By country, **ZA** contributes the most to RTT with a mean of 2.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.4 | 0.7 | 32,880 |
| BW | 1.7 | 0.0 | 4,851 |
| MZ | 2.2 | 2.1 | 240 |
| ES | 1.3 | 0.5 | 20 |
| RO | 17.3 | 4.6 | 8 |
| GB | 2.0 | 0.9 | 8 |
| IE | 0.2 | 0.2 | 6 |
| KE | 0.6 | 0.6 | 2 |

### September 2025

The single largest RTT contributor is **AS2018**, adding a mean of **5.1 ms** per traceroute (25.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.1 | 1.6 | 25.4% | 3,395 |
| [AS37678](https://asrank.caida.org/asns/37678) | 7.8 | 7.4 | 38.8% | 2,142 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 1,055 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.2 | 2.1 | 21.5% | 282 |
| [AS14988](https://asrank.caida.org/asns/14988) | 22.3 | 8.3 | 69.5% | 265 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.3 | 0.3 | 1.3% | 180 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 7.9% | 120 |
| [AS33763](https://asrank.caida.org/asns/33763) | 6.9 | 6.7 | 26.9% | 77 |
| [AS30844](https://asrank.caida.org/asns/30844) | 14.8 | 11.9 | 24.1% | 72 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.6 | 7.2 | 27.8% | 71 |

By country, **ZA** contributes the most to RTT with a mean of 2.3 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.3 | 0.7 | 15,855 |
| BW | 2.5 | 0.0 | 2,826 |
| MZ | 2.2 | 2.2 | 120 |
| US | 0.5 | 0.6 | 7 |
| ZW | 0.0 | 0.0 | 1 |

### October 2025

The single largest RTT contributor is **AS2018**, adding a mean of **5.6 ms** per traceroute (28.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.6 | 1.6 | 28.0% | 4,088 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.2 | 7.5 | 39.4% | 2,375 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 1,037 |
| [AS15169](https://asrank.caida.org/asns/15169) | 5.3 | 2.0 | 24.3% | 577 |
| [AS14988](https://asrank.caida.org/asns/14988) | 12.6 | 8.0 | 36.1% | 417 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 6.8% | 154 |
| [AS33763](https://asrank.caida.org/asns/33763) | 23.5 | 6.8 | 90.0% | 142 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.5 | 0.3 | 2.0% | 130 |
| [AS30844](https://asrank.caida.org/asns/30844) | 21.0 | 12.0 | 26.1% | 94 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.5 | 7.5 | 23.1% | 87 |

By country, **ZA** contributes the most to RTT with a mean of 2.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 2.9 | 0.8 | 17,304 |
| BW | 2.2 | 0.0 | 4,342 |
| US | 4.7 | 0.0 | 227 |
| MZ | 2.2 | 2.1 | 154 |
| ZW | 0.0 | 0.0 | 11 |
| DE | 0.3 | 0.0 | 6 |
| NL | 0.0 | 0.0 | 3 |
| GB | 0.3 | 0.2 | 3 |

### November 2025

The single largest RTT contributor is **AS2018**, adding a mean of **4.9 ms** per traceroute (25.0% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.9 | 1.4 | 25.0% | 3,445 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.0 | 7.1 | 33.2% | 1,444 |
| [AS15169](https://asrank.caida.org/asns/15169) | 3.9 | 2.0 | 17.1% | 473 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2.1 | 0.3 | 8.7% | 396 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 382 |
| [AS14988](https://asrank.caida.org/asns/14988) | 18.0 | 8.1 | 56.8% | 343 |
| [AS33763](https://asrank.caida.org/asns/33763) | 7.2 | 6.5 | 30.1% | 168 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.1 | 7.0% | 159 |
| [AS36994](https://asrank.caida.org/asns/36994) | 9.4 | 7.3 | 25.3% | 104 |
| [AS37395](https://asrank.caida.org/asns/37395) | 21.5 | 12.7 | 173.8% | 62 |

By country, **ZA** contributes the most to RTT with a mean of 3.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 3.1 | 0.8 | 14,394 |
| BW | 3.6 | 0.0 | 2,198 |
| MZ | 2.2 | 2.1 | 159 |
| US | 27.6 | 25.4 | 151 |
| NA | 0.4 | 0.4 | 1 |

### December 2025

The single largest RTT contributor is **AS2018**, adding a mean of **5.4 ms** per traceroute (28.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.4 | 1.5 | 28.9% | 1,862 |
| [AS37678](https://asrank.caida.org/asns/37678) | 11.3 | 7.1 | 49.0% | 589 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.8 | 2.1 | 55.0% | 277 |
| [AS14593](https://asrank.caida.org/asns/14593) | 0.6 | 0.3 | 2.8% | 277 |
| [AS14988](https://asrank.caida.org/asns/14988) | 47.3 | 8.1 | 53.6% | 92 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 84 |
| [AS33763](https://asrank.caida.org/asns/33763) | 7.1 | 6.5 | 26.3% | 54 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.1 | 8.2% | 44 |
| [AS30844](https://asrank.caida.org/asns/30844) | 12.0 | 11.9 | 25.6% | 34 |
| [AS36994](https://asrank.caida.org/asns/36994) | 13.5 | 7.1 | 29.3% | 30 |

By country, **ZA** contributes the most to RTT with a mean of 5.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 5.7 | 0.4 | 7,662 |
| BW | 7.5 | 0.1 | 702 |
| US | 28.1 | 26.7 | 113 |
| MZ | 2.1 | 2.1 | 44 |
| DE | 19.3 | 19.3 | 2 |
| FR | 0.1 | 0.1 | 1 |

### January 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.8 ms** per traceroute (30.1% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.8 | 2.0 | 30.1% | 2,534 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.7 | 7.2 | 38.8% | 766 |
| [AS14593](https://asrank.caida.org/asns/14593) | 68.6 | 0.3 | 284.6% | 447 |
| [AS15169](https://asrank.caida.org/asns/15169) | 31.0 | 2.4 | 128.3% | 354 |
| [AS33763](https://asrank.caida.org/asns/33763) | 8.8 | 6.7 | 45.7% | 139 |
| [AS14988](https://asrank.caida.org/asns/14988) | 45.4 | 18.9 | 122.2% | 133 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.1 | 2.1 | 7.1% | 117 |
| [AS30844](https://asrank.caida.org/asns/30844) | 11.7 | 11.8 | 27.9% | 111 |
| [AS36994](https://asrank.caida.org/asns/36994) | 32.0 | 7.4 | 33.5% | 80 |
| [AS327999](https://asrank.caida.org/asns/327999) | 149.0 | 0.3 | 612.5% | 77 |

By country, **ZA** contributes the most to RTT with a mean of 8.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 8.0 | 0.8 | 10,446 |
| BW | 6.7 | 0.1 | 1,122 |
| US | 13.0 | 0.0 | 314 |
| MZ | 2.1 | 2.1 | 117 |
| FR | 10.3 | 1.6 | 13 |
| DE | 7.1 | 0.0 | 12 |

### February 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.0 ms** per traceroute (27.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.0 | 1.4 | 27.8% | 3,693 |
| [AS37678](https://asrank.caida.org/asns/37678) | 10.3 | 7.1 | 33.2% | 1,199 |
| [AS14593](https://asrank.caida.org/asns/14593) | 71.6 | 0.2 | 338.6% | 633 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.3 | 2.1 | 23.5% | 541 |
| [AS14988](https://asrank.caida.org/asns/14988) | 48.4 | 15.3 | 116.1% | 275 |
| [AS33763](https://asrank.caida.org/asns/33763) | 62.4 | 8.5 | 139.2% | 259 |
| [AS327999](https://asrank.caida.org/asns/327999) | 20.6 | 0.3 | 85.1% | 221 |
| [AS37223](https://asrank.caida.org/asns/37223) | 2.2 | 2.2 | 7.8% | 160 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 154 |
| [AS36994](https://asrank.caida.org/asns/36994) | 8.5 | 7.1 | 27.1% | 115 |

By country, **ZA** contributes the most to RTT with a mean of 7.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 7.1 | 0.8 | 14,447 |
| BW | 8.5 | 0.0 | 1,704 |
| US | 6.9 | 0.0 | 1,253 |
| MZ | 2.2 | 2.2 | 160 |

### March 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.3 ms** per traceroute (27.8% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.3 | 1.5 | 27.8% | 3,731 |
| [AS37678](https://asrank.caida.org/asns/37678) | 7.6 | 6.6 | 32.3% | 1,456 |
| [AS14593](https://asrank.caida.org/asns/14593) | 16.2 | 0.3 | 72.3% | 702 |
| [AS15169](https://asrank.caida.org/asns/15169) | 42.7 | 1.9 | 202.9% | 448 |
| [AS33763](https://asrank.caida.org/asns/33763) | 13.6 | 8.1 | 42.2% | 223 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 185 |
| [AS14988](https://asrank.caida.org/asns/14988) | 96.9 | 32.0 | 215.4% | 168 |
| [AS37187](https://asrank.caida.org/asns/37187) | 6.8 | 6.8 | 46.9% | 134 |
| [AS5713](https://asrank.caida.org/asns/5713) | 7.5 | 6.5 | 59.9% | 124 |
| [AS37014](https://asrank.caida.org/asns/37014) | 1.7 | 0.1 | 1.6% | 75 |

By country, **ZA** contributes the most to RTT with a mean of 4.4 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 4.4 | 0.8 | 15,212 |
| US | 5.9 | 0.0 | 1,594 |
| BW | 10.8 | 0.0 | 1,587 |
| MZ | 2.1 | 2.1 | 23 |
| PK | 26.0 | 3.2 | 10 |
| UZ | 2.0 | 0.3 | 8 |
| GB | 0.2 | 0.0 | 5 |
| DE | 0.0 | 0.0 | 3 |

### April 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.1 ms** per traceroute (25.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.1 | 1.5 | 25.7% | 2,397 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.6 | 7.8 | 52.8% | 1,320 |
| [AS14593](https://asrank.caida.org/asns/14593) | 91.6 | 0.3 | 409.1% | 380 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.3 | 2.0 | 41.1% | 117 |
| [AS33763](https://asrank.caida.org/asns/33763) | 8.9 | 8.4 | 35.1% | 97 |
| [AS14988](https://asrank.caida.org/asns/14988) | 51.1 | 32.0 | 149.0% | 84 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.0 | 0.0 | 0.0% | 67 |
| [AS5713](https://asrank.caida.org/asns/5713) | 13.6 | 7.3 | 67.8% | 28 |
| [AS37187](https://asrank.caida.org/asns/37187) | 4.7 | 7.4 | 17.3% | 21 |
| [AS36994](https://asrank.caida.org/asns/36994) | 23.8 | 7.2 | 30.1% | 19 |

By country, **ZA** contributes the most to RTT with a mean of 6.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 6.0 | 0.6 | 9,929 |
| BW | 5.9 | 0.8 | 1,323 |
| US | 5.3 | 0.0 | 786 |
| MZ | 2.1 | 2.2 | 19 |
| PK | 21.8 | 8.2 | 6 |
| UZ | 21.8 | 0.6 | 4 |
| FR | 18.9 | 18.9 | 1 |
| DE | 5.1 | 5.1 | 1 |

### May 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.9 ms** per traceroute (29.7% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.9 | 1.6 | 29.7% | 2,155 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.8 | 7.6 | 43.9% | 993 |
| [AS37187](https://asrank.caida.org/asns/37187) | 8.1 | 7.3 | 49.8% | 583 |
| [AS14593](https://asrank.caida.org/asns/14593) | 200.6 | 0.3 | 757.8% | 441 |
| [AS15169](https://asrank.caida.org/asns/15169) | 8.9 | 2.0 | 52.6% | 339 |
| [AS33763](https://asrank.caida.org/asns/33763) | 13.6 | 10.3 | 38.9% | 127 |
| [AS14988](https://asrank.caida.org/asns/14988) | 63.3 | 20.3 | 150.3% | 120 |
| [AS37223](https://asrank.caida.org/asns/37223) | 11.1 | 2.9 | 12.1% | 82 |
| [AS36994](https://asrank.caida.org/asns/36994) | 7.1 | 0.0 | 6.5% | 77 |
| [AS5713](https://asrank.caida.org/asns/5713) | 23.1 | 6.6 | 95.6% | 53 |

By country, **ZA** contributes the most to RTT with a mean of 11.9 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 11.9 | 0.8 | 10,116 |
| BW | 7.8 | 0.6 | 1,273 |
| US | 6.8 | 0.0 | 912 |
| GB | 3.6 | 0.2 | 166 |
| MZ | 10.4 | 2.8 | 88 |
| IE | 3.9 | 0.2 | 69 |
| CH | 0.9 | 0.0 | 64 |
| NL | 1.1 | 0.0 | 53 |

### June 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.3 ms** per traceroute (28.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.3 | 1.6 | 28.4% | 2,147 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.0 | 7.6 | 50.7% | 1,361 |
| [AS14593](https://asrank.caida.org/asns/14593) | 385.1 | 0.3 | 1803.5% | 479 |
| [AS15169](https://asrank.caida.org/asns/15169) | 113.6 | 2.0 | 576.1% | 369 |
| [AS33763](https://asrank.caida.org/asns/33763) | 13.0 | 8.8 | 38.6% | 201 |
| [AS14988](https://asrank.caida.org/asns/14988) | 45.0 | 16.8 | 153.3% | 125 |
| [AS37223](https://asrank.caida.org/asns/37223) | 18.6 | 2.7 | 15.7% | 92 |
| [AS36994](https://asrank.caida.org/asns/36994) | 5.9 | 0.0 | 2.9% | 81 |
| [AS37187](https://asrank.caida.org/asns/37187) | 8.9 | 7.3 | 54.7% | 81 |
| [AS5713](https://asrank.caida.org/asns/5713) | 8.8 | 6.3 | 50.2% | 71 |

By country, **ZA** contributes the most to RTT with a mean of 23.2 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 23.2 | 0.8 | 10,935 |
| BW | 7.2 | 0.5 | 899 |
| US | 8.0 | 0.0 | 890 |
| MZ | 16.6 | 2.6 | 103 |
| DE | 14.5 | 12.3 | 19 |
| FR | 14.7 | 17.7 | 12 |
| PT | 8.5 | 0.0 | 12 |
| NA | 0.0 | 0.0 | 1 |

### July 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.9 ms** per traceroute (25.2% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.9 | 1.5 | 25.2% | 1,813 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.6 | 7.3 | 47.9% | 910 |
| [AS37187](https://asrank.caida.org/asns/37187) | 8.2 | 6.8 | 50.4% | 579 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2161.3 | 0.3 | 10750.6% | 342 |
| [AS15169](https://asrank.caida.org/asns/15169) | 382.8 | 2.1 | 1884.8% | 318 |
| [AS33763](https://asrank.caida.org/asns/33763) | 9.0 | 6.9 | 31.1% | 172 |
| [AS14988](https://asrank.caida.org/asns/14988) | 63.6 | 12.1 | 314.0% | 134 |
| [AS37662](https://asrank.caida.org/asns/37662) | 12079.6 | 7.0 | 56819.5% | 114 |
| [AS37223](https://asrank.caida.org/asns/37223) | 11.9 | 2.3 | 11.9% | 66 |
| [AS36994](https://asrank.caida.org/asns/36994) | 10.0 | 7.1 | 16.1% | 65 |

By country, **ZA** contributes the most to RTT with a mean of 232.5 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 232.5 | 0.7 | 9,732 |
| BW | 10.0 | 0.1 | 925 |
| US | 9.3 | 0.0 | 611 |
| MZ | 10.4 | 1.9 | 76 |
| KE | 0.1 | 0.0 | 46 |
| DE | 14.8 | 15.4 | 12 |
| FR | 20.4 | 24.7 | 6 |
| PT | 16.1 | 0.0 | 5 |

### August 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.9 ms** per traceroute (27.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.9 | 1.2 | 27.4% | 2,466 |
| [AS23058](https://asrank.caida.org/asns/23058) | 9.5 | 7.0 | 60.5% | 892 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1.3 | 0.1 | 6.2% | 867 |
| [AS37678](https://asrank.caida.org/asns/37678) | 9.0 | 7.5 | 41.5% | 834 |
| [AS36963](https://asrank.caida.org/asns/36963) | 1.0 | 0.0 | 3.7% | 632 |
| [AS14593](https://asrank.caida.org/asns/14593) | 2682.4 | 30.7 | 12805.9% | 459 |
| [AS37662](https://asrank.caida.org/asns/37662) | 10.1 | 1.3 | 45.5% | 239 |
| [AS14988](https://asrank.caida.org/asns/14988) | 36.4 | 18.8 | 120.9% | 138 |
| [AS33763](https://asrank.caida.org/asns/33763) | 5.1 | 6.5 | 20.6% | 122 |
| [AS15169](https://asrank.caida.org/asns/15169) | 4.2 | 1.5 | 20.0% | 101 |

By country, **ZA** contributes the most to RTT with a mean of 20.1 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 20.1 | 0.8 | 10,711 |
| BW | 8.7 | 0.8 | 1,523 |
| PT | 36.6 | 13.5 | 12 |
| DE | 86.3 | 86.0 | 10 |
| FR | 10.6 | 10.7 | 5 |
| ES | 3.0 | 2.6 | 4 |
| GB | 88.2 | 88.2 | 4 |
| US | 0.9 | 0.9 | 1 |

### September 2026

The single largest RTT contributor is **AS2018**, adding a mean of **4.8 ms** per traceroute (26.5% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 4.8 | 1.4 | 26.5% | 2,496 |
| [AS37678](https://asrank.caida.org/asns/37678) | 13.7 | 7.9 | 48.4% | 688 |
| [AS23058](https://asrank.caida.org/asns/23058) | 9.8 | 7.8 | 58.7% | 589 |
| [AS37662](https://asrank.caida.org/asns/37662) | 1976.8 | 7.4 | 9375.9% | 576 |
| [AS14593](https://asrank.caida.org/asns/14593) | 4753.6 | 19.2 | 22108.0% | 481 |
| [AS37187](https://asrank.caida.org/asns/37187) | 1.2 | 0.1 | 5.6% | 456 |
| [AS30844](https://asrank.caida.org/asns/30844) | 10.4 | 6.8 | 51.1% | 278 |
| [AS15169](https://asrank.caida.org/asns/15169) | 728.2 | 2.1 | 3396.2% | 245 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.4 | 0.0 | 2.3% | 243 |
| [AS33763](https://asrank.caida.org/asns/33763) | 7.7 | 7.0 | 32.6% | 187 |

By country, **ZA** contributes the most to RTT with a mean of 220.7 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 220.7 | 0.7 | 11,511 |
| BW | 8.3 | 0.5 | 1,858 |
| US | 8.5 | 0.0 | 276 |
| MZ | 7.3 | 1.3 | 51 |
| SG | 0.1 | 0.0 | 17 |
| DE | 72.2 | 31.9 | 10 |
| PT | 8.1 | 8.7 | 6 |
| GB | 46.2 | 2.5 | 4 |

### October 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.7 ms** per traceroute (31.4% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.7 | 1.6 | 31.4% | 2,309 |
| [AS37678](https://asrank.caida.org/asns/37678) | 8.0 | 7.4 | 44.5% | 1,205 |
| [AS30844](https://asrank.caida.org/asns/30844) | 9.0 | 6.6 | 44.2% | 441 |
| [AS14593](https://asrank.caida.org/asns/14593) | 3706.8 | 0.3 | 17264.6% | 391 |
| [AS15169](https://asrank.caida.org/asns/15169) | 895.9 | 2.2 | 4040.5% | 324 |
| [AS37662](https://asrank.caida.org/asns/37662) | 5342.8 | 9.1 | 24128.4% | 182 |
| [AS33763](https://asrank.caida.org/asns/33763) | 8.4 | 7.6 | 38.3% | 169 |
| [AS36994](https://asrank.caida.org/asns/36994) | 13.9 | 7.6 | 31.6% | 99 |
| [AS37223](https://asrank.caida.org/asns/37223) | 10.8 | 1.3 | 8.7% | 97 |
| [AS14988](https://asrank.caida.org/asns/14988) | 46.5 | 24.0 | 197.9% | 90 |

By country, **ZA** contributes the most to RTT with a mean of 235.0 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 235.0 | 0.6 | 11,789 |
| BW | 3.8 | 0.2 | 1,725 |
| US | 9.6 | 0.0 | 604 |
| MZ | 9.5 | 1.3 | 110 |
| IT | 27.3 | 24.6 | 26 |
| DE | 18.2 | 16.0 | 14 |
| PT | 6.5 | 2.7 | 10 |
| FR | 3.8 | 2.7 | 5 |

### November 2026

The single largest RTT contributor is **AS2018**, adding a mean of **5.6 ms** per traceroute (26.9% of total observed RTT). Identifying the operator and location of this AS can guide peering negotiations or routing policy changes to reduce latency for schools.

**RTT Contribution by Transit ASN (top 10):**

| ASN | Mean (ms) | Median (ms) | Mean % of Total | n |
|---|---|---|---|---|
| [AS2018](https://asrank.caida.org/asns/2018) | 5.6 | 1.3 | 26.9% | 2,326 |
| [AS37678](https://asrank.caida.org/asns/37678) | 10.3 | 7.7 | 50.1% | 1,379 |
| [AS36963](https://asrank.caida.org/asns/36963) | 0.5 | 0.0 | 2.2% | 523 |
| [AS14593](https://asrank.caida.org/asns/14593) | 11614.1 | 613.6 | 51277.7% | 452 |
| [AS37662](https://asrank.caida.org/asns/37662) | 7.6 | 1.1 | 33.9% | 388 |
| [AS33763](https://asrank.caida.org/asns/33763) | 9.7 | 7.6 | 34.5% | 212 |
| [AS14988](https://asrank.caida.org/asns/14988) | 50.5 | 16.9 | 144.8% | 209 |
| [AS30844](https://asrank.caida.org/asns/30844) | 15.0 | 12.2 | 48.1% | 90 |
| [AS15169](https://asrank.caida.org/asns/15169) | 2.9 | 1.5 | 14.8% | 80 |
| [AS37014](https://asrank.caida.org/asns/37014) | 6.8 | 0.9 | 15.7% | 52 |

By country, **ZA** contributes the most to RTT with a mean of 101.6 ms per traceroute, reflecting the latency added by hops within or through that country's network infrastructure.


**RTT Contribution by Country (top hops):**

| Country | Mean (ms) | Median (ms) | n hops |
|---|---|---|---|
| ZA | 101.6 | 0.5 | 10,749 |
| BW | 10.8 | 1.4 | 2,082 |
| PT | 8.0 | 7.0 | 4 |
| DE | 107.9 | 151.2 | 3 |
| GB | 127.9 | 178.8 | 3 |
| ES | 2.6 | 2.6 | 2 |
| FR | 18.4 | 18.4 | 2 |
| NA | 14.9 | 14.9 | 1 |

---

## Comparative Analysis

### Server Selection

| Server | January 2025 % | February 2025 % | Change |
|---|---|---|---|
| bcn01 | 1.4% | 1.5% | +0.1pp |
| ber02 | 0.0% | 0.0% | +0.0pp |
| jnb01 | 87.2% | 89.5% | +2.3pp |
| jnb02 | 9.0% | 5.9% | -3.1pp |
| lhr04 | 0.0% | 0.0% | -0.0pp |
| lhr07 | 0.0% | 0.0% | -0.0pp |
| mpm02 | 2.3% | 2.9% | +0.7pp |
| mrs01 | 0.0% | 0.0% | +0.0pp |
| mrs02 | 0.0% | 0.1% | +0.0pp |
| mrs04 | 0.0% | 0.0% | +0.0pp |

### Path Metrics (Overall)

| Metric | January 2025 | February 2025 | Change |
|---|---|---|---|
| **IP Hops** (mean) | 8.3 | 8.3 | +0.1 |
| **AS Path Length** (mean) | 2.5 | 2.5 | +0.0 |
| **Geo Distance** (mean) | 979.7 km | 617.7 km | -362.0 km |
| **Countries Traversed** (mean) | 2.2 | 2.0 | -0.2 |

### IXP Crossing

- **January 2025:** 88.0% (3,548 / 4,032)
- **February 2025:** 92.6% (12,688 / 13,701)

| IXP | January 2025 Hops | February 2025 Hops | Countries |
|---|---|---|---|
| CATNIX | 3 | 108 | ES |
| CINX:_CINX_Peering | -- | 6 | ZA |
| JINX:_JINX_Peering | 1,895 | 8,623 | ZA |
| NAPAfrica_IX_Cape_Town | -- | 6 | ZA |
| NAPAfrica_IX_Durban | 2 | 166 | ZA |
| NAPAfrica_IX_Johannesburg:_Peering | 1,648 | 3,779 | ZA |

### Transit Concentration

| Metric | January 2025 | February 2025 |
|---|---|---|
| International tests | 4,032 | 13,701 |
| Unique transit ASNs | 9 | 9 |
| HHI | 0.484 | 0.553 |
| Top-1 share | 60.6% | 67.5% |

### Loss Rate by Distance

| Distance | January 2025 Median Loss | February 2025 Median Loss | January 2025 n | February 2025 n |
|---|---|---|---|---|
| $<50$ km | 0.0854 | -- | 1 | -- |
| 50–200 km | 0.0377 | -- | 1 | -- |
| 200–1,000 km | 0.0014 | 0.0011 | 3,267 | 11,781 |
| 1,000–5,000 km | 0.0044 | 0.0018 | 699 | 1,567 |
| $>5{,}000$ km | 0.0006 | 0.0032 | 8 | 341 |
