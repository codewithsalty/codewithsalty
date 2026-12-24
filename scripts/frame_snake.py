"""Recolour the generated contribution snake and set it in a panel that matches the profile."""
import re
import sys

CELLS = ["#34151F", "#8A1A36", "#BE1E42", "#EC2450", "#FF6B86"]
SNAKE, EDGE = "#FFE9ED", "#57222F"
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono','Courier New',monospace"


def frame(source):
    match = re.search(r"<svg\b[^>]*>(.*)</svg>", source, re.S)
    view = re.search(r'viewBox="([^"]+)"', source)
    if not match or not view:
        raise SystemExit("snake.svg does not look like an SVG with a viewBox")
    _, _, width, height = map(float, view.group(1).split())
    inner = re.sub(r"<desc>.*?</desc>", "", match.group(1), flags=re.S)
    colours = [f"--cb:{EDGE}", f"--cs:{SNAKE}", f"--ce:{CELLS[0]}"]
    colours += [f"--c{i}:{c}" for i, c in enumerate(CELLS)]
    inner = re.sub(r":root\{[^}]*\}", ":root{" + ";".join(colours) + "}", inner, count=1)

    grid_h = 952 * height / width
    total = round(62 + grid_h + 8)
    legend = "".join(
        f'<rect x="{826 + i * 20}" y="24" width="14" height="14" rx="3" fill="{c}" stroke="{EDGE}"/>'
        for i, c in enumerate(CELLS)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{total}" viewBox="0 0 1000 {total}" role="img" '
        'aria-label="A snake eating my GitHub contributions from the last 12 months">'
        f"<style>.t{{font-family:{FONT}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
        '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0D0507"/><stop offset=".5" stop-color="#1A060C"/>'
        '<stop offset="1" stop-color="#0D0507"/></linearGradient></defs>'
        f'<rect x="1" y="1" width="998" height="{total - 2}" rx="12" fill="url(#bg)" stroke="#5A1526" stroke-width="1.5"/>'
        '<text class="t" x="28" y="37" font-size="17" font-weight="800" fill="#F0F0F0">CONTRIBUTION SNAKE</text>'
        '<text class="t" x="228" y="37" font-size="13.5" fill="#B9C0C8">last 12 months, eaten one commit at a time</text>'
        '<text class="t" x="816" y="36" font-size="13" text-anchor="end" fill="#B9C0C8">less</text>'
        f'{legend}<text class="t" x="932" y="36" font-size="13" fill="#B9C0C8">more</text>'
        f'<svg x="24" y="62" width="952" height="{grid_h:.1f}" viewBox="{view.group(1)}">{inner}</svg></svg>\n'
    )


if __name__ == "__main__":
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        result = frame(f.read())
    with open(path, "w", encoding="utf-8") as f:
        f.write(result)
