# Keith Merkelt Photography

A static photography site: plain HTML, no framework, no server, no database.
Published from this repo to https://pixelr0cket.github.io.

## The short version

1. Put photographs in `originals/`
2. `python3 build.py`
3. Commit and push. The site updates in about a minute.

Everything in `originals/` scrolls down one page, newest addition at the top.
That is the whole site — nothing below this line is required.

One-time setup: `pip3 install Pillow`

## Ordering the scroll

The page runs newest-first by **the day a photograph joined the site** — not
the day it was taken. Scan a negative from 1987 this afternoon and it goes to
the top, where you will actually see it, instead of sinking thirty years down
the page.

Everything added in one `build.py` run counts as one batch and stays together.
Within a batch the newest photograph comes first, so a morning's shooting reads
in a sensible order.

Once a photograph has a place it keeps it. Rebuilding changes nothing, and
renaming a file to fix its caption does not send it back to the top — arrivals
are matched on the picture itself, not its name.

To move one by hand, edit its `added` stamp in `photos.json` and rebuild:

```json
"added": "2026-08-21T10:31:24"
```

A leading number in a filename — `01-swan.jpg` — is left out of the caption, so
old numbered files read cleanly. It does not affect the order. Four digits or
more is a year and stays: `1984-summer.jpg` is captioned "1984 Summer".

## Captions

Name the file how the caption should read: `swan-at-rest.jpg` becomes "Swan At
Rest". Camera defaults like `DSC01234.jpg` are recognised and left blank rather
than shown as a serial number. To write a caption that a filename cannot hold,
type it in a note — see below.

Renaming a file changes its link, `#wildlife-dsc09180` becoming
`#wildlife-red-kite-3`, but links already sent out keep working. `photos.json`
remembers every name a photograph has been published under (its `was` list),
the page opens a link to any of them and then shows the current one in the
address bar, and `p/` keeps a share card at each old name.

## Species

The Species page lists every animal on the site with how many photographs it
has, and each one opens a roll of just those photographs at an address of its
own — `#species-red-kite`.

Nothing has to be typed for it. A wildlife photograph is counted under the
animal its caption names: `Red Kite 3` is a Red Kite, and so is `Grey Heron In
Flight` — a trailing number, and a trailing phrase starting "in", "at" or "on",
say which one and where, not what. Only the collections named in
`SPECIES_FROM` are read this way (Wildlife, to begin with), so a car called
"Ford Escort" never turns up as a species.

A caption that is not the animal's name — `Angel`, `Rest`, `Early Bird` —
needs a note saying what is in it:

```
species: Mute Swan
```

A note is also how to give a species a name a filename cannot hold:
`Short Eared Owl.txt` carries `species: Short-eared Owl`. A note works in any
collection.

## Outings

Every day you took photographs on is an outing. `#outings` lists them all,
newest first, a year to a heading, each with a few frames from across the
day. Each day has a page of its own at `#outing-2026-10-17`: what turned up,
when (from the first frame to the last), on what kit, and the photographs in
the order they were taken. Links at the foot go to the day before and the day
after, and a photograph opened anywhere on the site links back to the day it
was taken on.

Nothing has to be typed for it — the days come from the photographs' own
dates. A day you have something to say about gets it from `originals/outings.txt`:

```
2026-10-17
title: Kingfishers
place: The river
Six of them in an hour, all from the same stump.

Paragraphs are split by a blank line, like this.

2026-10-31
place: Deer park
```

Each outing starts with its date on a line of its own. `title` and `place`
are optional and go first; everything after them is the words. Lines starting
with `#` are left out. A day with no title is called by its date, and a
place shows in the viewer too, before the date a photograph was taken.

The build says how many days it read, and warns about a date that has no
photographs on it — usually a typo.

The days are read off the camera's clock. If the clock was wrong, so is the
day: put it right with a `date:` line in a note beside the photograph.

## The About page

`#about` is the contact page grown up. It hangs one of the roll's photographs
(named by its link in `ABOUT_PHOTO`, the red deer to begin with), your name,
whatever you write in `ABOUT_TEXT`, how many photographs, outings, species
and collections the site holds, the address in `CONTACT_EMAIL` with a button that
copies it, and the kit — every body and lens, with how many frames each made,
read off the photographs themselves.

It used to be called Contact, and `#contact` still opens it. Empty
`ABOUT_PHOTO` to hang `contact.jpg` instead; empty `CONTACT_EMAIL` and the page
leaves the site.

## Typing in your own details

Film scans carry no EXIF, so there is nothing to read off them. Put a `.txt`
beside the photograph, named the same, and type what you know. For
`harbour-wall.jpg`, a `harbour-wall.txt`:

```
title: Harbour Wall, Low Tide
make: Canon
model: L3
lens: 50mm f/1.8 Serenar
aperture: f/2.8
shutter: 1/125
iso: 400
date: 2026-04-11
```

Every line is optional. Fields: `title`, `species`, `make`, `model`, `lens`,
`focal`, `aperture`, `shutter`, `iso`, `date`.

Aperture takes `2.8` or `f/2.8`; shutter takes `1/125` or `2s`; date takes
`2026-04-11`, with a time if you have one. A date with no time shows as a day.

### A whole roll at once

When every frame came off the same body, put those lines in a `camera.txt` in
the same folder instead of repeating them. It covers every photograph beside
it:

```
# Canon L3, Ilford HP5
make: Canon
model: L3
lens: 50mm f/1.8 Serenar
iso: 400
```

`camera.txt` takes `make`, `model`, `lens`, `focal` and `iso` — the things a
roll shares. Per-frame details still go in the photograph's own note.

What you typed beside a photograph wins, then the file's own EXIF, then
`camera.txt`. A field you leave out stays blank rather than being invented: a
scan with no date shows no date. `build.py` says so when a line doesn't land:

```
! harbour-wall.txt: no such field 'grain' — ignored
```

## Collections — only if you want them

The site opens on **All**: everything it holds, newest arrival first. A
subfolder of `originals/` becomes a tab beside it. With no subfolders there is
no tab bar at all, just the scroll.

```
originals/
  swan-at-rest.jpg      <- loose: it appears under All and nowhere else
  Nightwork/            <- a tab beside All
    ...
```

A collection's photographs still appear under All — the tab filters the same
page, it is not a separate site.

Each collection has an address of its own, so one can be linked, bookmarked
or sent to somebody: `/#wildlife`, `/#nightwork`. **All** is the site itself,
`/`. Back and Forward step between them, and closing a photograph returns you
to the collection you were looking at rather than to the front page.

These are fragments, so they are not separate pages as far as a search engine
is concerned — they are for people, not crawlers.

### The order the tabs hang in

Named once, at the top of `build.py`:

```python
ORDER = ["Wildlife", "Landscape", "Portrait", "Cars", "Nightwork"]
```

A folder `ORDER` does not mention follows the named ones, alphabetically, so a
new collection appears on its own without having to be added. Nothing is
renamed on disk to reorder the site: the list is the whole of it.

## Typefaces

They live in `fonts/` and are served from this site. Nothing is fetched from
Google at runtime, so the page is not held behind a stylesheet from one host
and font files from a second before it can draw a line of text — and no
visitor is announced to a third party for reading it.

Three faces: Karla for text, Cousine for the bar across the top, Reenie Beanie for the
wordmark. Karla ships as one variable file per style covering every weight
between 400 and 700, rather than a separate cut for each. Reenie Beanie sets
one line on the whole site, so it ships cut down to the letters a title can be
written with — 8K instead of 18K.

To change a face, or add a weight, edit the list at the top of `fetch-fonts.py`
and run it:

```bash
python3 fetch-fonts.py
```

It rewrites `fonts/`. Then check the `@font-face` block at the head of
`index.html` still names what landed there, and commit both. `build.py` does
not run this and does not need to — the files are committed like any other
part of the site.

Only ask for a weight some rule actually uses. Cousine's bold and Karla's
medium were being downloaded for years by a page that never set either.

## Watermarks

For photographs going anywhere but this site, the wordmark as a watermark:

```bash
python3 watermark.py
```

It writes transparent PNGs into `watermarks/`, in white and in black, lettered
in the masthead's own hand: `line` (one line, as the bar sets it), `stacked`
(broken after the name, as the old sidebar set it) with `-right` and
`-centred` versions for the other corners, and `name` alone. They are around
4000px wide, so they stay sharp on a full-size export. In Lightroom Classic,
pick one under Lightroom Classic > Edit Watermarks with Watermark Style set
to Graphic, then set its size, opacity and corner there.

`watermarks/` is not committed or deployed. Add a layout to `LAYOUTS` at the
top of the script and run it again.

## Camera marks

Each frame is signed with the camera that took it. If the make has a logo in
`logos/` the logo is used; anything else falls back to the make in plain type,
so an unrecognised camera still identifies itself.

Logos are matched by make, lowercased: an EXIF `Make` of `SONY` — or a
`make: Canon` you typed — looks for `logos/sony.png`, `logos/canon.png`. Photographs
off an iPhone carry a `Make` of `Apple` and are signed with `logos/apple.png`.

To add a brand, drop a transparent PNG about 40px tall into `logos/` and add a
line to the `LOGOS` map in `index.html`:

```js
nikon: {src:'logos/nikon.png', ink:true},
```

`ink: true` means the artwork is solid black. On the dark theme a black mark
would be invisible, so an ink mark is turned to light; a coloured one like
Canon's is set `ink: false` and only lifted, because inverting red gives cyan.

## Light and dark

The switch sits under the frame count and cycles **Auto → Light → Dark**. Auto
follows the reader's system and keeps following it if they change it while the
page is open; a choice is remembered in `localStorage` and outranks the system
until they set it back to Auto. Three settings rather than two, because a plain
toggle can only ever disagree with the system — it can never go back to
following it.

The theme is resolved by a small script in `<head>`, before the stylesheet, so
the page never paints one wall and blinks to the other. That also means the
stylesheet keys off a single `data-theme` attribute and carries one copy of the
palette rather than two — one for the media query and one for the override,
which is exactly the sort of pair that drifts. Nothing is lost by leaning on
script for this: with script off there are no photographs on the page at all.

Only the palette changes: every rule is written against the variables at the
top of the stylesheet, so the layout, type and spacing are identical either
way. The greys are not the light ones inverted, since the same nominal
contrast reads louder on a dark ground, and the dark paper is `#121212` rather
than black — pure black behind a photograph crushes its own shadows.

## Folder layout

```
photography-portfolio/          <- this is the git repo root
  index.html
  build.py
  originals/                    <- your full-res exports. NEVER deployed.
    swan-at-rest.jpg
    swan-at-rest.txt            <- optional: details you type yourself
    camera.txt                  <- optional: details a whole roll shares
    outings.txt                 <- optional: a title, place and words per day
  photos/                       <- generated: resized web copies
    swan-at-rest-720.avif       <- the roll's copy, one per width per format
    swan-at-rest-1440.avif         (.webp and .jpg sit beside each one)
    full/
      swan-at-rest-1440.avif    <- the copies the viewer opens, one per width
      swan-at-rest-2048.avif       (.webp beside each one)
      swan-at-rest-3200.avif
  p/                            <- generated: one share card per photograph
    swan-at-rest.html
  photos.json                   <- generated: the manifest index.html reads
  logos/                        <- camera brand marks, deployed
    sony.png
    source/                     <- full-size logo artwork. NEVER deployed.
  fonts/                        <- the typefaces, deployed
    karla.woff2
  fetch-fonts.py                <- refills fonts/. Run by hand, rarely.
  watermark.py                  <- writes watermarks/. Run by hand.
  watermarks/                   <- generated: the watermark PNGs.
                                   NEVER deployed. Safe to delete.
  .build-cache/                 <- generated: copies kept between builds.
                                   NEVER deployed. Safe to delete.
```

## Settings

Top of `build.py`:

- `SITE_TITLE` — the masthead
- `CONTACT_HEADING` / `CONTACT_EMAIL` — the About page's address
- `ABOUT_PHOTO` / `ABOUT_TEXT` — its photograph and its few lines about you
- `SPECIES_FROM` — the collections whose captions name the animal in them
- `OUTINGS_FILE` — the file in `originals/` that describes days out
- `LONG_EDGE` — the viewer's copy, default 3200px
- `GRID_WIDTHS` — the widths the roll is cut to, default 720 and 1440
- `FULL_WIDTHS` — the widths the viewer may open, default 1440, 2048 and 3200
- `FORMATS` / `FULL_FORMATS` — the roll's formats and the viewer's
- `QUALITY` — quality per copy: `1x`, `2x` and `full`
- `SUBSAMPLING` — how much colour detail each copy keeps
- `SITE_URL` — the address the share cards are written with

Change any of these and the next build re-encodes everything, because what
every cached copy is keyed on includes these settings. Nothing stale survives
a settings change.

### About the roll's copies

Each photograph is cut to the width it is actually *drawn* at, in three
formats. The page offers the lot and every browser downloads exactly one: AVIF
if it can, WebP if not, JPEG otherwise — and the small copy unless the screen
is retina. So a photograph that used to arrive as one 1300px JPEG for everybody
now arrives as roughly a third of that on an ordinary screen, and sharper than
before on a retina one.

That is why `photos/` holds several hundred files for a few dozen photographs.
It is all generated: delete the folder and `build.py` writes it again.

`GRID_WIDTHS` is tied to the layout. The roll hangs in rows the width of the
page, every photograph in a row the same height and none of them cropped, and
the page stops growing at 1600px — so two landscape frames side by side are
each drawn at most about 750px wide, which 720 covers on an ordinary screen and
1440 on a retina one. The one exception is the newest photograph, which leads
alone across the whole width: it borrows the viewer's copies, which go to
3200. On a retina desktop that one photograph is the heaviest file on the
front page, around 390K, and it is the one meant to stop you.

Each frame tells the browser how wide it will be drawn before the page is laid
out, worked out from its share of its row and from `--gutter`, `--gap` and
`--row-h` in the stylesheet. Change those and the frames follow by themselves;
widen the page's cap past 1600px and these widths have to follow too.

Nothing is ever enlarged: an original smaller than 1440px simply keeps its own
width, and the page is told which widths actually exist.

### About quality

The three copies do not want the same setting, so `QUALITY` gives each its own.
The numbers were chosen by measuring SSIM against the untouched originals at
the size each copy is actually drawn, over the photographs the page opens
with — not by eye:

| | the old site | now |
|---|---|---|
| ordinary screen | 0.9441 | **0.9754** |
| retina | 0.9441 | **0.9610** |
| first screenful, ordinary | 1157 KB | **465 KB** |
| first screenful, retina | 1157 KB | **1103 KB** |

That table was taken with the retina copy at q54, on the reasoning that it
carries twice the pixels into the same square inch, so it could afford to be
leaner. That holds on a retina monitor. But the retina copy is also the one
**every phone** takes, and a phone is held a foot away: it was the one place on
the site the photographs looked soft. Starved AVIF doesn't go blocky, it
smooths, so feathers and reeds melt into what reads as a lower resolution.

So `2x` now starts at q64 (WebP 80, JPEG 84), the budget for it rose to match,
and AVIF's floor went from 42 to 52. The budget used to walk the most detailed
photographs — a heron in a tree, the densest landscape — all the way down to
q42, the softest anything on the site ever looked. What that cost, on the
roll's 1440 copies:

| | q54, floor 42 | q64, floor 52 |
|---|---|---|
| median AVIF | 56 KB | 79 KB |
| first eight under All, on a phone or retina screen | 302 KB | 413 KB |
| the whole roll, AVIF | 6.3 MB | 8.9 MB |

An ordinary screen takes the 720 and is untouched, apart from the three
photographs that used to be pushed below the new floor.

The ordinary copy (`1x`, q65) is a third of the weight either way, so starving
it would buy nothing.

`full` is the copy the viewer opens. It is fetched one at a time, only when
someone has clicked a photograph, on top of a frame already on screen — so
nobody waits on it and it is set high. It runs a median of about 400KB.

### About colour

Every original here is sRGB, and the web copies are written without EXIF but
with the colour profile intact, so nothing shifts on the way out.

`SUBSAMPLING` is the other half of colour. Image formats store colour at half
width and half height by default (4:2:0), which is why a saturated edge — the
red flank of a car against sky — goes soft and drifts before anything else in
the picture does. Full colour (4:4:4) costs about 7% more bytes and removes
about a third of the colour error.

The copy an ordinary screen draws 1:1 keeps full colour, because there half-
resolution colour really is one colour sample per two pixels of car.

The retina copy does not, and that is not a compromise: 4:2:0 colour in a
1440px file is 720 colour samples across a frame drawn at most about 750px
wide — near enough one per CSS pixel, which is what full colour gives an
ordinary screen. Paying twice for it
would buy nothing but weight, on the one copy that decides how fast the page
arrives. The viewer's copy keeps full colour, because it is the one being
looked at.

### About the first request

The manifest is fetched by a two-line script in the `<head>`, above the
stylesheet link, and picked up later by `loadManifest`. This is deliberate.
Nothing on the page can be asked for until the manifest says what the
photographs are, and the script that reads it is at the foot of the file — so
the connection used to sit idle for the whole time the browser spent reading
the page. It has to stay above the stylesheet: a pending stylesheet blocks
every script after it from running.

`LONG_EDGE` is 3200 because a 27" retina screen draws a photograph roughly
3100px wide in the viewer. At the old 2000 it was being enlarged by half on any
large display: the photograph was softest exactly when someone had leaned in
to look at it.

The viewer keeps no JPEG. This page needs CSS `aspect-ratio` (Safari 15, 2021)
to lay out at all, which arrived *later* than WebP (Safari 14, 2020) — so any
browser that can draw the page can read WebP, and a full-size JPEG nothing can
reach would be the heaviest thing on the site. The roll still keeps one, where
it is cheap.

### About the viewer's three widths

The viewer draws a photograph anywhere from 350px on a phone to 2400 real
pixels on a retina desktop. One copy cannot answer all of that without sending
3200px to everybody, so there are three, and the viewer asks for the smallest
that covers the glass. What a visitor actually downloads on opening a
photograph, across this site:

| | median | heaviest |
|---|---|---|
| phone | 108K | 881K |
| ordinary desktop | 108K | 881K |
| retina desktop | 197K | 1.9M |
| pinched in | 420K | 1.9M |

The roll's copies are never used in the viewer. They are not only *cut* for
the roll, they are graded for it — colour at half resolution on the 1440,
and the budget allowed to take quality out of it first — on the understanding
that a frame in a scroll is not being leaned over. Opening a photograph is
leaning over it.

This used to apply only past the width of a column, which quietly left out
every phone: a phone's viewer drew at about 350 points, never crossed the line, and
so opened the roll's own file at the roll's own size — on a 2x phone, the 720,
smaller than the scroll had just shown. It was the one screen that never saw
the copy made to be looked at, and the phone row above used to read 34K.

On a phone the viewer also runs edge to edge, with only the caption keeping
the roll's margin, so opening a photograph actually makes it bigger.

## Rebuilds

A build encodes only what is new. Every copy is kept in `.build-cache/`, keyed
on the original's own bytes together with every setting that decides what a
copy looks like, so:

- nothing changed — a second or two
- one photograph added — a second or two, plus that one photograph
- a quality setting changed — everything, which is the point

The cache is pure derived data. Delete it and the next build is simply a slow
one. It is not deployed, and it costs no extra disk: the copies in `photos/`
and the copies in the cache are the same bytes on disk, linked twice.

Nothing in `photos/` is removed until a build has finished successfully. A run
that falls over — a missing `originals/`, a file that will not open, a full
disk — leaves the deployed photographs exactly as they were, and a photograph
that cannot be read is reported and left out rather than ending the run.

## The slideshow

Slideshow, beside Share in the viewer, plays through whatever the viewer
was opened on — a collection, a species, a day out, or everything — and
round to the start again at the end. On a phone it is the ▶ beside Share.

Each photograph is held for five seconds (`DWELL` in `index.html`), counted
from when it is actually on the screen, so a slow file is not cut short;
the next one is fetched while this one is looked at. A hairline along the
top fills as its time runs out. After a couple of seconds' stillness the
controls and the caption fade away and leave the photograph alone; moving
the mouse or tapping brings them back without stopping anything.

Space plays and pauses. The arrows and a swipe still step, and the show
carries on from there. Zooming in pauses it, and closing the viewer stops it.

## Sharing one photograph

Every photograph has its own address, `…/#swan-at-rest`, and the **Share**
button in the viewer hands it over: the native share sheet on a phone, the
clipboard anywhere else.

A `#` never reaches a server, though, so a link pasted into a message would
show the gallery page's preview whichever photograph it pointed at. `build.py`
writes one small page per photograph into `p/`, carrying that photograph's own
preview card; opening one sends you straight back to the photograph in the
gallery. That is what the Share button copies.

Those cards need absolute URLs, which is what `SITE_URL` at the top of
`build.py` is for. Move the site and that is the line to change.

### The share card is checked, not trusted

The picture a link preview shows is set by two lines in the head of
`index.html`. They are the only addresses on the site `build.py` does not
write, and they have to be absolute — the machine building a preview is
somewhere else and has no idea where the link came from — so nothing about the
page can show you they are wrong. One of them pointed at a deleted photograph
for months: the gallery looked perfect, and every link anyone shared showed a
blank square.

So every build checks. It warns, and does not stop, if the card names a file
that is not there, uses a relative address, misreports the picture's size, or
is missing altogether:

```
! og:image and twitter:image: photos/dsc04136-2-1440.jpg is not there.
  Every link to the site shows a blank card until this names a file that exists.
```

If you change which photograph leads, change both lines, and the
`og:image:width` and `og:image:height` beside them.

## What is and isn't published

Published: `index.html`, `photos.json`, `photos/`, `p/`, `logos/`, `404.html`

Not published: `originals/`, `logos/source/` and `.build-cache/` — kept out by
`.gitignore`.

The generated copies carry no embedded EXIF, so GPS coordinates, camera serial
numbers and owner fields never reach the web. The metadata shown on the page
comes from `photos.json`, which holds only the fields the design displays.

## Hosting

GitHub Pages, from the `PixelR0cket` account. The repo is named
`pixelr0cket.github.io`, which is what serves it at the bare
https://pixelr0cket.github.io — any other repo name would serve at
`https://pixelr0cket.github.io/repo-name/` instead.

Settings → Pages → Source: Deploy from a branch → `main` / `/ (root)`.

## Working on the page itself

`index.html` looks for `photos.json` on load. Finding one, it runs as the
published site. Finding none, it falls back to a local drafting mode where you
can drag files onto the page to try layouts and captions before committing to
them.
