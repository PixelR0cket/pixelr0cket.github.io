#!/usr/bin/env python3
"""Watermarks for exported photographs, lettered like the site's wordmark.

    python3 watermark.py

Writes transparent PNGs into watermarks/, one per layout in white and in
black, drawn in the same hand (Reenie Beanie, from fonts/) and the same
capitals as the masthead. They are made large, about 4000px across for
the single line, so a watermark scaled onto a full-size export is never
softer than the photograph under it.

In Lightroom Classic: Lightroom Classic > Edit Watermarks (Edit > Edit
Watermarks on Windows), set Watermark Style to Graphic, choose one of
the PNGs, then set its size (proportional), opacity, anchor corner and
inset, and save it as a preset. Tick Watermark in the Export dialog to
use it. White sits on most photographs; black
on pale skies and snow.

Add a layout to LAYOUTS and run it again; nothing else needs changing.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT = HERE / 'fonts' / 'reenie-beanie-400.woff2'
OUT = HERE / 'watermarks'

# Pixels to the em. The face draws small for its em (a capital is about
# 0.6 of it), so 400 gives letters about 240px tall.
SIZE = 400
# The masthead sets its lines at line-height 1.0, and the old sidebar
# stacked the wordmark that way; the same here.
LEADING = 1.0
# Clear space kept round the lettering, as a share of the em, so a
# watermark anchored in a corner does not sit hard against its own edge.
PAD = 0.08

INKS = {'white': (255, 255, 255), 'black': (0, 0, 0)}

# name: (lines, alignment). Capitals, as the site sets them.
LAYOUTS = {
    # The masthead as it is now: one line across the top of the page.
    'line': (['Keith Merkelt Photography'], 'left'),
    # The sidebar before the redesign, where the 196px column broke the
    # wordmark after the name. Left-aligned as it stood there; the right
    # and centred copies are for the other corners and the middle.
    'stacked': (['Keith Merkelt', 'Photography'], 'left'),
    'stacked-right': (['Keith Merkelt', 'Photography'], 'right'),
    'stacked-centred': (['Keith Merkelt', 'Photography'], 'centre'),
    # Just the name, for a small signature in a corner.
    'name': (['Keith Merkelt'], 'left'),
}


def drawn(font, text):
    """One line on its baseline (2 ems down), cropped across to its ink.

    Measured from the pixels, not the font's own boxes: those start a line
    where the pen starts, and a K begins a little to the right of that, so
    lines set flush left by them did not stand flush."""
    probe = Image.new('L', (round(font.getlength(text)) + 2 * SIZE, 3 * SIZE), 0)
    ImageDraw.Draw(probe).text((SIZE, 2 * SIZE), text, font=font, fill=255, anchor='ls')
    left, _, right, _ = probe.getbbox()
    return probe.crop((left, 0, right, probe.height))


def check(font, lines):
    """Stop on a character the font cannot draw.

    fonts/ holds the face cut down to what the site's title needs (capitals,
    figures and . , & - ' ! ?), and a character outside that draws nothing,
    leaving a gap rather than an error. Better to say so."""
    missing = sorted({c for l in lines for c in l.upper()
                      if not c.isspace() and font.getmask(c).getbbox() is None})
    if missing:
        raise SystemExit(f"{FONT.name} cannot draw {' '.join(missing)}: "
                         'take it out, or add it to WORDMARK in fetch-fonts.py and rerun that')


def letter(font, lines, align):
    """The lettering as an alpha mask, trimmed to its ink plus PAD."""
    check(font, lines)
    lines = [drawn(font, l.upper()) for l in lines]
    widest = max(l.width for l in lines)
    step = round(SIZE * LEADING)
    canvas = Image.new('L', (widest, lines[0].height + step * (len(lines) - 1)), 0)
    for i, line in enumerate(lines):
        shift = {'left': 0, 'right': widest - line.width,
                 'centre': (widest - line.width) // 2}[align]
        canvas.paste(line, (shift, i * step), line)
    left, top, right, bottom = canvas.getbbox()
    pad = round(SIZE * PAD)
    return canvas.crop((left - pad, top - pad, right + pad, bottom + pad))


def main():
    font = ImageFont.truetype(str(FONT), SIZE)
    OUT.mkdir(exist_ok=True)
    for name, (lines, align) in LAYOUTS.items():
        mask = letter(font, lines, align)
        for ink, rgb in INKS.items():
            mark = Image.new('RGBA', mask.size, rgb + (0,))
            mark.putalpha(mask)
            path = OUT / f'keith-merkelt-{name}-{ink}.png'
            mark.save(path, optimize=True)
            print(f'{path.relative_to(HERE)}  {mask.size[0]}x{mask.size[1]}')


if __name__ == '__main__':
    main()
