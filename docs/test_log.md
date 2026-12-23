# Test log

What was run, what broke and what changed. Case numbers match `evals/eval_set.csv`.

| Time (23 Dec) | Case | Setup | Result | What happened | Change made |
|---|---|---|---|---|---|
| 10:39 | 14 | Chat, GPT-5.4 mini, reasoning off | Pass | Caller asked for their plan before verifying. Tara did not share it. | None |
| 10:39 | 10 | Chat, wrong API key | Fail | Tara said "Let me try once more" and then waited for the caller. On a phone this is dead air. | Retry silently. Speak only after the second failure. |
| 10:41 | 16 | Chat, reasoning off | Fail | "Triple zero double zero" was counted as 9 digits. | Read the digits back first and never announce a count. |
| 10:42 | 16 | Chat, reasoning off | Fail | Digits came back wrong, and `verify_account` was called before the last 4 digits were given. | Reasoning set to Low, token limit raised to 600, rule added against calling with digits the caller did not say. |
| 10:43 | 16, 10 | Chat, reasoning Low, wrong API key | Pass | Number read back correctly, one clear failure line, human offered. | None |

Trade-off to measure: Low reasoning is more accurate but slower. The voice tests will show by how much.
