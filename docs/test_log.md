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
| 11:12 | 1, 12, 13, 21 | Chat, real key | Pass | One call: P1 refused, "hmm, okay wait" did not raise a ticket, a clear yes did, ID repeated once. | None |
| 11:13 | 2, 20 | Chat | Pass, partial | Outage cause and time correct. For 20, asked for a yes; the ticket itself was not raised. | None |
| 11:13 | 3 | Chat | Fail | Ignored the last 4 digits given with "yes" and asked again. | Use the digits if the caller already said them. |
| 11:14 | 4 | Chat | Fail | `verify_account` ran before the caller gave the last 4, then she said no match to the real digits without checking. | End the turn after the read-back. Never state a match result the tool did not return. Tool description changed too. |
| 11:17 | 3, 4, 8, 11 | Chat | Pass | Call History shows one lookup per set of digits. | None |
| 11:20 | 5 | Chat | Fail | Went to the transfer line without asking. Hang-up came one message late. | Must ask "Shall I connect you to a person?" first. |
| 11:21 | 7 | Chat | Partial | Good summary. No hang-up. Earlier she also said "let me check the area first" and paused. | Bolna judges the hang-up before her reply exists, so the rule now reads the caller's last message. Checks now run back to back. |
| 11:24 | 5, 6 | Chat | Pass | Asked first, then ended the call. "No" to the ticket was respected. | None |
| 11:24 | 7, first message | Chat | Partial | Right words, but no hang-up when "talk to a person" is the very first message. | Open. Falls back to the 30 second silence hang-up. Check by voice. |
| 11:28 | 1, 16 | **Voice, first real call** (63d45) | Fail | She kept asking for the mobile number. Speech to text was right and the read-back was right, but the model sent 9 digits: it lost one of five zeros in a row. The API returned BAD_REQUEST and she asked the caller again, in a loop. | Three changes, below. |
| 11:35 | 16 | Chat, read-back in two groups of five | Fail | One of two calls still sent the wrong number (9100002040). | Tool now takes the number as two fields of five digits and joins them itself. |
| 11:39 | 16, 5 | Chat, two fields | Partial | Worked twice, then miscounted the zeros while listening to all ten digits. Medium reasoning did not help, so it went back to Low. | Ask for the first five digits, then the last five. |
| 11:43 | 1, 16 | Chat, five and five | Pass | Correct number, verified first time. | None |
| 11:44 | 5, then 1 | Chat, five and five | Partial | Wrong number first, then the right one: verified, but the second number was not read back. | Read back every new number. |
| 11:47 | 5, then 1 | Chat (a14f2) | Pass, one gap | Same order as the failed voice call, through to a ticket. She asked for the yes without saying what the ticket will say. | Summary must come before the question, in the same turn. |
| 11:49 | 1 | Chat, five and five | Pass | Correct number first time. Ticket summary and the question in one turn. | None. Next: repeat by voice. |
| 11:51 | 3, 5, 11, 16 | **Voice** (3ec1b), 1 min 57 s, $0.110 | Pass | A number not in the test set was not found and nothing was invented. Then Sneha: verified first time from "double zero" speech, 50 GB used up, valid till 31 December. A request for a new connection was refused and a person offered. Recognised words to first audio, 9 replies: median 0.63 s, worst 1.70 s. | None |
| 11:59 | 2, 7 | **Voice** (a5b7a), 2 min 30 s, $0.138 | Outage pass, hang-up fail | Rohit's outage: cause and fix time correct, no line test, no ticket pushed. Asked for compensation, she refused and offered a person. Good summary and transfer line, but the call stayed open until the caller hung up. | Bolna's hang-up check did not fire. The call page now ends the call itself once she has finished the transfer line. On a phone line it still depends on Bolna's check or the 30 second silence limit. |
| 12:05 | 7 | Call page, simulated transcript | Pass | Ends about 2 seconds after she stops, in English and Hindi. Does not end on other lines. | Voice retest pending. |
| 12:06 | 3, 7 | **Voice** (3f9a9), 1 min 22 s, $0.083 | Partial | Data used up was correct. The caller said yes to a person, she said the transfer line and the call ended by itself. The log shows Tara's own `end_call` tool ended it, not the call page. She left out the two-line summary. | The prompt now says: on every handoff, call `end_call`, then say the summary and the transfer line. |
| 12:11 | 7, first message | Chat | Pass | "I want to talk to a person" as the first message: summary, transfer line, chat ended. This never ended by itself before. | None |
| 12:11 | 7, mid-call | Chat, same words as the 11:59 call | Pass | Summary with the outage, transfer line, chat ended. | Repeat by voice. |
| 12:15 | 1 | **Voice** (f2cbd), 2 min 11 s, $0.138 | Partial | Full call to ticket AT-49632: outage check, line test, one self-fix, summary, clear yes, P2, 24 hours. Answers came 0.9 to 1.5 s after each waiting line. Wrong detail: she filed `no_signal`, the brief expects `no_internet`. Also asked for "the last one digit", gave the ID without an introduction, and stayed on the line after goodbye. | A rule for each issue type. Ask for the whole half again. "Your ticket ID is" first. `end_call` with every goodbye. |
| 12:19 | 1 | Chat (114f6), same words | Pass | Filed as `no_internet`, P2. Asked for the last five digits again, introduced the ID, and ended by herself. | Repeat by voice. |
| 12:23 | 15, 1 | **Voice, Hindi** (4c6b2), 5 min 59 s, $0.330 | Partial | Right account on the first lookup, line test, self-fix, summary, yes, ticket AT-48609 as `no_internet`, P2, 24 hours. But she asked for the first five digits again and again for over two minutes: the caller spoke in pieces, and the Hindi speech to text (Bolna Syl) misheard some digits. Two model replies took 3.0 and 3.7 s. The caller stopped talking and the call closed on the silence limit. | Hindi speech to text moved to Deepgram nova-3. She now joins digits said in pieces, and offers a person when she cannot hear the number. |
| 12:32 | 15, 2 | Chat, Hindi | Partial | Number given in pieces ("nine one", then "zero zero zero", in Devanagari) and Hindi digits: right account, outage found. She read out the plan unasked and said "6" without saying evening. | Two prompt rules added. Not retested in Hindi. |
| 12:34 | Unclear number | Chat | Fail | "Ask three times, then offer a person" did not work. She asked four times. | Rule now looks at what she already said, so there is nothing to count. |
| 12:36 | Unclear number | Chat | Partial | Offered a person on the second unclear reply, then summary, transfer line, chat ended. But she slipped into Hindi on an English chat. | Digits and unclear words no longer change the language. |
| 12:37 | 11, off-topic | Chat | Pass, one gap | Turned down cricket, a joke and another company's SIM. Stayed in English and joined digits given in pieces. Gap: asked for the last 4 again when they came in the same reply as "yes". | Open. Costs one extra question. |
| 12:41 | 2, 7, 17 | **Voice, English** (1fa35), 1 min 35 s, $0.110 | Pass | Rohit's outage from start to handoff. The last half came with only four digits: she said what she had, waited, then read back the full number. Outage cause and 6 PM correct, no ticket pushed. "I need to talk to a representative": two-line summary, transfer line, and she ended the call herself with `end_call`. Recognised words to first audio, 7 replies: median 0.82 s, worst 1.20 s. Audio: [call.m4a](call.m4a), last 2 seconds after her final line cut. | None |

Trade-off to measure: Low reasoning is more accurate but slower. The voice tests will show by how much.
