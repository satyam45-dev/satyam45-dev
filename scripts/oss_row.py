#!/usr/bin/env python3
"""Render one merged-PR row for the README's contributions list.

usage: scripts/oss_row.py <owner/repo> <pr> <stars like 51k> <title> <status, e.g. merged>
writes assets/oss/<repo>-<pr>.svg and prints the README line to paste.
"""
import html, sys

STYLE = ('<style>text{white-space:pre} .m{font-family:ui-monospace,SFMono-Regular,Menlo,'
         'Consolas,&quot;Liberation Mono&quot;,monospace}</style>')
W, H = 820, 40


def fit(s, n):
    return s if len(s) <= n else s[: n - 1] + "…"


def row(repo, pr, stars, title, merged_in):
    name = repo.split("/")[1]
    t = html.escape
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(f'{repo} pull request {pr}, merged: {title}')}">
{STYLE}
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="#14110d" stroke="#3a3128"/>
<circle cx="22" cy="20" r="4" fill="#7ed49a"/>
<text class="m" x="34" y="25" font-size="13" fill="#f3eee4">{t(fit(repo, 22))}</text>
<text class="m" x="222" y="25" font-size="12" fill="#ffb23e">★ {t(stars)}</text>
<text class="m" x="282" y="25" font-size="12" fill="#8a7f6e">#{pr}</text>
<text class="m" x="342" y="25" font-size="12.5" fill="#b5a996">{t(fit(title, 42))}</text>
<text class="m" x="{W-18}" y="25" font-size="12" fill="#7ed49a" text-anchor="end">{t(merged_in)}</text>
</svg>
'''
    path = f"assets/oss/{name}-{pr}.svg"
    open(path, "w").write(svg)
    print(f'<a href="https://github.com/{repo}/pull/{pr}"><img src="./{path}" width="100%" '
          f'alt="{t(repo)} #{pr} merged: {t(title)}" /></a>')


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    row(*sys.argv[1:])
