import urllib.request, json, sys, subprocess, os

sys.stdout.reconfigure(encoding='utf-8')

TOKEN = "Asdf823543@"
USER = "mulati"
REPO = "obsidian-spaced-repetition-enhanced"
DIR = r"C:\Users\35007\Desktop\obsidian-spaced-repetition-enhanced"

# 1. Create repo
print("1. Creating GitHub repo...")
data = json.dumps({
    "name": REPO,
    "description": "Enhanced fork of obsidian-spaced-repetition: Tab view, Open PDF externally, PDF toolbar anti-squeeze",
    "homepage": "https://github.com/st3v3nmw/obsidian-spaced-repetition",
    "has_issues": True,
    "has_wiki": False,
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
    result = json.loads(resp.read())
    print("   Created:", result["full_name"])
    print("   URL:", result["html_url"])
except urllib.error.HTTPError as e:
    body = e.read().decode()
    if "already_exists" in body:
        print("   Repo already exists, continuing...")
    else:
        print("   Error:", e.code, body[:300])
        sys.exit(1)

# 2. Git init and push
os.chdir(DIR)
print("\n2. Git init...")
subprocess.run(["git", "init"], capture_output=True)
subprocess.run(["git", "config", "user.email", "3500704548@qq.com"], capture_output=True)
subprocess.run(["git", "config", "user.name", "mulati"], capture_output=True)
subprocess.run(["git", "add", "."], capture_output=True)
r = subprocess.run(["git", "commit", "-m", "feat: initial release - enhanced v1.13.9"], 
                   capture_output=True, text=True, encoding="utf-8")
print("   Commit:", "OK" if r.returncode == 0 else r.stderr[:100])

subprocess.run(["git", "remote", "remove", "origin"], capture_output=True)
auth_url = "https://" + USER + ":" + TOKEN + "@github.com/" + USER + "/" + REPO + ".git"
subprocess.run(["git", "remote", "add", "origin", auth_url], capture_output=True)
subprocess.run(["git", "branch", "-M", "main"], capture_output=True)

print("\n3. Pushing...")
r = subprocess.run(["git", "push", "-u", "origin", "main"], 
                   capture_output=True, text=True, encoding="utf-8")
print("   Push:", "OK" if r.returncode == 0 else r.stderr[:200])

# 3. Create release
print("\n4. Creating release...")
release_data = json.dumps({
    "tag_name": "v1.13.9-enhanced.1",
    "target_commitish": "main",
    "name": "v1.13.9-enhanced.1",
    "body": "Based on obsidian-spaced-repetition v1.13.9 by Stephen Mwangi\n\nEnhancements:\n1. Status Bar Tab View\n2. Open PDF Externally button\n3. PDF Toolbar Anti-Squeeze (CSS+JS)\n\nInstallation: Download main.js, manifest.json, styles.css and place in .obsidian/plugins/obsidian-spaced-repetition-enhanced/",
    "draft": False
}).encode()

req2 = urllib.request.Request(
    "https://api.github.com/repos/" + USER + "/" + REPO + "/releases",
    data=release_data,
    headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json"
    },
    method="POST"
)

try:
    resp2 = urllib.request.urlopen(req2, timeout=30)
    rel = json.loads(resp2.read())
    print("   Release:", rel["tag_name"])
    print("   URL:", rel["html_url"])
except Exception as e:
    print("   Release error:", str(e)[:200])

print("\nDone! https://github.com/" + USER + "/" + REPO)
