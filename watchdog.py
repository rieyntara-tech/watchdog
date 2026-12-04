import json, time, urllib.request
from datetime import datetime, timezone

API = "https://make.fun/api/competitions"
now = datetime.now(timezone.utc)
items = json.load(urllib.request.urlopen(urllib.request.Request(API, headers={"User-Agent":"watchdog"}), timeout=30))["items"]

lines = [f"# make.fun watchdog — {now.strftime('%Y-%m-%d %H:%M UTC')}\n"]
alert = 0
for c in items:
    dl = c.get("deadline")
    if not dl: continue
    d = datetime.fromisoformat(dl.replace("Z", "+00:00"))
    hrs = (d - now).total_seconds() / 3600
    if hrs < -24 or hrs > 48: continue
    reward = c.get("rewardAmount") or 0
    flag = "ALERT" if 0 <= hrs <= 6 else "upcoming"
    lines.append(f"- **{flag}** [{c['id']}] {c['title']} — ${reward} — deadline {d.isoformat()} (in {hrs:.1f}h) — {c.get('submissionCount')} subs")
    if 0 <= hrs <= 6: alert += 1
if alert:
    lines.insert(1, f"\n> ⚠️ {alert} comp(s) due within 6h!\n")
print("\n".join(lines) or "no items")
