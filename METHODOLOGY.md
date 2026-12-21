# Methodology

- Source: official `cloud9esports/stl-hackathon-2026-grid-starter` (GRID data, hackathon license).
- Sampling: stratified subset (every 70th VALORANT series, 12 ability-supplement files) + 12 Cloud9 event feeds for Operator snapshots. Full corpus (~1.4GB compressed) was not downloaded.
- Streaming: `.zst` read via `zstd -dc` pipe, line-by-line JSON; nothing decompressed to disk in repo.
- Ability heat: interpolated cast position, quality=ok, binned to 800 game-unit grid cells by map (joined via meta/games.csv locally) and ability. Cells n<2 suppressed.
- Operator heat: Operator kill positions from player-killed-player events, binned likewise — tendency indicator only.
- License compliance: raw/derived record-level data excluded via .gitignore; only aggregate counts published, per starter README ("charts and aggregate results are fine to commit").
- Limits: small sample, map pool skew, 1Hz positions in some events; always read sample size in UI.
