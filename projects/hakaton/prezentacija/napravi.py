#!/usr/bin/env python3
"""Build the pitch deck (.pptx) from sadrzaj.json.

The design lives in this file: five slide kinds, two fonts, one accent colour.
Agents and people edit only sadrzaj.json and re-run the script. A text that is
too long for its field is rejected instead of being squeezed in, so the layout
cannot break even when nobody looks at the rendered slide.

Usage:
    python3 napravi.py                 # 5-minute deck -> prezentacija-5min.pptx
    python3 napravi.py --minutes 3     # 3-minute deck -> prezentacija-3min.pptx
    python3 napravi.py --check         # validate and print timing, write nothing

Requires: python-pptx  (python3 -m pip install --user python-pptx)
"""

import argparse
import json
import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.util import Inches, Pt
except ImportError:  # pragma: no cover - message for the person at the keyboard
    sys.exit("python-pptx is missing. Install it with: python3 -m pip install --user python-pptx")

HERE = Path(__file__).resolve().parent

# --- Design constants -------------------------------------------------------
# Fonts that exist on Windows, macOS and in Google Slides, so the deck looks the
# same wherever it is opened.
HEAD_FONT = "Georgia"
BODY_FONT = "Arial"

PAPER = RGBColor(0xF6, 0xF4, 0xEE)   # warm off-white background
INK = RGBColor(0x1B, 0x1B, 0x1B)     # near-black text
MUTED = RGBColor(0x6B, 0x67, 0x60)   # secondary text
ACCENT = RGBColor(0x0B, 0x5F, 0x66)  # the only colour on the slide: dark teal
RULE = RGBColor(0xD9, 0xD4, 0xC8)    # hairlines and placeholder outlines

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
MARGIN = Inches(0.9)
CONTENT_W = SLIDE_W - 2 * MARGIN

# --- Field limits (characters) ----------------------------------------------
# Derived from box width and font size (about 0.5 em per character for Arial,
# 0.58 em for bold Georgia), so that the text fits its box without overlap.
COMMON_LIMITS = {"kicker": 28, "notes": 600}
LIMITS = {
    "title": {"title": 20, "claim": 110, "team": 90},
    "statement": {"headline": 95, "support": 170},
    "evidence": {"headline": 90, "image_note": 80, "caption": 120},
    "points": {"headline": 80, "point": 88},
    "metric": {"value": 6, "label": 48, "how": 140},
}
MAX_POINTS = 3
BUFFER_SECONDS = 10          # kept free at the end of every version
WORKING_THING_BY = 90        # seconds; the demo should have started by then


# --- Validation -------------------------------------------------------------
def validate(content, minutes):
    """Return (slides_for_this_version, errors). Errors are plain sentences."""
    errors = []
    seconds_key = "seconds_%d" % minutes
    project = content.get("project", "")
    if not project or len(project) > 40:
        errors.append('"project" is required and may have at most 40 characters.')

    chosen = []
    for number, slide in enumerate(content.get("slides", []), start=1):
        where = "Slide %d" % number
        kind = slide.get("kind")
        if kind not in LIMITS:
            errors.append("%s: unknown kind %r. Use one of: %s." % (where, kind, ", ".join(sorted(LIMITS))))
            continue
        allowed = dict(COMMON_LIMITS, **LIMITS[kind])
        for field, value in slide.items():
            if field in ("kind", "seconds_5", "seconds_3", "image", "demo"):
                continue
            if field == "points":
                if not isinstance(value, list) or not 1 <= len(value) <= MAX_POINTS:
                    errors.append("%s: \"points\" must be a list of 1 to %d items." % (where, MAX_POINTS))
                    continue
                for i, point in enumerate(value, start=1):
                    if len(point) > allowed["point"]:
                        errors.append("%s: point %d has %d characters, the limit is %d." % (where, i, len(point), allowed["point"]))
                continue
            if field not in allowed:
                errors.append("%s: field %r does not belong to kind %r." % (where, field, kind))
            elif len(str(value)) > allowed[field]:
                errors.append("%s: %r has %d characters, the limit is %d. Shorten the text." % (where, field, len(str(value)), allowed[field]))
        image = slide.get("image")
        if image and not (HERE / image).is_file():
            # A named image that is not there would silently become an empty frame on the slide.
            errors.append("%s: image %r was not found at %s. Copy the file there, or remove the \"image\" field to keep the empty frame."
                          % (where, image, HERE / image))
        if slide.get(seconds_key, 0) > 0:
            chosen.append((number, slide))
        elif seconds_key not in slide and "seconds_5" not in slide and "seconds_3" not in slide:
            # A slide without any timing (for example the title) is always kept.
            chosen.append((number, slide))

    total = sum(slide.get(seconds_key, 0) for _, slide in chosen)
    budget = minutes * 60 - BUFFER_SECONDS
    if total > budget:
        errors.append("The %d-minute version adds up to %d s; the budget is %d s (%d s are kept as a buffer). Cut a step, do not speak faster."
                      % (minutes, total, budget, BUFFER_SECONDS))
    return chosen, errors


def timing_report(chosen, minutes):
    seconds_key = "seconds_%d" % minutes
    lines, elapsed, demo_at = [], 0, None
    for number, slide in chosen:
        seconds = slide.get(seconds_key, 0)
        label = slide.get("kicker") or slide.get("title") or slide["kind"]
        if slide.get("demo") and demo_at is None:
            demo_at = elapsed
        lines.append("  %4d s  +%3d s  slide %d  %s" % (elapsed, seconds, number, label))
        elapsed += seconds
    lines.append("  total %d s of %d s (buffer %d s)" % (elapsed, minutes * 60, minutes * 60 - elapsed))
    if demo_at is None:
        lines.append('  note: no slide is marked "demo": true, so the 90-second check was skipped.')
    elif demo_at > WORKING_THING_BY:
        lines.append("  WARNING: the working thing appears at %d s. Aim for %d s or earlier." % (demo_at, WORKING_THING_BY))
    else:
        lines.append("  the working thing appears at %d s (target: within %d s)." % (demo_at, WORKING_THING_BY))
    return "\n".join(lines)


# --- Drawing helpers --------------------------------------------------------
def add_text(slide, left, top, width, height, text, font, size, color,
             bold=False, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT, line_spacing=None):
    box = slide.shapes.add_textbox(left, top, width, height)
    frame = box.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = anchor
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    if line_spacing:
        paragraph.line_spacing = line_spacing
    run = paragraph.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_rule(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def base_slide(prs, project, number, total, kicker=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = PAPER
    if kicker:
        add_rule(slide, MARGIN, Inches(0.85), Inches(0.55), Inches(0.07), ACCENT)
        add_text(slide, MARGIN, Inches(1.05), CONTENT_W, Inches(0.4), kicker.upper(), BODY_FONT, 14, ACCENT, bold=True)
    # Footer: project name on the left, slide number on the right.
    add_rule(slide, MARGIN, SLIDE_H - Inches(0.75), CONTENT_W, Inches(0.01), RULE)
    add_text(slide, MARGIN, SLIDE_H - Inches(0.62), Inches(8), Inches(0.3), project, BODY_FONT, 11, MUTED)
    add_text(slide, SLIDE_W - MARGIN - Inches(2), SLIDE_H - Inches(0.62), Inches(2), Inches(0.3),
             "%d / %d" % (number, total), BODY_FONT, 11, MUTED, align=PP_ALIGN.RIGHT)
    return slide


def draw_title(slide, data):
    add_rule(slide, MARGIN, Inches(2.0), Inches(0.9), Inches(0.1), ACCENT)
    add_text(slide, MARGIN, Inches(2.35), CONTENT_W, Inches(1.3), data.get("title", ""), HEAD_FONT, 60, INK, bold=True)
    add_text(slide, MARGIN, Inches(3.85), Inches(10.5), Inches(1.3), data.get("claim", ""), BODY_FONT, 26, MUTED, line_spacing=1.1)
    add_text(slide, MARGIN, Inches(5.75), CONTENT_W, Inches(0.4), data.get("team", ""), BODY_FONT, 16, INK)


def draw_statement(slide, data):
    add_text(slide, MARGIN, Inches(1.75), Inches(11.2), Inches(2.7), data.get("headline", ""), HEAD_FONT, 42, INK, bold=True, line_spacing=1.05)
    if data.get("support"):
        add_text(slide, MARGIN, Inches(4.65), Inches(10.2), Inches(1.5), data["support"], BODY_FONT, 22, MUTED, line_spacing=1.15)


def draw_evidence(slide, data):
    add_text(slide, MARGIN, Inches(1.55), Inches(4.6), Inches(3.4), data.get("headline", ""), HEAD_FONT, 30, INK, bold=True, line_spacing=1.05)
    if data.get("caption"):
        add_text(slide, MARGIN, Inches(5.2), Inches(4.6), Inches(1.2), data["caption"], BODY_FONT, 15, MUTED, line_spacing=1.15)
    left, top, width, height = Inches(5.95), Inches(1.1), Inches(6.5), Inches(5.3)
    image = data.get("image")
    image_path = (HERE / image) if image else None
    if image_path and image_path.is_file():
        picture = slide.shapes.add_picture(str(image_path), left, top, height=height)
        if picture.width > width:  # too wide for the box: scale down, keep the aspect ratio
            ratio = width / picture.width
            picture.width = int(width)
            picture.height = int(picture.height * ratio)
    else:
        frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        frame.fill.background()
        frame.line.color.rgb = RULE
        frame.line.width = Pt(1.5)
        frame.shadow.inherit = False
        note = data.get("image_note") or "screenshot of the real product goes here"
        add_text(slide, left + Inches(0.4), top, width - Inches(0.8), height, "[ " + note + " ]", BODY_FONT, 16, MUTED,
                 anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)


def draw_points(slide, data):
    add_text(slide, MARGIN, Inches(1.6), Inches(11.2), Inches(1.6), data.get("headline", ""), HEAD_FONT, 34, INK, bold=True, line_spacing=1.05)
    top = Inches(3.3)
    for index, point in enumerate(data.get("points", []), start=1):
        add_text(slide, MARGIN, top, Inches(0.6), Inches(0.6), str(index), HEAD_FONT, 26, ACCENT, bold=True)
        add_text(slide, MARGIN + Inches(0.7), top + Inches(0.03), Inches(10.6), Inches(1.0), point, BODY_FONT, 22, INK, line_spacing=1.1)
        top += Inches(1.05)


def draw_metric(slide, data):
    add_text(slide, MARGIN, Inches(1.5), Inches(9.5), Inches(2.6), data.get("value", ""), HEAD_FONT, 150, ACCENT, bold=True)
    add_text(slide, MARGIN, Inches(4.35), Inches(10.5), Inches(0.9), data.get("label", ""), BODY_FONT, 28, INK, bold=True)
    if data.get("how"):
        add_text(slide, MARGIN, Inches(5.25), Inches(10.5), Inches(1.0), data["how"], BODY_FONT, 17, MUTED, line_spacing=1.15)


DRAW = {"title": draw_title, "statement": draw_statement, "evidence": draw_evidence,
        "points": draw_points, "metric": draw_metric}


def build(content, chosen, out_path):
    prs = Presentation()
    prs.slide_width, prs.slide_height = SLIDE_W, SLIDE_H
    total = len(chosen)
    for position, (_, data) in enumerate(chosen, start=1):
        slide = base_slide(prs, content["project"], position, total, kicker=data.get("kicker"))
        DRAW[data["kind"]](slide, data)
        if data.get("notes"):
            slide.notes_slide.notes_text_frame.text = data["notes"]
    prs.save(str(out_path))


def main():
    parser = argparse.ArgumentParser(description="Build the pitch deck from sadrzaj.json.")
    parser.add_argument("--content", default=str(HERE / "sadrzaj.json"), help="content file (default: sadrzaj.json next to this script)")
    parser.add_argument("--minutes", type=int, choices=(3, 5), default=5, help="which version to build (default: 5)")
    parser.add_argument("--out", help="output file (default: prezentacija-<minutes>min.pptx next to this script)")
    parser.add_argument("--check", action="store_true", help="validate and print the timing, write nothing")
    args = parser.parse_args()

    try:
        content = json.loads(Path(args.content).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit("Cannot read %s: %s" % (args.content, error))

    chosen, errors = validate(content, args.minutes)
    if errors:
        print("Not built. Fix these first:", file=sys.stderr)
        for error in errors:
            print("  - " + error, file=sys.stderr)
        return 1

    print("%d-minute version, %d slides:" % (args.minutes, len(chosen)))
    print(timing_report(chosen, args.minutes))
    if args.check:
        return 0
    out_path = Path(args.out) if args.out else HERE / ("prezentacija-%dmin.pptx" % args.minutes)
    build(content, chosen, out_path)
    print("Written: %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
