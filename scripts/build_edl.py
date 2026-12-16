"""Build raw/edit/edl_<clip>.json: chosen takes in story order, drop every gap >= 0.15 s.
Usage: python3 scripts/build_edl.py take02
Cut edges sit on Scribe word boundaries with 40 ms lead-in / 70 ms tail pads (video-use rules 6-7)."""
import json, sys
from pathlib import Path

CLIP = sys.argv[1] if len(sys.argv) > 1 else "take01"
edit = Path("raw/edit")
words = [w for w in json.load(open(edit / f"transcripts/{CLIP}.json"))["words"] if w["type"] == "word"]
CLIPS = {  # (beat, first word start, last word end) in source seconds, in output order
    "take01": [  # Clear Evidence reel: problem-first hook
        ("HOOK/PROBLEM", 23.94, 32.66),
        ("WHO IT'S FOR", 0.36, 22.88),
        ("WHAT MEMBERS GET", 33.24, 47.08),
        ("CTA", 47.68, 52.30),
    ],
    "take02": [  # Four reasons reel: best take of each line, trimmed to ~57 s
        ("HOOK", 0.22, 6.14),
        ("R1 PAYWALLS", 9.86, 10.60), ("R1 PAYWALLS", 17.54, 20.82), ("R1 PAYWALLS", 26.50, 27.84),
        ("R1 PAYWALLS", 35.18, 39.12),
        ("R2 JARGON", 79.58, 83.22), ("R2 JARGON", 87.36, 89.46),
        ("R3 MOVING", 117.00, 119.02), ("R3 MOVING", 149.76, 153.26),
        ("R4 COMMERCIAL", 156.56, 158.60), ("R4 COMMERCIAL", 166.32, 169.62), ("R4 COMMERCIAL", 195.50, 199.70),
        ("SOLUTION", 205.28, 208.24), ("SOLUTION", 227.00, 229.88), ("SOLUTION", 235.56, 237.90),
        ("SOLUTION", 242.66, 245.24), ("SOLUTION", 254.72, 256.96), ("SOLUTION", 261.52, 263.58),
        ("CTA", 278.48, 283.32),
    ],
    "launch-step2": [  # Step 2 of 3: launch. Opens on the strongest line (name = plan vs cost)
        ("HOOK", 20.52, 23.14), ("HOOK", 27.68, 30.74),
        ("SETUP", 3.48, 6.98), ("SETUP", 15.34, 16.66),
        ("EXPLAIN", 43.78, 54.24),
        ("EXISTING", 69.24, 79.12),
        ("NURTURE", 86.30, 87.68), ("NURTURE", 95.50, 97.38),
        ("CTA", 103.04, 104.82), ("CTA", 108.70, 110.32),
    ],
    "plan-step1": [  # Step 1 of 3: plan. Two takes joined (Plan.MOV then "Plan 12/11/26.MOV" from 75.13 s)
        ("HOOK", 13.74, 21.56),
        ("SETUP", 24.04, 31.82),
        ("BODY1", 46.60, 50.56), ("BODY1", 56.58, 67.44),
        ("BODY2", 78.11, 88.35), ("BODY2", 92.03, 93.95),
        ("BODY3", 100.35, 109.11),
        ("CTA", 114.11, 123.01),
    ],
    "nurture-step3": [  # Step 3 of 3: nurture. One clean take; false start at 1.38 s dropped
        ("HOOK", 5.80, 11.36),
        ("SETUP", 16.76, 19.96),
        ("BODY1", 24.54, 38.74),
        ("BODY2", 43.32, 47.32),
        ("BODY3", 50.98, 61.80),
        ("BODY4", 65.18, 68.86),
        ("CTA", 71.66, 85.26),
    ],
    "five-signs": [  # "is the protocol for you? 5 signs" (filmed 21 Nov, edited 8 Dec), one clean take
        ("HOOK", 0.30, 2.06), ("SETUP", 2.60, 4.46),
        ("S1", 4.86, 9.60), ("S2", 9.94, 14.46), ("S3", 14.60, 18.58),
        ("S4", 18.96, 24.12), ("S5", 24.62, 30.90), ("CTA", 31.02, 36.60),
    ],
    "naming": [  # my programme: naming it (filmed 15 Dec); second "two jobs" take, the restarted CTA's final take
        ("HOOK", 1.58, 6.52), ("JOBS", 21.42, 30.86), ("PLAIN", 31.20, 37.04),
        ("REAL", 39.80, 50.22), ("BOOKLET", 56.54, 68.82), ("CTA", 88.20, 92.84),
    ],
    "niacinamide": [  # Clear Evidence: niacinamide + vitamin c myth (filmed 15 Dec); third "worry" take, "the niacinamide--" restart dropped
        ("HOOK", 2.78, 6.80),
        ("WORRY", 28.46, 34.40),
        ("HEAT", 34.80, 41.96),
        ("STABLE", 42.56, 48.86),
        ("PERCENT", 54.66, 62.12),
        ("CTA", 62.50, 68.86),
    ],
    "retinoids": [  # Clear Evidence: retinoids, the lock and the keys (3 Dec), one clean take
        ("HOOK", 0.20, 3.90),
        ("LOCKS", 4.18, 22.10),
        ("TRETINOIN", 22.50, 35.60),
        ("RETINAL", 36.48, 49.80),
        ("RETINOL", 50.14, 58.70),
        ("CLIENT", 58.96, 68.10),
        ("CTA", 68.48, 85.50),
    ],
    "black-friday": [  # Black Friday doors open (27 Nov): stumbles cut ("the Clear Code do--", "one research...")
        ("HOOK", 0.84, 4.14),
        ("SETUP", 5.30, 6.48), ("SETUP", 9.46, 12.28),
        ("PROTOCOL", 14.32, 27.38),
        ("PRICES", 29.38, 44.98),
        ("EVIDENCE", 54.22, 76.18),
        ("CTA", 77.80, 83.16), ("CTA", 85.42, 86.56),
    ],
    "why-created": [  # Why I created the protocol: the "one appointment at a time" take opens it (no spoken hook; on-screen hook)
        ("SETUP", 34.66, 42.28),
        ("BODY1", 47.62, 50.36), ("BODY1", 65.68, 73.20),
        ("BODY2", 82.12, 87.24),
        ("BODY3", 91.10, 94.06), ("BODY3", 103.82, 106.88), ("BODY3", 112.64, 114.50), ("BODY3", 117.24, 121.06),
        ("CTA", 124.02, 129.70), ("CTA", 134.50, 140.26),
    ],
    "newhome": [  # New site announcement: second Protocol take, "doors open ... twenty-seventh" take for the close
        ("HOOK", 1.10, 4.84),
        ("PROTOCOL", 29.04, 34.90), ("PROTOCOL", 41.94, 44.60),
        ("SNEAK", 49.32, 50.70),
        ("EVIDENCE", 56.06, 57.12), ("EVIDENCE", 57.98, 58.88), ("EVIDENCE", 65.56, 68.80),
        ("DOORS", 99.88, 102.78),
        ("CTA", 113.68, 118.42),
    ],
    "further-testing": [  # further testing: when an acne client isn't improving (filmed 15 Dec); restarts on the test list and the gp line dropped
        ("HOOK", 1.94, 5.76),
        ("ONE", 6.38, 11.56),
        ("TWO", 12.22, 15.20),
        ("THREE", 15.84, 16.62), ("THREE", 20.84, 28.50),
        ("TESTS", 44.34, 46.78), ("TESTS", 49.54, 53.44), ("TESTS", 70.48, 74.26),
        ("GP", 81.90, 91.18),
        ("CTA", 101.18, 107.90),
    ],
    "evidence-step": [  # Clear Evidence: one take, long reading pauses removed, the false start "with what," dropped
        ("HOOK", 1.50, 5.42),
        ("SETUP", 11.06, 26.46),
        ("PROBLEM", 32.18, 47.42),
        ("SOLUTION", 49.38, 67.18),
        ("COVERS", 76.48, 83.72), ("COVERS", 91.84, 94.76),
        ("CTA", 101.80, 112.20),
    ],
}
SECTIONS = CLIPS[CLIP]
GAP = 0.15
# cut pads (lead-in, tail); take02 is tighter: you lean toward the phone right after your last word
PRE, POST = {"take02": (0.03, 0.04)}.get(CLIP, (0.04, 0.07))
ranges = []
for beat, a, b in SECTIONS:
    ws = [w for w in words if w["start"] >= a - 0.01 and w["start"] <= b + 0.01]
    run = [ws[0]]
    for prev, w in zip(ws, ws[1:]):
        if w["start"] - prev["end"] >= GAP:
            ranges.append((beat, run)); run = []
        run.append(w)
    ranges.append((beat, run))

# padded spans; merge neighbours when the cut would remove < 0.12 s (a cut that small just jitters)
spans = []
for beat, run in ranges:
    s, e = max(0.0, run[0]["start"] - PRE), run[-1]["end"] + POST
    if spans and spans[-1][0] == beat and s - spans[-1][2] < 0.12:
        spans[-1] = (beat, spans[-1][1], e, spans[-1][3] + run)
    else:
        spans.append((beat, s, e, run))
# extra breathing room after a section's last word, so the next section doesn't slam in
TAIL = {"nurture-step3": {"BODY4": 0.40}}.get(CLIP, {})
for k in range(len(spans)):
    beat = spans[k][0]
    if beat in TAIL and (k + 1 == len(spans) or spans[k + 1][0] != beat):
        spans[k] = (beat, spans[k][1], spans[k][2] + TAIL[beat], spans[k][3])
# hard stop for a section's last span: you reach forward to pause the teleprompter right after the word
CLAMP = {"naming": {"HOOK": 6.46}}.get(CLIP, {})
for k in range(len(spans)):
    beat = spans[k][0]
    if beat in CLAMP and (k + 1 == len(spans) or spans[k + 1][0] != beat):
        spans[k] = (beat, spans[k][1], min(spans[k][2], CLAMP[beat]), spans[k][3])
out, t = [], 0.0
for beat, s, e, run in spans:
    # never overlap the next kept word's lead-in within the same continuous source run
    out.append({"source": CLIP, "start": round(s, 3), "end": round(e, 3), "beat": beat,
                "quote": " ".join(w["text"] for w in run), "output_start": round(t, 3)})
    t += e - s
edl = {"version": 1, "sources": {CLIP: str(Path(f"raw/{CLIP}.mp4").resolve())},
       "ranges": out, "grade": "null"  # no grade: keep the lighting as filmed (user, 3 Dec 2026)
                
                 + (",scale=1440:2560:flags=lanczos" if CLIP in ("launch-step2", "plan-step1", "nurture-step3", "evidence-step", "newhome", "why-created", "retinoids", "five-signs", "niacinamide", "naming") else ""),
       "overlays": [], "total_duration_s": round(t, 3)}
json.dump(edl, open(edit / f"edl_{CLIP}.json", "w"), indent=2)
for r in out:
    print(f'{r["output_start"]:6.2f}  [{r["start"]:6.2f}-{r["end"]:6.2f}] {r["beat"][:12]:12} {r["quote"][:70]}')
print(f"segments={len(out)} total={t:.2f}s")
