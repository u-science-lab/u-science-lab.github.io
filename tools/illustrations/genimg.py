"""Generate one illustration with OpenRouter (openai/gpt-image-2.6-sunburst).
usage: python genimg.py <out.png> <aspect e.g. 1:1|3:2|16:9> <prompt>"""
import base64, json, os, sys, urllib.request
def key():
    for line in open(os.path.expanduser("~/.env")):
        if line.startswith("OPENROUTER_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
out, aspect, prompt = sys.argv[1], sys.argv[2], sys.argv[3]
SIZE = {"1:1": "1024x1024", "3:2": "1536x1024", "2:3": "1024x1536", "16:9": "1536x1024"}
body = {"model": "openai/gpt-image-2.6-sunburst", "prompt": prompt, "size": SIZE.get(aspect, aspect), "n": 1, **({"background": os.environ["IMG_BG"]} if os.environ.get("IMG_BG") else {})}
rq = urllib.request.Request(os.environ.get("IMG_URL", "https://openrouter.ai/api/v1/images/generations"), data=json.dumps(body).encode(),
                            headers={"Authorization": "Bearer " + key(), "Content-Type": "application/json"})
try:
    r = json.load(urllib.request.urlopen(rq, timeout=600))
except urllib.error.HTTPError as e:
    sys.exit("HTTP %d %s" % (e.code, e.read().decode()[:800]))
d = (r.get("data") or [{}])[0]
if d.get("b64_json"):
    open(out, "wb").write(base64.b64decode(d["b64_json"]))
elif d.get("url"):
    u = d["url"]
    blob = base64.b64decode(u.split(",", 1)[1]) if u.startswith("data:") else urllib.request.urlopen(u, timeout=300).read()
    open(out, "wb").write(blob)
else:
    sys.exit("no image: " + json.dumps(r)[:800])
print(out, "ok", r.get("usage", {}).get("cost"))
