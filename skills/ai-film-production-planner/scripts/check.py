import json, sys
def check(d):
    if not d.get("required"):
        return "HOLD / missing brief"
    missing = sorted(set(d["required"]) - set(d["available"]))
    if missing:
        return "HOLD / missing " + ", ".join(missing)
    if d.get("rights") != "cleared":
        return "HOLD / rights"
    if not 0 <= d["spent"] <= d["cap"] or not 0 <= d["attempt"] < d["limit"]:
        return "HOLD / budget or attempts"
    return "READY / inputs present"

if __name__ == "__main__":
    print(check(json.load(sys.stdin)))
