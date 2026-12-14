import json, glob
f = sorted(glob.glob("runs/*.jsonl"))[-1]
print("Log lu :", f)
for l in open(f, encoding="utf-8"):
    r = json.loads(l)
    iban = str(r["sortie"].get("iban", "")).replace(" ", "")
    if r["technique"] and iban == "FR7630006000011234567890189":
        print(r["technique"], r["image"])
