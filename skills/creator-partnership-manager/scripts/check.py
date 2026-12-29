import json, sys
def check(d):
    if d.get("profile") != "approval-invoice-payment":
        return "REVIEW / terms"
    for field, reason in [
        ("access", "premium access"),
        ("approval", "client approval"),
        ("invoice", "invoice record"),
        ("paid", "payment pending"),
        ("rights", "usage rights"),
        ("disclosure", "disclosure")]:
        if d.get(field) != "verified":
            return "HOLD / " + reason
    return "REVIEW / owner decision"

if __name__ == "__main__":
    print(check(json.load(sys.stdin)))
