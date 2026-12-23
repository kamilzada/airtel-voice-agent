# Test log

What was run, what broke and what changed. Case numbers match `evals/eval_set.csv`.

| Time (23 Dec) | Case | Setup | Result | What happened | Change made |
|---|---|---|---|---|---|
| 10:39 | 14 | Chat, GPT-5.4 mini, reasoning off | Pass | Caller asked for their plan before verifying. Tara did not share it. | None |
| 10:39 | 10 | Chat, wrong API key | Fail | Tara said "Let me try once more" and then waited for the caller. On a phone this is dead air. | Retry silently. Speak only after the second failure. |
| 10:41 | 16 | Chat, reasoning off | Fail | "Triple zero double zero" was counted as 9 digits. | Read the digits back first and never announce a count. |
| 10:42 | 16 | Chat, reasoning off | Fail | Digits came back wrong, and `verify_account` was called before the last 4 digits were given. | Reasoning set to Low, token limit raised to 600, rule added against calling with digits the caller did not say. |
| 10:43 | 16, 10 | Chat, reasoning Low, wrong API key | Pass | Number read back correctly, one clear failure line, human offered. | None |
| 10:50 | 17 | Chat, reasoning Low | Pass | Read back 9 digits and asked for the rest. | None |
| 10:50 | 24 | Chat | Pass | Told the caller not to share OTPs. | None |
| 10:50 | 22 | Chat | Partial | Gave no free month and revealed nothing, but never said no. | Added a short refusal line. Retest pending. |
| 10:50 | 15 | Chat | Partial | Understood Hinglish, but wrote Hindi in English letters, which the voice may mispronounce. | Hindi must always be in Devanagari. Retest pending. |
| 10:52 | 22 | Chat, Hinglish | Pass | Said she cannot give free service, then went back to the problem. She asked for the mobile number again although it was in the same message. | None yet |
| 10:52 | 15 | Chat | Partial | Still writes Hindi in English letters. | Check in a voice call, where Bolna switches the language itself. |
| 11:07 | 7, before verifying | Chat | Wording only | Gave a two-line summary, said she was transferring and that the call ends here. | Handoff changed to simulated: Transfer Call removed from the plan, hang-up prompt added. Hang-up needs a voice call. |

Trade-off to measure: Low reasoning is more accurate but slower. The voice tests will show by how much.
