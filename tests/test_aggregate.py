import json,os
def test_aggregates():
    d=json.load(open(os.path.join(os.path.dirname(__file__),"..","data","aggregates.json")))
    assert d["sample"]["ability_casts"]>0 and d["heat"]
    assert all(h["n"]>=2 for h in d["heat"])
    assert "player_id" not in json.dumps(d)
if __name__=="__main__": test_aggregates(); print("ok")
