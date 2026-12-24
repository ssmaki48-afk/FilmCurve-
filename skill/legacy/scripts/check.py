import argparse, re, sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

def audit(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file() or path.suffix.lower() != ".md":
        return ["Missing or outside project: " + name]
    doc = path.read_text(encoding="utf-8-sig")
    problems = []
    for title in ("方向", "基线", "运行与验证", "决策与教训", "发行与权限", "下一步"):
        if not re.search(r"^## +"+title+r"[ \t]*\r?$(?:\s*\n)(?!\s*#)\s*\S", doc, re.M):
            problems.append("Check section: " + title)
    for ref in re.findall(r"\]\(([^()\n]+)\)", doc):
        if ref.startswith(("#","http://","https://","mailto:")):
            continue
        target = (path.parent / unquote(urlsplit(ref).path)).resolve()
        if urlsplit(ref).scheme or urlsplit(ref).netloc or not target.is_relative_to(root) or not target.is_file():
            problems.append("Check link: " + ref)
    return problems

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--file", default="HANDOFF.md")
    args = parser.parse_args()
    issues = audit(args.root.resolve(), args.file)
    print("\n".join(issues) or "OK: six sections and local file links")
    sys.exit(bool(issues))
