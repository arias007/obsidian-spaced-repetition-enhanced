# -*- coding: utf-8 -*-
"""Create GitHub repo and push"""
import subprocess, json, urllib.request, sys, io, os

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

GITHUB_USER = "mulati"
GITHUB_TOKEN = "Asdf823543@"
REPO_NAME = "obsidian-spaced-repetition-enhanced"
REPO_DIR = r"C:\Users\35007\Desktop\obsidian-spaced-repetition-enhanced"

# 1. Create repo via API
print("1. Creating GitHub repo...")
data = json.dumps({
    "name": REPO_NAME,
    "description": "Enhanced fork of obsidian-spaced-repetition: Tab view in status bar, Open PDF externally, PDF toolbar anti-squeeze",
    "homepage": "https://github.com/st3v3nmw/obsidian-spaced-repetition",
    "has_issues": True,
    "has_wiki": False,
    "license_template": "MIT"
}).encode('utf-8')

req = urllib.request.Request(
    'https://api.github.com/user/repos',
    data=data,
    headers={
        'Authorization': f'token {GITHUB_TOKEN}',
        'Accept': 'application/vnd.github.v3+json',
        'Content-Type': 'application/json'
    },
    method='POST'
)

try:
    resp = urllib.request.urlopen(req, timeout=30)
    result = json.loads(resp.read().decode('utf-8'))
    print(f"   Created: {result['full_name']}")
    print(f"   URL: {result['html_url']}")
    clone_url = result['clone_url']
except urllib.error.HTTPError as e:
    body = e.read().decode('utf-8')
    if '"already_exists"' in body:
        print("   Repo already exists, continuing...")
        clone_url = f"https://github.com/{GITHUB_USER}/{REPO_NAME}.git"
    else:
        print(f"   Error: {e.code} {body}")
        sys.exit(1)

# 2. Init git and push
os.chdir(REPO_DIR)
print("\n2. Initializing git...")

# Configure git for this repo
subprocess.run(['git', 'init'], capture_output=True)
subprocess.run(['git', 'config', 'user.email', '3500704548@qq.com'], capture_output=True)
subprocess.run(['git', 'config', 'user.name', 'mulati'], capture_output=True)

# Add all files
subprocess.run(['git', 'add', '.'], capture_output=True)
result = subprocess.run(['git', 'commit', '-m', 'feat: initial release - enhanced v1.13.9\n\nBased on obsidian-spaced-repetition v1.13.9 by Stephen Mwangi\nEnhancements:\n- Status bar Tab view\n- Open PDF externally button\n- PDF toolbar anti-squeeze (CSS+JS)'], 
                       capture_output=True, text=True, encoding='utf-8')
print(f"   Commit: {result.stdout.strip()[:80]}")

# Set remote and push
subprocess.run(['git', 'remote', 'remove', 'origin'], capture_output=True)
auth_url = f"https://{GITHUB_USER}:{GITHUB_TOKEN}@github.com/{GITHUB_USER}/{REPO_NAME}.git"
subprocess.run(['git', 'remote', 'add', 'origin', auth_url], capture_output=True)
subprocess.run(['git', 'branch', '-M', 'main'], capture_output=True)

print("\n3. Pushing to GitHub...")
result = subprocess.run(['git', 'push', '-u', 'origin', 'main'], 
                       capture_output=True, text=True, encoding='utf-8')
if result.returncode == 0:
    print("   Pushed successfully!")
else:
    print(f"   Push error: {result.stderr[:200]}")

# 4. Create release
print("\n4. Creating release...")
release_data = json.dumps({
    "tag_name": "v1.13.9-enhanced.1",
    "target_commitish": "main",
    "name": "v1.13.9-enhanced.1 - Initial Enhanced Release",
    "body": """## Spaced Repetition Enhanced v1.13.9-enhanced.1

Based on [obsidian-spaced-repetition v1.13.9](https://github.com/st3v3nmw/obsidian-spaced-repetition) by Stephen Mwangi.

### Enhancements

1. **Status Bar Tab View** - Show tab view in status bar for quick review mode switching
2. **Open PDF Externally** - New button to open PDF attachments in system default reader
3. **PDF Toolbar Anti-Squeeze** - Fix PDF toolbar getting squeezed during review (CSS + JS dual fix)

### Installation

1. Download `main.js`, `manifest.json`, `styles.css` from this release
2. Place them in your vault's `.obsidian/plugins/obsidian-spaced-repetition-enhanced/` folder
3. Enable in Obsidian Settings → Community Plugins

### Notes

- Disable the original SR plugin before enabling this enhanced version
- Data format is fully compatible with the original plugin""",
    "draft": False
}).encode('utf-8')

req2 = urllib.request.Request(
    f'https://api.github.com/repos/{GITHUB_USER}/{REPO_NAME}/releases',
    data=release_data,
    headers={
        'Authorization': f'token {GITHUB_TOKEN}',
        'Accept': 'application/vnd.github.v3+json',
        'Content-Type': 'application/json'
    },
    method='POST'
)

try:
    resp2 = urllib.request.urlopen(req2, timeout=30)
    rel = json.loads(resp2.read().decode('utf-8'))
    print(f"   Release: {rel['tag_name']}")
    print(f"   URL: {rel['html_url']}")
except Exception as e:
    print(f"   Release error: {e}")

print("\nDone!")
print(f"Repo: https://github.com/{GITHUB_USER}/{REPO_NAME}")
