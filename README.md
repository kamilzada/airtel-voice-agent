# Airtel internet support voice agent

An inbound voice agent for "my internet is not working" calls. It verifies the caller, finds the cause and gives one clear next step. Built on Bolna for MRS #4, Mesa School of Business, by Kamil Zada.

Student case study with mock data and a mock API. Not affiliated with or endorsed by Airtel.

| What | Where |
|---|---|
| Call the agent | https://kamilzada.github.io/airtel-voice-agent/ |
| Recording of one full call, 1 min 32 s | https://kamilzada.github.io/airtel-voice-agent/call.m4a |
| Pitch deck | [deck/pitch_deck.pdf](deck/pitch_deck.pdf) |
| One-page note: latency, cost, business case | [docs/one_pager.md](docs/one_pager.md) |
| System prompt | [agent/system_prompt.md](agent/system_prompt.md) |
| Tool JSON | [agent/tools/](agent/tools) |
| Test cases and results | [evals/eval_set.csv](evals/eval_set.csv) |
| Test log, every call and fix | [docs/test_log.md](docs/test_log.md) |
| API contract test | [docs/api_contract_test.md](docs/api_contract_test.md) |

## Components map

```mermaid
flowchart LR
  C([Caller]) <-->|voice| T[Web call or phone]
  subgraph Bolna
    T --> S[Speech to text] --> L[Language model<br/>system prompt] --> V[Text to speech] --> T
    L --> F{{Tools}}
    H[(Call History<br/>transcript, latency, cost)]
  end
  F --> A1[verify_account] & A2[check_outage] & A3[run_line_test] & A4[raise_ticket]
  A1 & A2 & A3 & A4 --> M[(Mesa Sandbox API<br/>/v1/telecom)]
  F -->|Handoff line, then call ends| P([Human agent, simulated])
```

## Call flow

```mermaid
flowchart TD
  G[Ask mobile, read it back, ask last 4] --> V[verify_account]
  V -->|fails twice| H[Two-line summary, then human]
  V -->|verified| D{Data left?}
  D -->|0 GB| D0[Say data is used up and plan date. Offer a human]
  D -->|yes| O[check_outage]
  O -->|outage| O1[Say cause and fix time. No ticket unless asked]
  O -->|no outage| L[run_line_test]
  L -->|ok| K[Offer a ticket or a human]
  L -->|fault| S[Read self-fix, wait, ask if it worked]
  S -->|working| E[Close]
  S -->|still down| R[Read ticket summary back]
  R -->|clear yes| T[raise_ticket, read ID slowly]
  R -->|no or unclear| N[No ticket. Ask what to change]
```

## Design decisions

- **Four API tools and no more.** Each extra tool is one more wrong choice the model can make mid-call. The sandbox has no notify or handoff endpoint for telecom, so the handoff summary is spoken and stays in the Bolna transcript.
- **Tool descriptions say when to call, and when not to.** The brief's `raise_ticket` text also fired when the caller asked for a human. That clashed with the human handoff, so I rewrote it.
- **`X-Mesa-Soft-Errors: 1` on every tool.** Errors reach the model as a readable message instead of an empty result.
- **The number is read back before verifying.** Test numbers have five zeros in a row, which speech to text can miscount. A wrong digit count never uses up a verification attempt.
- **Not GPT-4.1 mini.** Bolna retires it on 31 December 2026.

## Set it up

1. In Bolna, create an agent. Paste `agent/system_prompt.md` and `agent/welcome_message.txt`.
2. Under Tools, choose **Write manually** and paste each JSON from `agent/tools/`. Replace `<MESA_CLASS_KEY>` with the class key.
3. Turn on **Hangup using a prompt** and paste `agent/hangup_prompt.md`. For a live handoff, add **Transfer Call** with the text in `transfer_to_human.json` and a real number, then change the handoff lines in both prompts.
4. Check the tools: `MESA_CLASS_KEY=... python3 scripts/check_tools.py`

No keys are stored in this repo.

## Known limits

- English and Hindi only. The first Hindi voice call reached the right ticket but asked for the number many times. The fix works in chat; the voice retest is pending.
- The rules live in the prompt. In production, the ticket API should also reject a request with no recorded yes.
- **The human transfer is simulated.** Tara gives the two-line summary, says she is transferring the caller and that this is a demo, and the call ends. No person is reached. `transfer_to_human.json` is not switched on. Tara ends the call with Bolna's built-in `end_call` tool. In one early voice call she did not use it, so the prompt now requires it, and the call page also ends the call after that line as a backup. A phone line has no page backup, only the 30 second silence limit.
