import json, re, sys, collections
folder = sys.argv[1]
T = json.load(open(folder + "/test.json", encoding="utf-8"))
print("items", len(T))
TOP = ["3.1 Physical properties", "3.2 Chemical properties of metals", "3.3 How do metals and non-metals react?", "3.4 Occurrence of metals", "3.5 Corrosion"]
AR0 = "Both A and R are true, and R is the correct explanation of A."
ok = True
for d in T:
    o = d["options"]
    errs = []
    if len(o) != 4 or len(set(o)) != 4: errs.append("options")
    if d["answer"] not in range(4): errs.append("answer")
    ks = set(d["mistakes"])
    if ks != {str(i) for i in range(4)} - {str(d["answer"])}: errs.append("mistakes keys")
    if d["topic"] not in TOP: errs.append("topic")
    if d.get("test") is not True: errs.append("test")
    if "Assertion" in d["q"] and (not d.get("fixed") or o[0] != AR0): errs.append("AR")
    if re.search(r"->|\\\(|\$|<[a-z]+>|\*\*", json.dumps(d, ensure_ascii=False)): errs.append("style")
    if re.search(r"option [A-D]\b|\(a\)|\(b\)", d["explain"] + json.dumps(d["mistakes"])): errs.append("option letter")
    if errs: ok = False; print(d["id"], errs)
print("valid" if ok else "INVALID")
c = collections.Counter((d["topic"][:3], d["level"]) for d in T)
for t in TOP:
    print(t[:3], {l: c[(t[:3], l)] for l in ["easy", "medium", "hard"]})
print(collections.Counter(d["level"] for d in T), collections.Counter(d["answer"] for d in T))

# overlap check vs all existing stems
def norm(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9₀-₉⁺⁻ ]+", " ", s)
    stop = set("the a an of in is are to and which with for by on it its this that as be from at or what will these following".split())
    return [w for w in s.split() if w not in stop]
ex = []
for f in ["q-1", "q-2", "q-3", "q-4", "q-5", "ncert", "exemplar"]:
    for d in json.load(open(f"{folder}/{f}.json", encoding="utf-8")):
        ex.append((d["id"], d["q"], d.get("pattern", "")))
def jac(a, b):
    a, b = set(a), set(b)
    return len(a & b) / max(1, len(a | b))
def big(a):
    return set(zip(a, a[1:]))
for d in T:
    w = norm(d["q"])
    best = sorted(((jac(w, norm(q)), len(big(w) & big(norm(q))) / max(1, len(big(w))), i) for i, q, p in ex), reverse=True)[:2]
    print(d["id"], " ".join("%s j=%.2f b=%.2f" % (i, j, b) for j, b, i in best))
