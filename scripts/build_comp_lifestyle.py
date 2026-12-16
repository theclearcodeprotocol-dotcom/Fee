"""Clear evidence: coming this month in the lifestyle pillar (Cleo cal_lifestyle1), filmed 15 Dec.
B-roll only (iPad scrolling the site and the Sleep and skin paper), no voice: the story is told in
frosted glass cards above the iPad, in the same look as the naming and niacinamide reels.
python3 scripts/build_comp_lifestyle.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "lifestyle"
OUT = ROOT / "edits" / NAME / "index.html"
TOTAL = 24.1  # the first, failed tap on the Lifestyle tile (raw 4.47-6.07s) is cut out

# reuse the house frosted glass styles from the naming reel
src = (ROOT / "edits/naming/index.html").read_text()
style = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
style += """
/* b-roll reel: cards sit on the wall above the iPad, inside the 3:4 grid crop */
.pop .in.panel.top { top:250px; width:900px; }
.panel.top .p-main { font-size:64px; }
.panel.top.long .p-main { font-size:50px; line-height:1.1; }
.panel .p-sub { font:500 34px/1.3 var(--sans); color:var(--ink); letter-spacing:0; margin-top:14px; font-style:normal; }
.dots { font:900 46px/1.2 var(--serif); letter-spacing:-0.04em; margin-top:14px; color:var(--red); }
.dots span { opacity:0; display:inline-block; }
.dots b { font-weight:900; color:var(--ink); opacity:.45; padding:0 10px; }
"""

CARDS = [  # start, end, eyebrow, main, extra class, sub/dots html
    (0.0, 4.0, "For your clients' skin",
     "The biggest thing affecting it might not happen in <i>your treatment room</i>", "long", ""),
    (4.0, 7.4, "New in clear evidence", "The lifestyle pillar", "",
     '<div class="dots"><span>sleep</span><b>·</b><span>stress</span><b>·</b><span>food</span><b>·</b><span>exercise</span></div>'),
    (7.4, 11.4, "Out now", "Sleep and skin", "", '<div class="p-sub">what the research actually shows</div>'),
    (11.4, 15.8, "Lands this week", "The impact of <i>stress</i> on skin", "", ""),
    (15.8, 19.8, "Before the new year", "Food <i>and</i> exercise", "", ""),
    (19.8, TOTAL, "Clear evidence", "Start your reading with <i>7&nbsp;days free</i>", "", '<div class="p-sub">link in bio</div>'),
]

pops, js, sfx = [], [], []
for i, (s, e, eb, main, cls, extra) in enumerate(CARDS, 1):
    dur = min(e, TOTAL) - s - (0.02 if i == len(CARDS) else 0)
    pops.append(
        f'<div id="p{i}" class="clip pop" data-start="{s:.3f}" data-duration="{dur:.3f}" data-track-index="{3 + i}" '
        f'data-track-kind="graphics" data-layout-allow-overlap><div class="in panel top {cls}">'
        f'<div class="tx eyebrow">{eb}</div><div class="tx p-main">{main}</div>{extra}</div></div>')
    if i == 1:
        js.append('tl.set("#p1 .in", { opacity: 1 }, 0);')  # frame 0 is never empty
    else:
        js.append(f'wipe("#p{i}", {s:.3f});')
        sfx.append((s + 0.05, "click-soft.mp3", 0.18))
    if i < len(CARDS):
        js.append(f'tl.to("#p{i} .in", {{ opacity: 0, y: -10, duration: 0.35, ease: "power2.in" }}, {e - 0.37:.3f});')
# the four topics tick in one by one while the Lifestyle tile is tapped
for k, t in enumerate([4.6, 5.15, 5.7, 6.25]):
    js.append(f'tl.fromTo("#p2 .dots span:nth-of-type({k + 1})", {{ opacity: 0, y: 10 }}, '
              f'{{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out", immediateRender: false }}, {t});')

aud = "".join(
    f'<audio id="sfx{j}" class="clip" src="sfx/{f}" data-start="{t:.3f}" data-duration="0.366" '
    f'data-volume="{v}" data-track-index="{40 + j}"></audio>' for j, (t, f, v) in enumerate(sfx))

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="vendor/gsap-3.15.0.min.js"></script>
<style>{style}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <div id="cam">
    <video id="footage" class="clip" src="footage/lifestyle-1080-v2.mp4" data-start="0" data-duration="{TOTAL}" data-track-index="0"
      playsinline muted></video>
  </div>
  {"".join(pops)}
  <div id="seal" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="graphics"><span>c.</span></div>
  {aud}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#cam", {{ scale: 1 }}, {{ scale: 1.04, duration: {TOTAL}, ease: "none", immediateRender: false }}, 0);
function wipe(host, t) {{
  const box = host + " .in";
  tl.fromTo(box, {{ opacity: 0, y: 24, scale: 0.985 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "expo.out", immediateRender: false }}, t);
  const txt = document.querySelectorAll(host + " .in > .tx");
  if (txt.length) tl.fromTo(txt, {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "expo.out", stagger: 0.07, immediateRender: false }}, t + 0.12);
}}
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html)
print(f"wrote {OUT.relative_to(ROOT)}: {len(CARDS)} cards, {len(sfx)} sfx, duration {TOTAL}s")
