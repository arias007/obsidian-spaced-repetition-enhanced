import urllib.request, json, sys, traceback
sys.stdout.reconfigure(encoding='utf-8')

TOKEN = "Asdf823543@"
data = json.dumps({
    "name": "obsidian-spaced-repetition-enhanced",
    "description": "Enhanced fork of obsidian-spaced-repetition: Tab view, Open PDF externally, PDF toolbar anti-squeeze",
    "license_template": "MIT"
}).encode()

req = urllib.request.Request(
    "https://api.github.com/user/repos",
    data=data,
    headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json"
    },
    method="POST"
)

try:
    resp = urllib.request.urlopen(req, timeout=30)
    r = json.loads(resp.read())
    print("OK:", r.get("full_name", ""), r.get("html_url", ""))
except urllib.error.HTTPError as e:
    print("HTTP Error:", e.code)
    print(e.read().decode()[:500])
except Exception as e:
    traceback.print_exc()
