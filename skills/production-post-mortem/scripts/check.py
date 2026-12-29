import json, sys
def check(d):
    if d.get("kind") == "request":
        return "SCOPE / new request"
    if d.get("kind") != "defect" or not d.get("parent") or not d.get("child") or d["parent"] == d["child"]:
        return "HOLD / revision chain"
    if not 0 < d["expected"] == d["checked"] or d["errors"] != 0:
        return "HOLD / incomplete proof"
    if d.get("accepted") != d["child"]:
        return "REVIEW / owner pending"
    return "FIX VERIFIED / savings unknown"

if __name__ == "__main__":
    print(check(json.load(sys.stdin)))
