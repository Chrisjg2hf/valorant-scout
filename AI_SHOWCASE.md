# AI Showcase — How VALORANT Scout was built with AI

VALORANT Scout turns official GRID match data into utility-cast and
Operator-position heatmaps for the Cloud9 x JetBrains hackathon. I built it
as a solo entrant working from a phone, with an AI assistant (Muse) doing
the heavy lifting on the cloud side while I made the calls that mattered:
which track to enter, how to sample the data, what could legally be
published, and whether each result was honest enough to ship.

## Where AI actually helped

- **Data exploration and the streaming parser.** The starter corpus is far
  too large to download whole on a phone connection, so we designed a
  stratified sample (every 70th series, 12 ability-supplement files, plus 12
  Cloud9 event feeds) and a streaming reader that pipes `.zst` files through
  `zstd -dc` line by line. Only aggregate counts ever land in the repo.
- **Aggregation and the heatmap UI.** AI wrote the binning logic (800
  game-unit grid cells by map and ability, cells with n<2 suppressed) and
  the filterable heatmap front end.
- **Traceable claims.** The in-app RAG-style evidence card retrieves the
  exact aggregate behind each view — map, layer, n, source — so every number
  on screen can be traced back to its sample size. No fabricated statistics:
  if the sample is small, the UI says so.

## The bug the demo video caught

The most useful moment came after submission. The organizers pointed out
that our first demo video never actually showed the project running. While
recording a real 48-second screen capture of the live site, the Operator
layer on Pearl showed zero data — every time. Digging in, the cause was a
case mismatch in the map-name comparison (`h.map` vs the filter value),
fixed with a one-line `toLowerCase()` comparison (commit `78c46b9`). After
the fix, Pearl's Operator layer correctly shows 13 samples across 5 grid
cells. A polished video would have hidden that bug; recording the real
thing exposed it.

## A real JetBrains pass: PyCharm inspection

On 2026-12-30 we installed PyCharm Community Edition 2025.1.3.1 from
JetBrains' official download (SHA-256 verified against the published
checksum) on the cloud machine and ran its headless code inspection
(`inspect.sh`) over the whole project. It analyzed every file —
`aggregate.py`, `app.js`, `index.html`, the test, and the docs — and
reported, among spell-check noise (315 typo flags, mostly game terms like
VALORANT and map names):

- **Too broad exception clause** in `aggregate.py`: the streaming reader
  swallowed every error with a bare `except:`. We narrowed it to
  `except json.JSONDecodeError:` so real bugs can no longer hide behind
  malformed-line handling.
- **Trailing semicolon** in `aggregate.py`, removed.
- **No Python interpreter configured** for the project — still open, and
  honestly the reason a re-inspection still flags the exception clause:
  without an interpreter, PyCharm cannot resolve `json.JSONDecodeError`.
  The fix itself is verified by running the test suite
  (`tests/test_aggregate.py` → ok) and `py_compile`.

That last point is the honest shape of this workflow: the IDE inspection
found real code smells, the AI applied the fixes, and the remaining
warning is a configuration gap we are naming instead of hiding.

## What I rejected, and why

- Publishing record-level data: the hackathon license allows charts and
  aggregates, not raw records, so raw data stays out of the repo entirely.
- Downloading the full ~1.4GB corpus: unnecessary for a tendency indicator,
  and the sample limits are stated in the UI instead of papered over.
- Treating Operator kill positions as exact positions: they are labeled a
  tendency indicator only, because that is all the data supports.

## Human vs. AI, honestly

AI wrote most of the code and docs. I chose the problem, the sampling
strategy, the compliance boundaries, and I reviewed — and sometimes
overruled — the output. The workflow that worked was: AI proposes and
builds, I decide what is true enough to publish, and tools like the
PyCharm inspection keep both of us honest.
