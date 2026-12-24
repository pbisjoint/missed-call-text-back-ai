"""what_people_type.py "<object or beginning of a question>" [...] [--country us]     the questions people really type about an object: Google's and YouTube's own suggestions
For titles and topics. Found on 24 Dec 2026: the staple Short had a title nobody types, while "why do staplers have two settings" was the first suggestion of Google.
A question near the top that many different beginnings lead to is a good title. Nothing found = nobody asks it: another topic or another word for the thing.
Suggestions show THAT people type it, not how many. Needs only Python and the internet."""
import sys, json, re, time, urllib.parse, urllib.request
START = ["why do {p} have", "why does a {s} have", "why does my {s}", "why are {p}", "why is there a {s}", "why do {p}", "what is the {s} for", "what are the {s}", "how do {p}", "{s}", "{s} hidden", "{p} meaning", "why {s}"]
REPAIR = re.compile(r"how to|fix|not work|clean|replace|\bmy\b.*(leak|smell|slow|stop|delay|go left|go right|skip|jam|stuck)|full form|roblox|whatsapp")   # people with a broken thing, not curious people
def ask(q, yt, gl):
    u = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "firefox", "hl": "en", "gl": gl, "q": q, **({"ds": "yt"} if yt else {})})
    for k in range(3):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("latin1"))[1]
        except Exception as e: err = e; time.sleep(1 + k)
    print("   no answer:", q, err, file=sys.stderr); return []
def plural(s): return s if s.endswith("s") else s[:-1] + "ies" if re.search("[^aeiou]y$", s) else s + "es" if re.search("(s|x|ch|sh)$", s) else s + "s"
def look(thing, gl="us"):
    P = {}; main = re.findall(r"[a-z0-9]+", thing.lower()); free = main[0] in ("why", "what", "how", "do", "does", "is", "are", "can", "which"); key = "" if free else main[-1][:5]
    for t in ([thing, thing + " a", thing + " the", thing + " my"] if free else START):
        q = t.format(s=thing, p=plural(thing))
        for yt in (False, True):
            for r, x in enumerate(ask(q, yt, gl)):
                if key in x: d = P.setdefault(x, [0, 0, 99, ""]); d[yt] += 1; d[2] = min(d[2], r + 1)
    return sorted(((x, g, y, r) for x, (g, y, r, _) in P.items()), key=lambda v: -(v[1] + 1.5 * v[2]) + v[3] * .3 + (3 if REPAIR.search(v[0]) else 0))
if __name__ == "__main__":
    a = sys.argv[1:]; gl = "us"
    if "--country" in a: i = a.index("--country"); gl = a[i + 1]; a = a[:i] + a[i + 2:]
    if not a: sys.exit(__doc__)
    for thing in a:
        R = look(thing, gl); Q = [r for r in R if re.match(r"(why|what|how|do|does|is|are|can|which)\b", r[0])]
        print(f"\n== {thing}: {len(R)} suggestions, {len(Q)} questions   (found by how many beginnings: Google, YouTube | best place)")
        for x, g, y, r in (Q[:14] or R[:8]): print(f"  {g:2} {y:2} | {r:2}  {x}")
