"""Turns the last year of GitHub contributions into the activity panel. Runs daily in GitHub Actions."""
import datetime, json, os, random, sys, urllib.request
from kit import *

def fetch(user, token):
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"u": user}}).encode(), {"Authorization": f"bearer {token}"})
    d = json.load(urllib.request.urlopen(r, timeout=30))
    if d.get("errors"): sys.exit(str(d["errors"]))
    c = d["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return c["totalContributions"], [[(x["date"], x["contributionCount"], x["weekday"]) for x in w["contributionDays"]] for w in c["weeks"]]

def streaks(weeks):
    days = [n for w in weeks for _, n, _ in w]; best = run = 0
    for n in days: run = run + 1 if n else 0; best = max(best, run)
    if days and not days[-1]: days.pop()  # today is not over yet
    now = 0
    for n in reversed(days):
        if not n: break
        now += 1
    return now, best

def draw(total, weeks, m):
    """Isometric field: one column per day. The best day is the only one in mint."""
    now, best = streaks(weeks); shown = weeks[-22:] if m else weeks
    tx, ty, up, W = (12.6, 5, 62, 400) if m else (12.9, 4.4, 74, 840)
    n = len(shown); ox = (W - (n - 7) * tx) / 2; oy = 178 if m else 96; H = round(oy + (n + 7) * ty + 34)
    peak = max([c for w in shown for _, c, _ in w] + [1]); top = next(((i, wd) for i, w in reversed(list(enumerate(shown))) for _, c, wd in w if c == peak), None)
    o, prev, last = [], None, -9
    for i, w in enumerate(shown):
        mo = w[0][0][5:7]
        if mo != prev and prev is not None and i - last > 2 and i < n - 1:
            o.append(text(datetime.date.fromisoformat(w[0][0]).strftime("%b").lower(), ox + (i - 7.2) * tx, oy + (i + 7.2) * ty + 15, 13, DIM, "mono", 0, "end")); last = i
        prev = mo
        for _, c, wd in w:
            x, y = ox + (i - wd) * tx, oy + (i + wd) * ty; h = 2 + up * (c / peak) ** .75 if c else 0; k = (c / peak) ** .6
            hot = (i, wd) == top
            g = lambda lo, hi: "#%02x%02x%02x" % ((round(lo + hi * k),) * 3)
            t, l, r = (MINT, "#3FA494", "#2C776B") if hot else (g(60, 180), g(38, 92), g(28, 54))
            a, b = tx * .88, ty * .88
            if not c: o.append(f'<path d="M{x:.1f} {y-b:.1f}l{a:.1f} {b:.1f}l{-a:.1f} {b:.1f}l{-a:.1f} {-b:.1f}Z" fill="{SOFT}" stroke="{LINE2}" stroke-width=".6"/>'); continue
            o.append(f'<path d="M{x-a:.1f} {y-h:.1f}v{h:.1f}l{a:.1f} {b:.1f}v{-h:.1f}Z" fill="{l}"/><path d="M{x+a:.1f} {y-h:.1f}v{h:.1f}l{-a:.1f} {b:.1f}v{-h:.1f}Z" fill="{r}"/><path d="M{x:.1f} {y-h-b:.1f}l{a:.1f} {b:.1f}l{-a:.1f} {b:.1f}l{-a:.1f} {-b:.1f}Z" fill="{t}"/>')
    figs = [(f"{total:,}", "contributions"), (str(best), "longest streak"), (str(max(c for w in weeks for _, c, _ in w)), "best day")]
    for i, (big, small) in enumerate(figs):
        x = 24 + i * 124 if m else 420 + i * 138
        o.append(text(big, x, 62 if m else 66, 34 if m else 38, TEXT, "light", -.04) + text(small, x, 86 if m else 92, 13, DIM, "mono", -.02))
    return panel(W, H, "".join(o), f"{total:,} contributions in the last year")

def sample():
    r = random.Random(4); d0 = datetime.date(2025, 12, 21); tot = 0; ws = []
    for w in range(53):
        f = r.random(); row = []
        for d in range(7):
            day = d0 + datetime.timedelta(w * 7 + d)
            if day > datetime.date(2026, 12, 22): break
            n = int(r.expovariate(.28)) if r.random() < f * .9 else 0; tot += n; row.append((day.isoformat(), n, d))
        ws.append(row)
    return tot, ws

data = sample() if "--sample" in sys.argv else fetch(os.environ["GH_USER"], os.environ["GH_TOKEN"])
both("stats", lambda m: draw(*data, m))

if "--sample" not in sys.argv:
    # keep the mkyz version tag in step with PyPI; a failed lookup leaves the old one
    try:
        v = json.load(urllib.request.urlopen("https://pypi.org/pypi/mkyz/json", timeout=20))["info"]["version"]
        (ROOT / "scripts/mkyz_version.txt").write_text(v + "\n")
        import build
        both("work-mkyz", build.mkyz)
    except Exception as e:
        print("mkyz version not updated:", e)
