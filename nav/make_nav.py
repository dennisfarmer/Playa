"""Draws the navigation tabs (python3 nav/make_nav.py) and writes the row at the top of each README."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
H, FS, CW, ICON = 36, 13, 7.8, 16          # height, font size, character width, icon size
# 16 x 16 line icons
TABS = {
    "playa": ("Playa", '<path d="M2 7.6 8 2.4l6 5.2"/><path d="M3.6 6.6v7h8.8v-7"/><path d="M6.6 13.6V9.8h2.8v3.8"/>'),
    "courseworld": ("Courseworld", '<path d="M8 3 1.2 6.3 8 9.6l6.8-3.3z"/><path d="M4 7.8v3.4c1 1.1 2.4 1.7 4 1.7s3-.6 4-1.7V7.8"/><path d="M14.8 6.3v4"/>'),
    "alexandria": ("Alexandria", '<path d="M2 5.6 8 2.2l6 3.4z"/><path d="M3.8 6v5.8M6.6 6v5.8M9.4 6v5.8M12.2 6v5.8"/><path d="M2 13.6h12"/>'),
    "hypatia": ("Hypatia", '<circle cx="8" cy="3.6" r="1.7"/><circle cx="3.4" cy="12" r="1.7"/><circle cx="12.6" cy="12" r="1.7"/><path d="M7.2 5.1 4.2 10.5M8.8 5.1l3 5.4M5.1 12h5.8"/>'),
    "agents": ("Agents", '<rect x="1.6" y="2.6" width="12.8" height="10.8" rx="1.4"/><path d="m4.4 6 2.2 2-2.2 2M8.4 10.4h3"/>'),
    "recipes": ("Recipes", '<path d="M2.8 7.2h10.4v4.2a2 2 0 0 1-2 2H4.8a2 2 0 0 1-2-2z"/><path d="M1.2 8.6h1.6M13.2 8.6h1.6"/><path d="M5.8 5c-.8-.9.8-1.6 0-2.6M8 5c-.8-.9.8-1.6 0-2.6M10.2 5c-.8-.9.8-1.6 0-2.6"/>'),
    "mouseion": ("Mouseion", '<path d="m1.8 4 1.3 1.3L5.6 2.6M1.8 8.6l1.3 1.3 2.5-2.7"/><path d="M8 4.2h6.2M8 8.8h6.2M8 13.2h6.2"/><rect x="2.2" y="11.8" width="2.8" height="2.8" rx=".6"/>'),
}
THEMES = {   # text, text of the open page, rule, fill of the open tab, accent (GitHub's own tab underline)
    "light": ("#59636e", "#1f2328", "#d1d9e0", "#f6f8fa", "#fd8c73"),
    "dark": ("#9198a1", "#f0f6fc", "#3d444d", "#151b23", "#f78166"),
}


def svg(key, theme, active):
    label, icon = TABS[key]
    soft, ink, rule, fill, accent = THEMES[theme]
    tw = round(len(label) * CW, 1)
    w = round(12 + ICON + 8 + tw + 14)
    color = ink if active else soft
    back = f'<path d="M0 {H}V5a5 5 0 0 1 5-5h{w - 10}a5 5 0 0 1 5 5v{H - 5}z" fill="{fill}"/>' if active else ""
    line = (f'<rect y="{H - 2.5}" width="{w}" height="2.5" fill="{accent}"/>' if active
            else f'<rect y="{H - 1}" width="{w}" height="1" fill="{rule}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" aria-label="{label}">'
            f'{back}{line}<g transform="translate(12 9.5)" fill="none" stroke="{accent if active else soft}" stroke-width="1.3" '
            f'stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
            f'<text x="{12 + ICON + 8}" y="22" textLength="{tw}" font-size="{FS}" font-weight="{600 if active else 400}" fill="{color}" '
            f'font-family="ui-monospace,SFMono-Regular,\'SF Mono\',Menlo,Consolas,\'Liberation Mono\',monospace">{label}</text></svg>\n')


def row(page):
    up = "" if page == "playa" else "../"
    cells = []
    for key, (label, _) in TABS.items():
        on = key == page
        href = f"#{key}" if on else up + ("README.md" if key == "playa" else f"{key}/README.md")
        name = f"{up}nav/{key}{'-on' if on else ''}"
        alt = f"{label} (this page)" if on else label
        cells.append(f'<a href="{href}"><picture><source media="(prefers-color-scheme: dark)" srcset="{name}-dark.svg">'
                     f'<img alt="{alt}" src="{name}-light.svg" height="{H}"></picture></a>')
    return "<!-- nav -->\n<p>" + "".join(cells) + "</p>\n<!-- /nav -->\n\n"


for key in TABS:
    for theme in THEMES:
        (HERE / f"{key}-{theme}.svg").write_text(svg(key, theme, False))
        (HERE / f"{key}-on-{theme}.svg").write_text(svg(key, theme, True))
    f = ROOT / ("README.md" if key == "playa" else f"{key}/README.md")
    s = re.sub(r"\A<!-- nav -->.*?<!-- /nav -->\n\n", "", f.read_text(), flags=re.S)
    s = re.sub(r"\n\[Back to Playa\]\(\.\./README\.md\)\n\Z", "", s).rstrip("\n") + "\n"
    f.write_text(row(key) + s)
