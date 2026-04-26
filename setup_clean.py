# -*- coding: utf-8 -*-
"""清理多余文件，准备发布"""
import os, shutil

DIR = r"C:\Users\35007\Desktop\obsidian-spaced-repetition-enhanced"

# 删除多余脚本
to_delete = ["create_repo.py", "create_repo2.py", "push_repo.py", "test_api.py"]
for f in to_delete:
    fp = os.path.join(DIR, f)
    if os.path.exists(fp):
        os.remove(fp)
        print(f"已删除: {f}")

# 重新提交
import subprocess
os.chdir(DIR)
subprocess.run(["git", "rm", "--cached"] + to_delete, capture_output=True)
subprocess.run(["git", "add", "."], capture_output=True)
r = subprocess.run(["git", "commit", "-m", "chore: remove temp scripts, ready for release"],
                   capture_output=True, text=True, encoding="utf-8")
print("Commit:", "OK" if r.returncode == 0 else r.stderr[:100])

# 检查文件列表
files = [f for f in os.listdir(DIR) if not f.startswith('.')]
print(f"\n最终文件: {files}")
