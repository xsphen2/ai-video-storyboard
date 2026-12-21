#!/usr/bin/env python3
"""Topic -> AI video shot list, scene prompts and storyboard CSV (no API key)."""
import csv
import sys

BEATS = [
    ("hook", "Close-up: {topic} grabs attention in 3 seconds", 3.0),
    ("context", "Wide shot: why {topic} matters right now", 6.0),
    ("problem", "Hands-on shot showing the pain point", 6.0),
    ("solution", "Hero shot of {topic} solving it, smooth push-in", 8.0),
    ("proof", "Split screen with a concrete result overlay", 6.0),
    ("cta", "Logo card: follow and try {topic} today", 3.0),
]

def build_storyboard(topic, style="cinematic"):
    rows = []
    for i, (beat, template, dur) in enumerate(BEATS, start=1):
        desc = template.format(topic=topic)
        prompt = (
            f"{style} shot, {desc.lower()}, 16:9, 24fps, soft key light, "
            "shallow depth of field, brand-neutral palette"
        )
        rows.append({"shot": i, "beat": beat,
                     "duration_s": dur, "scene_prompt": prompt})
    return rows

def write_csv(rows, path):
    fields = ["shot", "beat", "duration_s", "scene_prompt"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def main():
    topic = sys.argv[1] if len(sys.argv) > 1 else "AI generative video"
    out = sys.argv[2] if len(sys.argv) > 2 else "storyboard.csv"
    rows = build_storyboard(topic)
    write_csv(rows, out)
    total = sum(r["duration_s"] for r in rows)
    print(f"Topic: {topic} -> {len(rows)} shots, {total:.0f}s total")
    for r in rows:
        print(f"  [{r['shot']}] {r['beat']:<8} {r['duration_s']:>4.0f}s  {r['scene_prompt']}")
    print(f"Storyboard CSV written to {out}")

if __name__ == "__main__":
    main()