#!/usr/bin/env python3
"""Contract test: sends each Bolna tool JSON to the Mesa sandbox exactly as Bolna would.
Usage: MESA_CLASS_KEY=... python3 scripts/check_tools.py
"""
import json, os, pathlib, statistics, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = os.environ.get("MESA_CLASS_KEY") or sys.exit("Set MESA_CLASS_KEY first.")

def call(tool, args, key=KEY):
    spec = json.loads((ROOT / f"agent/tools/{tool}.json").read_text())
    v = spec["value"]
    if tool == "verify_account":  # the agent sends the number as two groups of five; the tool joins them
        args = {"mobile_first5": args["mobile"][:5], "mobile_last5": args["mobile"][5:], "account_last4": args["account_last4"]}
    missing = set(spec["parameters"]["required"]) - set(args)
    assert not missing, f"missing params {missing}"
    params = {k: tpl % args for k, tpl in v["param"].items()}
    headers = {**v["headers"], "Authorization": v["api_token"].replace("<MESA_CLASS_KEY>", key)}
    url, body = v["url"], None
    if v["method"] == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        body = json.dumps(params).encode()
    t = time.perf_counter()
    req = urllib.request.Request(url, data=body, headers=headers, method=v["method"])
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            out = json.load(r)
    except urllib.error.HTTPError as e:
        out = json.load(e)
    return out, (time.perf_counter() - t) * 1000

TICKET = dict(mobile="9100000204", issue="no_internet", priority="P2",
              summary="No internet since morning. Line test shows ONT_LOS. Cable check did not help.")
V, O, L, R = "verify_account", "check_outage", "run_line_test", "raise_ticket"
CASES = [
    ("Kiran verifies", V, dict(mobile="9100000204", account_last4="3388"), dict(verified=True, pincode="400076")),
    ("Rohit verifies", V, dict(mobile="9100000201", account_last4="4821"), dict(verified=True, pincode="560034")),
    ("Sneha has no data left", V, dict(mobile="9100000202", account_last4="1137"), dict(verified=True, data_left_gb=0)),
    ("Wrong last 4", V, dict(mobile="9100000202", account_last4="0000"), dict(verified=False)),
    ("Unknown mobile", V, dict(mobile="9100000999", account_last4="1111"), dict(error="ACCOUNT_NOT_FOUND", status=404)),
    ("9-digit mobile", V, dict(mobile="910000204", account_last4="3388"), dict(error="BAD_REQUEST", field="mobile")),
    ("Outage in Koramangala", O, dict(pincode="560034"), dict(outage=True, eta_spoken="by 6 PM today")),
    ("No outage in Powai", O, dict(pincode="400076"), dict(outage=False)),
    ("Pincode with no area", O, dict(pincode="700001"), dict(outage=False, area=None)),
    ("Bad pincode", O, dict(pincode="5600"), dict(error="BAD_REQUEST", field="pincode")),
    ("Line fault", L, dict(mobile="9100000204"), dict(result="fault", recommended_priority="P2")),
    ("Line ok", L, dict(mobile="9100000201"), dict(result="ok")),
    ("P2 ticket", R, TICKET, dict(created=True, priority="P2", sla="within 24 hours")),
    ("Same ticket gives same ID", R, TICKET, dict(ticket_id="AT-42224")),
    ("Billing P3 ticket", R, {**TICKET, "issue": "billing", "priority": "P3"}, dict(created=True, sla="within 48 hours")),
    ("Bad issue", R, {**TICKET, "issue": "wifi"}, dict(error="BAD_REQUEST", field="issue")),
    ("Bad priority", R, {**TICKET, "priority": "P9"}, dict(error="BAD_REQUEST", field="priority")),
    ("Wrong class key", V, dict(mobile="9100000204", account_last4="3388"), dict(error="UNAUTHORIZED", status=401)),
]
fails, times = 0, []
print("| # | Check | Tool | Result | ms |\n|---|---|---|---|---|")
for i, (name, tool, args, want) in enumerate(CASES, 1):
    out, ms = call(tool, args, "wrong-key" if name == "Wrong class key" else KEY)
    bad = {k: out.get(k) for k in want if out.get(k) != want[k]}
    fails += bool(bad); times.append(ms)
    print(f"| {i} | {name} | {tool} | {'FAIL ' + str(bad) if bad else 'pass'} | {ms:.0f} |")
print(f"\n{len(CASES)-fails} of {len(CASES)} passed. API time: median {statistics.median(times):.0f} ms, worst {max(times):.0f} ms.")
sys.exit(bool(fails))
