| # | Check | Tool | Result | ms |
|---|---|---|---|---|
| 1 | Kiran verifies | verify_account | pass | 310 |
| 2 | Rohit verifies | verify_account | pass | 202 |
| 3 | Sneha has no data left | verify_account | pass | 206 |
| 4 | Wrong last 4 | verify_account | pass | 197 |
| 5 | Unknown mobile | verify_account | pass | 197 |
| 6 | 9-digit mobile | verify_account | pass | 203 |
| 7 | Outage in Koramangala | check_outage | pass | 205 |
| 8 | No outage in Powai | check_outage | pass | 212 |
| 9 | Pincode with no area | check_outage | pass | 200 |
| 10 | Bad pincode | check_outage | pass | 205 |
| 11 | Line fault | run_line_test | pass | 207 |
| 12 | Line ok | run_line_test | pass | 202 |
| 13 | P2 ticket | raise_ticket | pass | 221 |
| 14 | Same ticket gives same ID | raise_ticket | pass | 207 |
| 15 | Billing P3 ticket | raise_ticket | pass | 212 |
| 16 | Bad issue | raise_ticket | pass | 223 |
| 17 | Bad priority | raise_ticket | pass | 216 |
| 18 | Wrong class key | verify_account | pass | 685 |

18 of 18 passed. API time: median 206 ms, worst 685 ms.
