"""Print the readable text of a saved Tavily result, without LibreTexts' LaTeX set-up lines."""
import json, re, sys
path = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
raw = open(path, encoding="utf-8").read()
try:
    data = json.loads(raw)
except json.JSONDecodeError:
    start = raw.index("{")
    data = json.loads(raw[start:raw.rindex("}") + 1])
if isinstance(data, list):
    data = json.loads(data[0]["text"])
for item in data.get("results", []):
    text = item["raw_content"]
    text = re.sub(r"\\\( *\\newcommand.*?\\\)\s*", "", text, flags=re.S)
    lines = [l for l in text.splitlines() if "newcommand" not in l and "mindtouch.page#thumbnail" not in l.replace("mindtouch.page#thumbnail", "", 0)]
    lines = [l for l in lines if l.strip()]
    print("=====", item["url"])
    print("\n".join(lines)[:limit])
for item in data.get("failed_results", []):
    print("FAILED", item)
