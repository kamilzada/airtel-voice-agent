# One-page note

## Latency per turn (Bolna Call History)

| | Median | Worst |
|---|---|---|
| Reply delay (words recognised to first audio, 35 replies, 4 calls) | 0.68 s | 1.70 s |
| Mesa API alone, from my laptop, 36 calls in two runs | about 200 ms | 1,561 ms |

## Cost per call

| | Person | Agent |
|---|---|---|
| Per minute | ₹8.1 (estimate) | ₹5.55 ($0.06, Bolna Standard rate, at ₹92.5) |
| Length | 5 min (estimate) | 3 min (estimate; one full ticket call measured 2 min 11 s and $0.138, about ₹12.8) |
| Per call | ₹40.5 | ₹16.7 |

The person's cost is the midpoint of ₹27 to ₹54. It comes from a seat cost of ₹40,000 to ₹80,000 a month, derived from an [Acefone](https://www.acefone.com/blog/bpo-cost-to-start-run-a-50-seat-call-center/) vendor blog, divided by 7,400 productive minutes (22 days, 8 hours, 70% busy: my assumption).

## Business case

- **Break-even:** the agent pays for itself when it resolves 41% of calls with no human (16.7 ÷ 40.5).
- **At 70% resolved:** it saves ₹11.7 a call, or about ₹16 lakh a month on 1.4 lakh calls. Estimate.
- **If a human call really costs ₹27:** break-even is 62% and the saving is about ₹3 lakh a month.
- **Volume:** 11.71M wired broadband customers ([TRAI, end October 2026](https://trai.gov.in/sites/default/files/2026-12/PR_No166of2026.pdf)) × 4% calling each month (my assumption) × 30% not handled by bots.
- **Existing bots:** Airtel says bots handle nearly 70% of customer calls ([Q3 FY26 call](https://assets.airtel.in/static-assets/cms/investor/docs/quarterly_results/2025-26/q3/Earning-call-transcript-Q3FY26.pdf)). So this case counts only calls that reach a person today.
- **Go or no-go after a 4-week pilot:** go at 65% resolved with no human and no repeat call in 48 hours. Stop under 41%, or if any ticket is raised without a yes.
