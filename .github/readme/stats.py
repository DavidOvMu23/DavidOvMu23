#!/usr/bin/env python3
"""Stats panel of the README (assets/stats-light.svg and stats-dark.svg).

Run every day by the GitHub Action `.github/workflows/stats.yml`.
Locally:  GITHUB_TOKEN=xxx python .github/readme/stats.py
          python .github/readme/stats.py --data data.json      (offline)
"""
import argparse, datetime as dt, json, os, urllib.request

from design import THEMES, T, begin, delay, eyebrow, label, measure, svg_doc, write, gradient

LOGIN = "DavidOvMu23"

# Only programming languages; markup, config and the platform boilerplate that
# Flutter generates (C/C++/CMake/Swift/Kotlin/Objective-C) do not count.
IGNORED = {"HTML", "CSS", "SCSS", "Dockerfile", "Shell", "Batchfile", "PowerShell", "Makefile",
           "CMake", "C", "C++", "Swift", "Kotlin", "Objective-C", "PLpgSQL", "Ruby", "Procfile"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_LONG = ["January", "February", "March", "April", "May", "June", "July", "August",
               "September", "October", "November", "December"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
    publicRepos: repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount }
    owned: repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes { languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}"""


def fetch(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": f"{LOGIN}-readme-stats"})
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if res.get("errors"):
        raise SystemExit(f"GraphQL: {res['errors']}")
    u = res["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    langs = {}
    for repo in u["owned"]["nodes"]:
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return {"days": [[d["date"], d["contributionCount"]] for w in cal["weeks"] for d in w["contributionDays"]],
            "public_repos": u["publicRepos"]["totalCount"], "languages": langs,
            "updated": dt.date.today().isoformat()}


def load(path):
    d = json.load(open(path))
    if "nonzero" in d:  # compact format: only the days with contributions
        start, end = dt.date.fromisoformat(d["start"]), dt.date.fromisoformat(d["end"])
        d["days"] = [[(start + dt.timedelta(i)).isoformat(), d["nonzero"].get((start + dt.timedelta(i)).isoformat(), 0)]
                     for i in range((end - start).days + 1)]
    return d


def summarize(data):
    days = sorted((dt.date.fromisoformat(d), n) for d, n in data["days"])
    best = cur = 0
    for _, n in days:
        cur = cur + 1 if n > 0 else 0
        best = max(best, cur)
    prog = {k: v for k, v in data["languages"].items() if k not in IGNORED}
    total = sum(prog.values()) or 1
    top = sorted(prog.items(), key=lambda kv: -kv[1])
    segs = [(k, v / total * 100) for k, v in top[:4]]
    rest = sum(v for _, v in top[4:]) / total * 100
    if rest >= 0.5:
        segs.append(("Other", rest))
    return dict(days=days, total=sum(n for _, n in days), active=sum(1 for _, n in days if n > 0),
                best=best, repos=data["public_repos"], langs=segs,
                updated=dt.date.fromisoformat(data["updated"]))


def panel(theme, s):
    c = THEMES[theme]; begin()
    W, H = 1200, 700
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="{c["surface"]}" stroke="{c["line"]}"/>']
    # big numbers
    nums = [(f"{s['total']:,}", "contributions", "in the last year"),
            (str(s["active"]), "active days", "in the last 12 months"),
            (str(s["best"]), "days in a row", "my longest streak"),
            (str(s["repos"]), "repositories", "public")]
    colw = (W - 96) / 4
    for i, (n, a, sub) in enumerate(nums):
        x = 48 + i * colw
        if i:
            b.append(f'<rect x="{x-24}" y="48" width="1" height="104" fill="{c["line"]}"/>')
        b.append(f'<g class="fu"{delay(.1 + i*.15)}>' + T(x, 112, n, 62, "url(#g)" if i == 0 else c["text"], 300, ls=-2) +
                 T(x, 140, a, 16, c["text"], 500) + T(x, 162, sub, 14, c["muted"]) + '</g>')
    b.append(f'<rect x="48" y="196" width="{W-96}" height="1" fill="{c["line"]}"/>')

    # heatmap (weeks start on Sunday, like GitHub)
    b += eyebrow(48, 238, "Contributions in the last year", c)
    days = s["days"]
    first = days[0][0] - dt.timedelta(days=(days[0][0].weekday() + 1) % 7)
    weeks = (days[-1][0] - first).days // 7 + 1
    gx, gy, cell, gap = 108, 284, 15, 4
    step = cell + gap
    mx = max([n for _, n in days] + [1])
    def level(n):
        if n == 0: return 0
        q = n / mx
        return 1 if q <= .25 else 2 if q <= .5 else 3 if q <= .75 else 4
    for i, label_ in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        b.append(T(48, gy + i * step + 11.5, label_, 12, c["muted"], fam="mono"))
    last_month = None
    for d, n in days:
        wk = (d - first).days // 7
        wd = (d.weekday() + 1) % 7
        x, y = gx + wk * step, gy + wd * step
        lv = level(n)
        if lv:
            b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{c["heat"][lv]}" class="pop"{delay(.6 + wk*.035)}/>')
        else:
            b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{c["heat"][0]}" class="fi"{delay(.3 + wk*.02)}/>')
        if d == days[-1][0] and n > 0:
            b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="none" stroke="{c["heat"][lv]}" stroke-width="2" class="ping"/>')
        if d.day <= 7 and wd == 0 and d.month != last_month and wk < weeks - 1:
            b.append(T(x, gy - 12, MONTHS[d.month - 1], 12, c["muted"], fam="mono"))
            last_month = d.month
    gy2 = gy + 7 * step + 26
    u = s["updated"]
    b.append(T(48, gy2, f"Updated on {MONTHS_LONG[u.month-1]} {u.day}, {u.year}", 13, c["muted"]))
    lx = W - 48
    b.append(T(lx, gy2, "More", 13, c["muted"], anchor="end"))
    lx -= measure("More", 13) + 10
    for k in range(4, -1, -1):
        lx -= 13
        b.append(f'<rect x="{lx}" y="{gy2-11}" width="12" height="12" rx="3" fill="{c["heat"][k]}"/>')
        lx -= 3
    b.append(T(lx - 7, gy2, "Less", 13, c["muted"], anchor="end"))

    # languages
    ly = gy2 + 34
    b.append(f'<rect x="48" y="{ly}" width="{W-96}" height="1" fill="{c["line"]}"/>')
    b += eyebrow(48, ly + 42, "Languages in my repositories", c, c["amber"])
    bx, by, bw = 48, ly + 66, W - 96
    x = bx
    cols = c["lang"] + [c["dim"]]
    for i, (name, pct) in enumerate(s["langs"]):
        w = bw * pct / 100
        b.append(f'<rect x="{x:.1f}" y="{by}" width="{max(w-3,2):.1f}" height="10" rx="5" fill="{cols[i]}" class="gx"{delay(1.2 + i*.25)}/>')
        x += w
    x = bx
    for i, (name, pct) in enumerate(s["langs"]):
        pw = measure(name, 15, 500)
        p = f"{pct:.1f} %"
        b.append(f'<g class="fu"{delay(1.4 + i*.2)}><circle cx="{x+5}" cy="{by+40}" r="5" fill="{cols[i]}"/>' +
                 T(x + 16, by + 45, name, 15, c["text"], 500) + T(x + 24 + pw, by + 45, p, 14, c["muted"], fam="mono") + '</g>')
        x += 24 + pw + measure(p, 14, fam="mono") + 30
    H2 = by + 80
    body = "".join(b).replace(f'height="{H-1}"', f'height="{H2-1}"', 1)
    alt = (f"GitHub stats: {s['total']} contributions in the last year, {s['active']} active days, "
           f"longest streak of {s['best']} days, {s['repos']} public repositories. Languages: "
           + ", ".join(f"{n} {p:.1f}%" for n, p in s["langs"]) + ".")
    return svg_doc(W, H2, body, alt, gradient("g", c))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="JSON with the data (offline)")
    args = ap.parse_args()
    if args.data:
        data = load(args.data)
    else:
        token = os.environ.get("STATS_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("Missing GITHUB_TOKEN (or STATS_TOKEN).")
        data = fetch(token)
    s = summarize(data)
    for th in ("dark", "light"):
        write(f"stats-{th}.svg", panel(th, s))
