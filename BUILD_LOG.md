# Build log — news-image-20261203

## Layout

Fresh design, 1024×1024, drawn entirely in code (Python 3 + Pillow,
system DejaVu fonts, no downloaded images or fonts, no network):

1. **Masthead** — dark navy bar, “THE WORLD IN ONE IMAGE” left,
   “THURSDAY · 3 DECEMBER 2026” right, gold rule underneath.
2. **Headline banner** — full-width white card with a red accent bar:
   top story, two-line headline, three-line deck, “SOURCE: REUTERS”.
3. **Story grid** — six cards in a 2×3 grid, each with a colour-coded
   kicker, headline and two-line summary.
4. **Ticker** — dark navy strip at the bottom with two centred lines of
   short news flashes.

## Stories used (3 December 2026, as verified)

- Top story: tanker hits a mine and catches fire in the Strait of
  Hormuz while leaving on an “unauthorised” southern route, sailing in
  secret under cover of US military aircraft (Reuters).
- Nepal: 3,915 missing since the August floods declared dead, nearly
  doubling the toll to 5,366.
- Israel: Eisenkot tipped to replace Netanyahu.
- Europe: Denmark and France sign a nuclear-deterrence statement
  (Frederiksen meets Macron).
- Markets: Bitcoin slides below $55,000 to $50,900, down over 14% in a
  day, first such drop since September 2024.
- Gaza: winter storm floods shelters, more than 20,000 tents damaged
  or flooded.
- Britain: UK to ban ransom payments by hospitals, schools, councils,
  power and rail firms.
- Ticker: Canada export system down after AI attack; Google launches
  Gemini 4 Live; Poland to expand army to 500,000; UK and France deny
  Kaliningrad call record.

## Problems fixed during the build

1. First render: masthead title (44 pt) overlapped the date text, and
   the headline banner overflowed — the 56 pt headline wrapped to three
   lines and pushed the deck and source line out of the card.
   Fixed by shrinking the masthead title to 36 pt / date to 22 pt,
   headline to 46 pt (two lines), deck to 24 pt, and rebalancing the
   vertical budget (banner 118–400, grid from 458, ticker from 960).
2. First render: card bodies at 20 pt were clipped at the card bottom
   edge. Fixed by shrinking card body text to 18 pt, card titles to
   24 pt, and raising card height to 156 px.
3. Second render: the Europe card body still truncated with an
   ellipsis (“…amid Russian”). Fixed by shortening the body to one
   sentence that wraps cleanly in two lines.
4. Final visual check: no text is clipped, overflowing, overlapping or
   colliding anywhere in the image.

## Verification

- `python3 build_image.py` run twice:
  - sha256 (run 1): `dfffac637b4a317e62c22a5aef957f898b0a243d84199c3f1c66b78248d9242b`
  - sha256 (run 2): `dfffac637b4a317e62c22a5aef957f898b0a243d84199c3f1c66b78248d9242b`
  - Identical: yes (byte-for-byte deterministic).
- `entry.png`: 1024×1024, 125,976 bytes (< 1 MiB), PNG.
- `main.py` test in a fresh empty directory containing only `main.py`
  and `entry.png`, with `MAKEFUN_OUTPUT_DIR` set: copied file sha256
  matches the original (`dfffac63…9242b`). Without the variable set,
  it prints an error and exits 1.
- `main.py` imports only the standard library (`os`, `shutil`, `sys`);
  no Pillow, no `build_image`.
