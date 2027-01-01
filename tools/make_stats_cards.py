#!/usr/bin/env python3
"""Draw self-hosted SVG stat cards for the profile README.

Generates assets/github-stats.svg, assets/top-langs.svg, optional assets/streak.svg,
and assets/stats.json, and stamps content hashes into README.md so GitHub's image
proxy serves updated cards immediately.
"""

import collections
import datetime
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request

USER = os.environ.get("PROFILE_USER", "nirlep1204")
TOKEN = (
    os.environ.get("STATS_TOKEN")
    or os.environ.get("GITHUB_TOKEN")
    or os.environ.get("GH_TOKEN")
)
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

# Tokyo Night palette
BG, TITLE, TEXT, ICON, MUTED = "#1a1b27", "#70a5fd", "#38bdad", "#bf91f3", "#8a92b2"

LANG_COLOR = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "C++": "#f34b7d",
    "C": "#555555",
    "Go": "#00ADD8",
    "Shell": "#89e051",
    "SQL": "#e38c00",
    "Jupyter": "#DA5B0B",
    "Dockerfile": "#384d54",
}

EXT = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".html": "HTML",
    ".htm": "HTML",
    ".css": "CSS",
    ".scss": "CSS",
    ".c": "C",
    ".h": "C",
    ".cpp": "C++",
    ".cc": "C++",
    ".hpp": "C++",
    ".go": "Go",
    ".sh": "Shell",
    ".bash": "Shell",
    ".sql": "SQL",
    ".ipynb": "Jupyter",
}

SKIP_DIR = re.compile(
    r"(^|/)("
    r"node_modules|vendor|bower_components|third_party|external|"
    r"build|dist|out|bin|obj|\.next|\.nuxt|__pycache__|\.venv|venv"
    r")(/|$)"
)
SKIP_FILE = re.compile(r"(\.min\.(js|css)|package-lock\.json)$")


def api(path):
    url = path if path.startswith("http") else "https://api.github.com/" + path
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-stats-card",
    }
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r), r.headers.get("Link", "")
    except urllib.error.HTTPError as e:
        print(f"  ! {url} -> HTTP {e.code}", file=sys.stderr)
        return None, ""


def paged(path):
    url, out = path, []
    while url:
        data, link = api(url)
        if not data:
            break
        out.extend(data)
        m = re.search(r'<([^>]+)>;\s*rel="next"', link)
        url = m.group(1) if m else None
    return out


def public_repos():
    return [
        r
        for r in paged(f"users/{USER}/repos?per_page=100")
        if not r.get("fork") and not r.get("archived") and r.get("name") != USER
    ]


def language_bytes(repos):
    total = collections.Counter()
    for repo in repos:
        tree, _ = api(f"repos/{USER}/{repo['name']}/git/trees/HEAD?recursive=1")
        if not tree or "tree" not in tree:
            continue
        for node in tree["tree"]:
            if node.get("type") != "blob":
                continue
            path = node["path"]
            if SKIP_DIR.search(path) or SKIP_FILE.search(path):
                continue
            tail = path.rsplit("/", 1)[-1]
            ext = tail[tail.rfind(".") :].lower() if "." in tail else ""
            lang = EXT.get(ext)
            if lang:
                total[lang] += node.get("size", 0)
    return total


def count(query):
    data, _ = api(f"search/issues?q={query}&per_page=1")
    if not data or "total_count" not in data:
        return None
    return data["total_count"]


def load_known():
    try:
        with open(os.path.join(OUT, "stats.json"), encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def keep_best(fresh, known, key):
    if fresh is not None:
        return fresh, True
    return known.get(key), False


def esc(s):
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def group(n):
    return f"{n:,}"


FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Helvetica, Arial, sans-serif"

ICONS = {
    "star": (
        "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 "
        ".416 1.279l-3.046 2.97.719 4.192a.75.75 0 0 1-1.088.791L8 "
        "12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 "
        "6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 "
        ".25Z"
    ),
    "commit": (
        "M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 "
        "0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 "
        "1.5ZM10.5 7.75a2.5 2.5 0 1 0-5 0 2.5 2.5 0 0 0 5 0Z"
    ),
    "pr": (
        "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 "
        "0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 "
        "1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 "
        "0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 "
        "3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 "
        "0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75"
        ".75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z"
    ),
    "issue": (
        "M8 9.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM8 0a8 8 0 1 1 0 "
        "16A8 8 0 0 1 8 0ZM1.5 8a6.5 6.5 0 1 0 13 0 6.5 6.5 0 0 0-13 0Z"
    ),
    "repo": (
        "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 "
        "0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 "
        "0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 "
        "11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 "
        "9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a"
        ".25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0L5.4 15.7a.25.25 "
        "0 0 1-.4-.2Z"
    ),
}


def card_open(w, h, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
        f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>\n'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" fill="{BG}" '
        f'stroke="#2c3050"/>\n'
    )


def stats_card(stats, name):
    w, h = 460, 195
    s = card_open(
        w,
        h,
        f"{name}'s GitHub stats",
        ", ".join(f"{group(v)} {k}" for k, v, _ in stats),
    )
    s += (
        f'<text x="25" y="33" fill="{TITLE}" font-family="{FONT}" font-size="16" '
        f'font-weight="600">{esc(name)}\u2019s GitHub Stats</text>\n'
    )
    s += f'<line x1="25" y1="45" x2="{w - 25}" y2="45" stroke="#2c3050"/>\n'

    y = 72
    for label, value, icon in stats:
        s += (
            f'<g transform="translate(25,{y - 12}) scale(0.9)" fill="{ICON}">'
            f'<path d="{ICONS[icon]}"/></g>\n'
        )
        s += (
            f'<text x="50" y="{y}" fill="{TEXT}" font-family="{FONT}" '
            f'font-size="14">{esc(label)}</text>\n'
        )
        s += (
            f'<text x="{w - 25}" y="{y}" fill="{TEXT}" font-family="{FONT}" '
            f'font-size="14" font-weight="700" text-anchor="end">{group(value)}</text>\n'
        )
        y += 25
    return s + "</svg>\n"


def langs_card(totals, top=6):
    w, h = 360, 195
    items = totals.most_common(top)
    grand = sum(totals.values()) or 1
    s = card_open(
        w,
        h,
        "Most used languages",
        ", ".join(f"{k} {100 * v / grand:.1f}%" for k, v in items),
    )
    s += (
        f'<text x="25" y="33" fill="{TITLE}" font-family="{FONT}" font-size="16" '
        f'font-weight="600">Most Used Languages</text>\n'
    )
    s += f'<line x1="25" y1="45" x2="{w - 25}" y2="45" stroke="#2c3050"/>\n'

    bar_x, bar_y, bar_w, bar_h = 25, 60, w - 50, 9
    s += (
        f'<clipPath id="bar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" '
        f'height="{bar_h}" rx="{bar_h // 2}"/></clipPath>\n<g clip-path="url(#bar)">\n'
    )
    x = float(bar_x)
    for name, value in items:
        seg = bar_w * value / grand
        s += (
            f'<rect x="{x:.2f}" y="{bar_y}" width="{seg + 0.5:.2f}" '
            f'height="{bar_h}" fill="{LANG_COLOR.get(name, MUTED)}"/>\n'
        )
        x += seg
    if x < bar_x + bar_w:
        s += (
            f'<rect x="{x:.2f}" y="{bar_y}" width="{bar_x + bar_w - x:.2f}" '
            f'height="{bar_h}" fill="#2c3050"/>\n'
        )
    s += "</g>\n"

    for i, (name, value) in enumerate(items):
        col, row = i % 2, i // 2
        lx, ly = 25 + col * 165, 95 + row * 24
        s += (
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" '
            f'fill="{LANG_COLOR.get(name, MUTED)}"/>\n'
        )
        s += (
            f'<text x="{lx + 17}" y="{ly}" fill="{TEXT}" font-family="{FONT}" '
            f'font-size="12">{esc(name)}</text>\n'
        )
        s += (
            f'<text x="{lx + 150}" y="{ly}" fill="{MUTED}" font-family="{FONT}" '
            f'font-size="12" text-anchor="end">{100 * value / grand:.1f}%</text>\n'
        )
    return s + "</svg>\n"


CALENDAR_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def graphql(query, variables):
    body = json.dumps({"query": query, "variables": variables}).encode()
    headers = {"Content-Type": "application/json", "User-Agent": "profile-stats-card"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            payload = json.load(r)
    except urllib.error.HTTPError as e:
        print(f"  ! graphql -> HTTP {e.code}", file=sys.stderr)
        return None
    if payload.get("errors"):
        print(f"  ! graphql -> {payload['errors'][0].get('message')}", file=sys.stderr)
        return None
    return payload.get("data")


def contribution_days(created):
    today = datetime.date.today()
    start = datetime.date(created.year, created.month, created.day)
    days, year = {}, start.year
    while year <= today.year:
        a = max(start, datetime.date(year, 1, 1))
        b = min(today, datetime.date(year, 12, 31))
        if a > b:
            year += 1
            continue
        data = graphql(
            CALENDAR_QUERY,
            {
                "login": USER,
                "from": a.isoformat() + "T00:00:00Z",
                "to": b.isoformat() + "T23:59:59Z",
            },
        )
        if data is None:
            return None
        try:
            weeks = data["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        except (KeyError, TypeError):
            return None
        for week in weeks:
            for day in week["contributionDays"]:
                date = datetime.date.fromisoformat(day["date"])
                if start <= date <= today:
                    days[date] = day["contributionCount"]
        year += 1
    return days


def streaks(days):
    if not days:
        return None
    today = datetime.date.today()
    total = sum(days.values())

    longest = best = None
    run_start = None
    for date in sorted(days):
        if days[date] > 0:
            if run_start is None:
                run_start = date
            run = (date - run_start).days + 1
            if best is None or run > best:
                best, longest = run, (run_start, date)
        else:
            run_start = None

    cursor = today
    if days.get(today, 0) == 0:
        cursor = today - datetime.timedelta(days=1)
    current, current_end = 0, cursor
    while days.get(cursor, 0) > 0:
        current += 1
        cursor -= datetime.timedelta(days=1)
    current_start = cursor + datetime.timedelta(days=1)

    return {
        "streak_total": total,
        "streak_current": current,
        "streak_current_from": current_start.isoformat() if current else None,
        "streak_current_to": current_end.isoformat() if current else None,
        "streak_longest": best or 0,
        "streak_longest_from": longest[0].isoformat() if longest else None,
        "streak_longest_to": longest[1].isoformat() if longest else None,
        "streak_first_day": min(days).isoformat(),
        "streak_as_of": today.isoformat(),
    }


def pretty(iso, with_year=True):
    if not iso:
        return ""
    d = datetime.date.fromisoformat(iso)
    out = f"{d.strftime('%b')} {d.day}"
    return f"{out}, {d.year}" if with_year else out


def streak_card(st):
    w, h = 495, 195
    cols = w / 3.0
    s = card_open(
        w,
        h,
        "Contribution streak",
        f"{st['streak_total']} contributions, current streak {st['streak_current']} days, "
        f"longest {st['streak_longest']} days",
    )

    for i in (1, 2):
        s += (
            f'<line x1="{cols * i:.1f}" y1="30" x2="{cols * i:.1f}" '
            f'y2="{h - 30}" stroke="#2c3050"/>\n'
        )

    def column(cx, big, label, under, highlight=False):
        colour = ICON if highlight else TITLE
        return (
            f'<text x="{cx:.1f}" y="78" fill="{colour}" font-family="{FONT}" '
            f'font-size="28" font-weight="700" text-anchor="middle">{esc(big)}</text>\n'
            f'<text x="{cx:.1f}" y="106" fill="{TEXT}" font-family="{FONT}" '
            f'font-size="13" text-anchor="middle">{esc(label)}</text>\n'
            f'<text x="{cx:.1f}" y="128" fill="{MUTED}" font-family="{FONT}" '
            f'font-size="11" text-anchor="middle">{esc(under)}</text>\n'
        )

    first = pretty(st.get("streak_first_day"))
    s += column(cols * 0.5, group(st["streak_total"]), "Total Contributions", f"{first} \u2013 Present")

    if st["streak_current"]:
        span = f"{pretty(st['streak_current_from'], False)} \u2013 {pretty(st['streak_current_to'], False)}"
    else:
        span = "\u2014"
    s += column(cols * 1.5, group(st["streak_current"]), "Current Streak", span, highlight=True)

    if st["streak_longest"]:
        span = f"{pretty(st['streak_longest_from'], False)} \u2013 {pretty(st['streak_longest_to'], False)}"
    else:
        span = "\u2014"
    s += column(cols * 2.5, group(st["streak_longest"]), "Longest Streak", span)

    if st.get("streak_as_of") != datetime.date.today().isoformat():
        s += (
            f'<text x="{w // 2}" y="{h - 14}" fill="{MUTED}" font-family="{FONT}" '
            f'font-size="10" text-anchor="middle">as of {pretty(st.get("streak_as_of"))}</text>\n'
        )
    return s + "</svg>\n"


README = os.path.join(os.path.dirname(OUT), "README.md")
STREAK_START = "<!-- streak-card:start -->"
STREAK_END = "<!-- streak-card:end -->"


def sync_streak_block(text):
    if STREAK_START not in text or STREAK_END not in text:
        return text
    path = os.path.join(OUT, "streak.svg")
    if os.path.exists(path):
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()[:8]
        body = (
            '\n<p align="center">\n'
            f'  <img height="175" src="assets/streak.svg?h={digest}" '
            'alt="Contribution streak: total contributions, current streak and longest streak">\n'
            "</p>\n"
        )
    else:
        body = "\n"
    head = text[: text.index(STREAK_START) + len(STREAK_START)]
    tail = text[text.index(STREAK_END) :]
    return head + body + tail


def stamp_readme():
    try:
        with open(README, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return
    out = text
    for name in ("github-stats.svg", "top-langs.svg", "streak.svg"):
        path = os.path.join(OUT, name)
        try:
            with open(path, "rb") as fh:
                digest = hashlib.sha256(fh.read()).hexdigest()[:8]
        except OSError:
            continue
        out = re.sub(
            rf'src="assets/{re.escape(name)}(\?h=[0-9a-f]+)?"',
            f'src="assets/{name}?h={digest}"',
            out,
        )
    out = sync_streak_block(out)
    if out != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(out)
        print("stamped README with the new card hashes")


def main():
    if not TOKEN:
        print("warning: no token, using unauthenticated public API", file=sys.stderr)
    known = load_known()

    print("fetching repositories...")
    repos = public_repos()
    if not repos:
        print("no repositories came back; refusing to overwrite cards", file=sys.stderr)
        return 1
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    print(f"  {len(repos)} public source repos, {stars} stars")

    user, _ = api(f"users/{USER}")
    user = user or {}
    name = user.get("name") or USER
    if name == USER and known.get("name"):
        name = known["name"]

    commits, _ = api(f"search/commits?q=author:{USER}&per_page=1")
    commits = commits.get("total_count") if commits else None
    prs = count(f"author:{USER}+type:pr")
    issues = count(f"author:{USER}+type:issue")

    fresh = {"commits": commits, "prs": prs, "issues": issues}
    values, stale = {}, []
    for key, got in fresh.items():
        value, is_fresh = keep_best(got, known, key)
        values[key] = value
        if not is_fresh and value is not None:
            stale.append(key)
    if stale:
        print(f"  could not read {', '.join(sorted(stale))}; keeping known figures", file=sys.stderr)
    print(
        "  commits %s, PRs %s, issues %s"
        % tuple(values[k] if values[k] is not None else "unknown" for k in ("commits", "prs", "issues"))
    )

    created = user.get("created_at")
    created = (
        datetime.datetime.strptime(created, "%Y-%m-%dT%H:%M:%SZ").date()
        if created
        else datetime.date(2024, 1, 1)
    )
    days = contribution_days(created) if TOKEN else None
    st = streaks(days) if days else None
    if st and st["streak_total"] == 0:
        st = None
    if not st:
        st = {k: known[k] for k in known if k.startswith("streak_")}
        if not st.get("streak_total"):
            st = {}

    print("reading file trees for language shares...")
    totals = language_bytes(repos)
    if not totals:
        print("no language data; refusing to write an empty card", file=sys.stderr)
        return 1

    rows = [
        ("Total Stars Earned", stars, "star"),
        ("Total Commits", values["commits"], "commit"),
        ("Total PRs", values["prs"], "pr"),
        ("Total Issues", values["issues"], "issue"),
        ("Public Repositories", len(repos), "repo"),
    ]
    rows = [r for r in rows if r[1] is not None]

    os.makedirs(OUT, exist_ok=True)
    cards = [
        ("github-stats.svg", stats_card(rows, name)),
        ("top-langs.svg", langs_card(totals)),
    ]
    if st.get("streak_total") is not None:
        cards.append(("streak.svg", streak_card(st)))
    for filename, svg in cards:
        with open(os.path.join(OUT, filename), "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(f"wrote assets/{filename}")

    stamp_readme()

    keep = dict(known)
    keep.update({k: v for k, v in values.items() if v is not None})
    keep.update({"name": name, "stars": stars, "repos": len(repos)})
    keep.update({k: v for k, v in st.items() if v is not None})
    with open(os.path.join(OUT, "stats.json"), "w", encoding="utf-8") as fh:
        json.dump(keep, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote assets/stats.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
