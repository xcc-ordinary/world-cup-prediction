#!/usr/bin/env python3
"""
Fetch and parse World Cup data from Wikipedia.

Usage:
    python fetch_worldcup_data.py <YEAR>    # Get full tournament data
    python fetch_worldcup_data.py 2026 --qual  # Get qualification data only

Output: JSON with structured tournament data.
"""

import sys, json, re


def fetch_wikipedia(year: int) -> str:
    """Fetch the Wikipedia page for a given World Cup year using urllib."""
    import urllib.request
    url = f"https://en.wikipedia.org/wiki/{year}_FIFA_World_Cup"
    req = urllib.request.Request(url, headers={"User-Agent": "WorldCupSkill/1.0"})
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode("utf-8")


def parse_teams(html: str) -> list[dict]:
    """Extract qualified teams and basic info from the page."""
    teams = []
    # Find team mentions in group tables
    # Wikipedia uses wikitable class for group standings
    team_pattern = re.compile(
        r'<a href="/wiki/([^"]+)_national_football_team" title="[^"]*">([^<]+)</a>'
    )
    seen = set()
    for match in team_pattern.finditer(html):
        slug = match.group(1)
        name = match.group(2)
        if slug not in seen:
            seen.add(slug)
            teams.append({"slug": slug, "name": name})
    return teams


def parse_group_tables(html: str) -> dict:
    """
    Extract group stage standings tables.
    Returns: {group_letter: [team_stats, ...]}
    """
    groups = {}
    group_pattern = re.compile(
        r'<span class="mw-headline" id="Group_([A-L])">Group \1</span>(.*?)(?=<span class="mw-headline" id="Group_|$)',
        re.DOTALL,
    )
    for match in group_pattern.finditer(html):
        letter = match.group(1)
        section = match.group(2)
        # Parse wikitable rows
        tables = re.findall(r'<table class="wikitable.*?</table>', section, re.DOTALL)
        if tables:
            groups[letter] = _parse_standings_table(tables[0])
    return groups


def _parse_standings_table(table_html: str) -> list[dict]:
    """Parse a Wikipedia standings wikitable into structured data."""
    rows = re.findall(r"<tr>(.*?)</tr>", table_html, re.DOTALL)
    standings = []
    for row in rows:
        cells = re.findall(r"<t[dh].*?>(.*?)</t[dh]>", row, re.DOTALL)
        if len(cells) < 4:
            continue
        # Clean HTML tags from cells
        clean = [re.sub(r"<[^>]+>", "", c).strip() for c in cells]
        # Typical format: Pos, Team, Pld, W, D, L, GF, GA, GD, Pts
        if clean[0].isdigit():
            standings.append(
                {
                    "pos": int(clean[0]),
                    "team": clean[1] if len(clean) > 1 else "",
                    "pld": int(clean[2]) if len(clean) > 2 else 0,
                    "w": int(clean[3]) if len(clean) > 3 else 0,
                    "d": int(clean[4]) if len(clean) > 4 else 0,
                    "l": int(clean[5]) if len(clean) > 5 else 0,
                    "gf": int(clean[6]) if len(clean) > 6 else 0,
                    "ga": int(clean[7]) if len(clean) > 7 else 0,
                    "gd": int(clean[8]) if len(clean) > 8 else 0,
                    "pts": int(clean[9]) if len(clean) > 9 else 0,
                }
            )
    return standings


def parse_knockout_results(html: str) -> list[dict]:
    """Extract knockout stage match results."""
    matches = []
    # Look for knockout round sections
    ko_sections = [
        "Round of 16",
        "Quarter-finals",
        "Semi-finals",
        "Final",
        "Third place",
    ]
    for section in ko_sections:
        section_pattern = re.compile(
            rf'<span class="mw-headline" id="{re.escape(section)}[^"]*">.*?</span>(.*?)(?=<span class="mw-headline"|$)',
            re.DOTALL,
        )
        for sm in section_pattern.finditer(html):
            content = sm.group(1)
            # Find score patterns like "2–1" or "1–1 (a.e.t.)"
            scores = re.findall(
                r"(\d+)\s*[–-]\s*(\d+)(?:\s*\(a\.e\.t\.\))?(?:\s*\(.*?penalty.*?(\d+)\s*[–-]\s*(\d+).*?\))?",
                content,
            )
            # Find team names near scores
            team_refs = re.findall(
                r'<a href="/wiki/[^"]*national_football_team"[^>]*>([^<]+)</a>',
                content,
            )
            for i in range(0, len(team_refs) - 1, 2):
                if i // 2 < len(scores):
                    s = scores[i // 2]
                    matches.append(
                        {
                            "round": section,
                            "team_a": team_refs[i],
                            "team_b": team_refs[i + 1],
                            "score_a": int(s[0]),
                            "score_b": int(s[1]),
                            "penalty_a": int(s[2]) if len(s) > 2 and s[2] else None,
                            "penalty_b": int(s[3]) if len(s) > 2 and s[3] else None,
                        }
                    )
    return matches


if __name__ == "__main__":
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2022
    print(f"Fetching {year} World Cup data from Wikipedia...")
    html = fetch_wikipedia(year)
    teams = parse_teams(html)
    groups = parse_group_tables(html)
    knockout = parse_knockout_results(html)

    output = {
        "year": year,
        "source": f"https://en.wikipedia.org/wiki/{year}_FIFA_World_Cup",
        "teams": teams,
        "group_stage": groups,
        "knockout": knockout,
    }

    print(json.dumps(output, ensure_ascii=False, indent=2))
    print(f"\nFound {len(teams)} teams, {len(groups)} groups, {len(knockout)} knockout matches")
