#!/usr/bin/env python3
"""Kiểm tài liệu của plugin devloopflow trước khi release.

Kiểm:
1. Version giống nhau ở manifest Claude Code, Codex, Antigravity và marketplace Claude Code.
2. Mỗi skills/<tên>/SKILL.md có frontmatter, `name` đúng bằng tên thư mục, có `description`.
3. Mọi đường dẫn tương đối trong dấu backtick (`../x/y.md`, `references/..`, `templates/..`, `role.md`) trỏ tới file có thật.
4. Mô tả plugin liệt kê đúng các skill đang có.
5. Mô tả plugin khớp nhau giữa .claude-plugin/plugin.json, .claude-plugin/marketplace.json và .codex-plugin/plugin.json.
6. Bảng Skill trong README.md liệt kê đúng các skill đang có.
7. Mọi tham chiếu /devloopflow:<skill> trong README và skills/ là skill có thật.

Chạy: python scripts/check-docs.py   (thoát mã 1 nếu có lỗi)
"""
import io
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
errors, warnings = [], []


def rd(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def err(msg):
    errors.append(msg)


# 1. version
versions = {}
for rel in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".antigravity-plugin/plugin.json"):
    try:
        versions[rel] = json.loads(rd(os.path.join(ROOT, rel)))["version"]
    except Exception as e:  # noqa: BLE001
        err("Không đọc được version của %s: %s" % (rel, e))
try:
    mk = json.loads(rd(os.path.join(ROOT, ".claude-plugin/marketplace.json")))
    versions[".claude-plugin/marketplace.json"] = mk["plugins"][0]["version"]
except Exception as e:  # noqa: BLE001
    err("Không đọc được version của marketplace.json: %s" % e)
if len(set(versions.values())) > 1:
    err("Version không đồng nhất: %s" % versions)

# 2. frontmatter của SKILL.md
skill_names = []
for name in sorted(os.listdir(SKILLS)):
    d = os.path.join(SKILLS, name)
    if not os.path.isdir(d):
        continue
    md = os.path.join(d, "SKILL.md")
    if not os.path.isfile(md):
        err("skills/%s thiếu SKILL.md" % name)
        continue
    skill_names.append(name)
    text = rd(md)
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        err("skills/%s/SKILL.md thiếu frontmatter" % name)
        continue
    fm = m.group(1)
    nm = re.search(r"^name:\s*(.+?)\s*$", fm, re.M)
    if not nm or nm.group(1).strip() != name:
        err("skills/%s/SKILL.md: name (%s) khác tên thư mục" % (name, nm.group(1) if nm else "thiếu"))
    if not re.search(r"^description:\s*\S", fm, re.M):
        err("skills/%s/SKILL.md thiếu description" % name)

# 3. đường dẫn tương đối trong backtick
TOKEN = re.compile(r"`((?:\.\./|references/|templates/)[^`\s]+|role\.md)`")
SKIP = re.compile(r"[<>*{}$|]|\.\.\.")
for dirpath, _dirs, files in os.walk(SKILLS):
    for fn in files:
        if not fn.endswith(".md"):
            continue
        path = os.path.join(dirpath, fn)
        rel_skill = os.path.relpath(path, SKILLS).split(os.sep)
        skill_dir = os.path.join(SKILLS, rel_skill[0])
        for lineno, line in enumerate(rd(path).splitlines(), 1):
            for tok in TOKEN.findall(line):
                tok = tok.rstrip(".,;:)")
                if SKIP.search(tok):
                    continue
                if tok == "role.md" and rel_skill[0] == "conventions":
                    continue  # nhắc chung về role.md của các skill khác, không phải path
                cands = [os.path.normpath(os.path.join(dirpath, tok)),
                         os.path.normpath(os.path.join(skill_dir, tok))]
                if not any(os.path.exists(c) for c in cands):
                    err("%s:%d trỏ tới `%s` nhưng file không tồn tại" %
                        (os.path.relpath(path, ROOT).replace(os.sep, "/"), lineno, tok))

# 4. mô tả plugin liệt kê skill
try:
    desc = json.loads(rd(os.path.join(ROOT, ".claude-plugin/plugin.json")))["description"]
    listed = re.search(r"các skill rời \(([^)]*)\)", desc)
    if listed:
        names = {x.strip() for x in listed.group(1).split(",")}
        for n in names - set(skill_names):
            err("Mô tả plugin nhắc skill `%s` nhưng không có thư mục skills/%s" % (n, n))
        for n in set(skill_names) - names - {"run", "conventions"}:
            warnings.append("Skill `%s` chưa có trong mô tả plugin (.claude-plugin/plugin.json)" % n)
except Exception as e:  # noqa: BLE001
    warnings.append("Không kiểm được mô tả plugin: %s" % e)

# 5. mô tả plugin khớp nhau giữa các manifest (claude plugin, claude marketplace, codex plugin)
try:
    claude_desc = json.loads(rd(os.path.join(ROOT, ".claude-plugin/plugin.json"))).get("description")
    codex_desc = json.loads(rd(os.path.join(ROOT, ".codex-plugin/plugin.json"))).get("description")
    mk_desc = (json.loads(rd(os.path.join(ROOT, ".claude-plugin/marketplace.json"))).get("plugins") or [{}])[0].get("description")
    if len({claude_desc, codex_desc, mk_desc}) > 1:
        err("Mô tả plugin lệch nhau giữa .claude-plugin/plugin.json, .claude-plugin/marketplace.json và .codex-plugin/plugin.json")
except Exception as e:  # noqa: BLE001
    err("Không kiểm được mô tả plugin giữa các manifest: %s" % e)

# 6. bảng Skill trong README khớp thư mục skills/
readme_path = os.path.join(ROOT, "README.md")
if os.path.isfile(readme_path):
    table = set(re.findall(r"^\|\s*`([a-z][a-z0-9-]*)`\s*\|", rd(readme_path), re.M))
    for n in sorted(set(skill_names) - table):
        err("README.md thiếu skill `%s` trong bảng Skill" % n)
    for n in sorted(table - set(skill_names)):
        err("README.md nhắc skill `%s` nhưng không có thư mục skills/%s" % (n, n))

# 7. tham chiếu /devloopflow:<skill> phải là skill có thật
cmd_re = re.compile(r"/devloopflow:([a-z][a-z0-9-]*)")
md_files = []
if os.path.isfile(readme_path):
    md_files.append(readme_path)
for dirpath, _dirs, files in os.walk(SKILLS):
    for fn in sorted(files):
        if fn.endswith(".md"):
            md_files.append(os.path.join(dirpath, fn))
for path in md_files:
    for name in cmd_re.findall(rd(path)):
        if name not in set(skill_names):
            err("%s nhắc /devloopflow:%s nhưng skill không tồn tại" %
                (os.path.relpath(path, ROOT).replace(os.sep, "/"), name))

for w in warnings:
    print("CẢNH BÁO:", w)
for e in errors:
    print("LỖI:", e)
print("Skill: %d | lỗi: %d | cảnh báo: %d | version: %s" %
      (len(skill_names), len(errors), len(warnings), ", ".join(sorted(set(versions.values()))) or "?"))
sys.exit(1 if errors else 0)
