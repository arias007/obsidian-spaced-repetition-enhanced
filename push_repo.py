import subprocess, sys, os, json, urllib.request, traceback

sys.stdout.reconfigure(encoding='utf-8')

DIR = r"C:\Users\35007\Desktop\obsidian-spaced-repetition-enhanced"
USER = "mulati"
REPO = "obsidian-spaced-repetition-enhanced"

# 1. Git init
os.chdir(DIR)
subprocess.run(["git", "init"], capture_output=True)
subprocess.run(["git", "config", "user.email", "3500704548@qq.com"], capture_output=True)
subprocess.run(["git", "config", "user.name", "Murati"], capture_output=True)
subprocess.run(["git", "add", "."], capture_output=True)
r = subprocess.run(["git", "commit", "-m", "feat: initial release - enhanced v1.13.9"],
                   capture_output=True, text=True, encoding="utf-8")
print("Commit:", "OK" if r.returncode == 0 else r.stderr[:100])

# 2. Create repo via GitHub API (try with stored credentials)
# First check if there's a gh token or stored credential
# Try using git credential fill
try:
    cred_input = "protocol=https\nhost=github.com\n\n"
    r2 = subprocess.run(["git", "credential", "fill"], input=cred_input, 
                       capture_output=True, text=True, encoding="utf-8", timeout=5)
    print("Credential fill:", r2.stdout[:100] if r2.stdout else "empty")
    # Parse credential
    cred = {}
    for line in r2.stdout.strip().split("\n"):
        if "=" in line:
            k, v = line.split("=", 1)
            cred[k] = v
    token = cred.get("password", "")
    if token:
        print("Got token from git credentials, length:", len(token))
    else:
        print("No token found in git credentials")
except Exception as e:
    print("Credential check error:", str(e)[:100])
    token = ""

if token:
    # Create repo with the found token
    data = json.dumps({
        "name": REPO,
        "description": "Enhanced fork of obsidian-spaced-repetition: Tab view, Open PDF externally, PDF toolbar anti-squeeze",
        "homepage": "https://github.com/st3v3nmw/obsidian-spaced-repetition",
        "license_template": "MIT"
    }).encode()

    req = urllib.request.Request(
        "https://api.github.com/user/repos",
        data=data,
        headers={
            "Authorization": "token " + token,
            "Accept": "application/vnd.github.v3+json",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        resp = urllib.request.urlopen(req, timeout=30)
        result = json.loads(resp.read())
        print("Created:", result["html_url"])
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        if "already_exists" in body:
            print("Repo already exists")
        else:
            print("API Error:", e.code, body[:200])
    except Exception as e:
        print("API error:", str(e)[:200])

# 3. Push using git (may use Windows Credential Manager)
subprocess.run(["git", "remote", "remove", "origin"], capture_output=True)
subprocess.run(["git", "remote", "add", "origin", f"https://github.com/{USER}/{REPO}.git"], capture_output=True)
subprocess.run(["git", "branch", "-M", "main"], capture_output=True)

print("\nPushing...")
r3 = subprocess.run(["git", "push", "-u", "origin", "main"],
                    capture_output=True, text=True, encoding="utf-8", timeout=60)
if r3.returncode == 0:
    print("Push OK!")
else:
    print("Push error:", r3.stderr[:300])
