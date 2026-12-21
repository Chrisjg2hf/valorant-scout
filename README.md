# VALORANT Scout

Tactical scouting tool for Cloud9 x JetBrains Sky The Limit 2026: utility-cast and Operator-position heatmaps with map/ability filters, sample sizes, and RAG-style evidence cards.

## Run
```bash
python3 -m http.server 8000  # open http://localhost:8000
```
## Rebuild aggregates (data stays outside repo)
```bash
# clone official starter NEXT TO this project, then:
python3 aggregate.py --supp ../stl-hackathon-2026-grid-starter/val-ability-supplements --events ../stl-hackathon-2026-grid-starter/val --games ../stl-hackathon-2026-grid-starter/meta/games.csv
```
Requires `zstd` CLI. Only aggregate counts are written to `data/aggregates.json`.

## JetBrains
Project includes `.idea/` configuration; developed/inspected in PyCharm/WebStorm workflow (Python + JS).
