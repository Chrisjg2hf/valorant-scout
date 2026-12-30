#!/usr/bin/env python3
"""Stream GRID sample -> public aggregates only. Raw data stays outside repo.
Usage: python3 aggregate.py --supp /path/supp --events /path/ev --games /path/meta/games.csv --out data/aggregates.json"""
import argparse,csv,json,subprocess,glob,collections,math,os
def stream(path):
    p=subprocess.Popen(["zstd","-dc",path],stdout=subprocess.PIPE,text=True)
    for line in p.stdout:
        try: yield json.loads(line)
        except json.JSONDecodeError: pass
def main():
    a=argparse.ArgumentParser(); a.add_argument("--supp"); a.add_argument("--events"); a.add_argument("--games"); a.add_argument("--out",default="data/aggregates.json"); args=a.parse_args()
    maps={}
    if args.games:
        for r in csv.DictReader(open(args.games)):
            if r["title"]=="val": maps[r["game_id"]]=r["map"]
    bins=collections.Counter(); ability=collections.Counter(); mapn=collections.Counter(); casts=0; series=set()
    for f in sorted(glob.glob(os.path.join(args.supp,"*.zst"))):
        for d in stream(f):
            pos=(d.get("interpolated") or {}).get("position")
            if not pos or d.get("quality") not in ("ok",None): continue
            m=maps.get(d["game_id"],"Unknown"); casts+=1; series.add(d["series_id"])
            ability[d["ability"]]+=1; mapn[m]+=1
            bins[(m,d["ability"],int(pos["x"]//800),int(pos["y"]//800))]+=1
    op_bins=collections.Counter(); op_n=0; op_maps=collections.Counter()
    for f in sorted(glob.glob(os.path.join(args.events,"*.zst"))):
        cur="Unknown"
        for d in stream(f):
            for e in d.get("events",[]):
                st=(e.get("actor") or {}).get("state") or {}
                for g in st.get("games",[]) or []:
                    if (g.get("map") or {}).get("name"): cur=g["map"]["name"].title()
                if e.get("type")=="player-killed-player":
                    delta=(e.get("actor") or {}).get("stateDelta") or {}
                    wk=((delta.get("round") or {}).get("weaponKills") or {})
                    pos=((st.get("game") or {}).get("position"))
                    if wk.get("operator") and pos:
                        op_n+=1; op_maps[cur]+=1
                        op_bins[(cur,int(pos["x"]//800),int(pos["y"]//800))]+=1
    out={"sample":{"ability_casts":casts,"series":len(series),"operator_kills":op_n,
      "note":"Stratified sample of official GRID starter data; aggregates only, no raw records."},
     "maps":dict(mapn),"abilities":dict(ability.most_common(30)),
     "heat":[{"map":m,"ability":ab,"gx":gx,"gy":gy,"n":n} for (m,ab,gx,gy),n in bins.items() if n>=2],
     "operator":{"by_map":dict(op_maps),"heat":[{"map":m,"gx":gx,"gy":gy,"n":n} for (m,gx,gy),n in op_bins.items() if n>=2]}}
    json.dump(out,open(args.out,"w"),indent=1); print(json.dumps(out["sample"]),len(out["heat"]))
if __name__=="__main__": main()
