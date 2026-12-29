import json, sys
import hashlib
from pathlib import Path

def check(d):
    if not d.get("accepted") or d["revision"] != d["accepted"]:
        return "HOLD / revision"
    if d.get("exclusive") is not True:
        return "HOLD / format"
    v = d["variant"]
    path = Path(d["file"])
    with path.open("rb") as f:
        digest = hashlib.sha256()
        for block in iter(lambda: f.read(1048576), b""):
            digest.update(block)
    if digest.hexdigest() != d["sha256"] or path.name != v["files"]["video"]:
        return "HOLD / wrong master"
    p = v["publication"]
    if len(p["titles"]) != 1 or not 0 < len(p["titles"][0].strip()) <= 100:
        return "HOLD / title"
    if not v.get("playlist", {}).get("name", "").strip():
        return "HOLD / playlist"
    desc, tags = p["description"].strip(), p["tags"].strip()
    if not 4500 <= len(desc) <= 5000 or not 450 <= len(tags) <= 500:
        return "REVIEW / copy length"
    return "MATCH / master and fields"

if __name__ == "__main__":
    print(check(json.load(sys.stdin)))
