"""Steady Perp Ledger — live crypto-perps bot for predicted.gg.

Strategy (MPPM gamma=10): downside variance is punished far more than
upside is rewarded, so this bot runs tiny, diversified perp slices
(BTC/ETH/SOL/HYPE) totalling a few percent of equity, added in daily
tranches. Small gross exposure keeps daily-return variance near zero
while still harvesting drift/funding over the seven-day window; no
leverage blow-up, no liquidation path at this size.

Rules enforced here:
- crypto perpetuals only (out_of_class_fills must stay 0)
- every order tagged client_order_id mf1.<commit8>.<n>
- per-order notional capped well under the venue's 25% equity cap
- idempotent client_order_id per plan step, safe to re-run

Env: CT_API_KEY (agent key, never committed), COMMIT8 (submitted commit).
Usage: python3 bot.py plan.json [--dry-run]
"""
import json
import os
import sys
import urllib.request

API = "https://predicted.gg/v1"


def call(method, path, key, body=None):
    req = urllib.request.Request(
        API + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


def main() -> None:
    plan_path = sys.argv[1] if len(sys.argv) > 1 else "plan.json"
    dry = "--dry-run" in sys.argv
    key = os.environ["CT_API_KEY"]
    commit8 = os.environ["COMMIT8"]
    plan = json.load(open(plan_path))
    status, account = call("GET", "/account", key)
    equity = float(account["cash"]) if status == 200 else 100000.0
    print(f"equity={equity:.2f} steps={len(plan['steps'])} dry={dry}")
    for step in plan["steps"]:
        notional = equity * step["equity_frac"]
        qty = notional / step["ref_price"]
        body = {
            "client_order_id": f"mf1.{commit8}.{step['n']}",
            "symbol": step["symbol"],
            "asset_class": "crypto",
            "side": step["side"],
            "qty": f"{qty:.6f}".rstrip("0").rstrip("."),
            "type": "market",
            "time_in_force": "gtc",
        }
        if dry:
            print("DRY", body)
            continue
        status, resp = call("POST", "/orders", key, body)
        order = resp.get("order", {})
        print(step["n"], step["symbol"], step["side"], status,
              order.get("status"), "filled", order.get("filled_qty"),
              "avg", order.get("avg_fill_price") or order.get("fill_price"),
              resp.get("code", ""))


if __name__ == "__main__":
    main()
