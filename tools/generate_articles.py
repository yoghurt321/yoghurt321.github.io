#!/usr/bin/env python3
"""Scan article/<category>/*.md and write articles.json for the blog.

Usage: python tools/generate_articles.py
Re-run after adding or editing notes, then commit articles.json.
Existing dates are preserved so CI checkouts (which reset mtimes) do not
rewrite the whole archive with the current date.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLE_DIR = ROOT / "article"
OUTPUT = ROOT / "articles.json"

TAG_RULES = {
    "Linux": ["linux", "arch", "ubuntu", "wsl", "bash", "pacman", "systemd", "内核", "debian", "centos"],
    "网络": ["tcp", "ip地址", "dns", "网络", "端口", "http", "代理", "路由", "网关", "去广告", "抓包", "socket"],
    "安全": ["加密", "解密", "漏洞", "漏洞利用", "poc", "openssl", "md5", "rsa", "aes", "哈希", "安全", "证书",
             "sql注入", "sqlmap", "注入", "xss", "csrf", "ssrf", "payload", "union select"],
    "Docker": ["docker", "容器", "compose", "镜像"],
    "开发": ["git", "编译", "gcc", "golang", "java", "python", "环境变量", "依赖", "makefile"],
    "Android": ["adb", "android", "安卓", "模拟器", "手机"],
    "Windows": ["windows", "powershell", "cmd", "注册表", "vbs", "bat"],
    "脚本": ["脚本", "shell", "bash", "bat", "vbs", "powershell"],
    "系统": ["操作系统", "文件系统", "进程", "服务", "驱动", "命令"],
}

# Keep the tag set fixed to the nine labels already used on the site.
TAG_ORDER = ["Linux", "网络", "安全", "Docker", "开发", "Android", "Windows", "脚本", "系统"]
TAG_RULES = {tag: TAG_RULES[tag] for tag in TAG_ORDER}
CJK = re.compile(r"[\u4e00-\u9fff]")
LATIN_WORD = re.compile(r"[A-Za-z0-9_]+")


def strip_markdown(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"~~~.*?~~~", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"^\s{0,3}#{1,6}\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*>\s?", "", text, flags=re.M)
    text = re.sub(r"[*_~`|]+", "", text)
    text = re.sub(r"^\s*[-+*]\s+", "", text, flags=re.M)
    text = re.sub(r"^\s*\d+\.\s+", "", text, flags=re.M)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def first_paragraph(raw: str) -> str:
    body = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    blocks = re.split(r"\n\s*\n", body)
    collected: list[str] = []
    for block in blocks:
        block = block.strip()
        if not block or block.startswith(("#", "|", "![", "---", "===")):
            continue
        if block.startswith(">") and "[!" in block.split("\n", 1)[0]:
            lines = [l for l in block.splitlines() if not l.lstrip().startswith("> [!")]
            block = "\n".join(lines)
        clean = strip_markdown(block)
        if not clean:
            continue
        collected.append(clean)
        if sum(len(part) for part in collected) >= 60:
            break
    return " ".join(collected)


def headings(raw: str) -> list[str]:
    out = []
    for match in re.finditer(r"^#{1,6}\s+(.+)$", raw, flags=re.M):
        text = strip_markdown(match.group(1))
        text = re.sub(r"^[\d一二三四五六七八九十]+[.、]\s*", "", text)
        if text and text not in out:
            out.append(text)
    return out


def pick_tags(title: str, raw: str) -> list[str]:
    text = raw.lower()
    title_l = title.lower()
    scored = []
    for tag, words in TAG_RULES.items():
        score = 0
        for word in words:
            score += title_l.count(word) * 6
            score += min(text.count(word), 12)
        if score:
            scored.append((score, tag))
    scored.sort(key=lambda item: (-item[0], TAG_ORDER.index(item[1])))
    picked = [tag for score, tag in scored if score >= 3][:3]
    return picked


def reading_time(raw: str) -> int:
    clean = strip_markdown(raw)
    cjk = len(CJK.findall(clean))
    words = len(LATIN_WORD.findall(clean))
    return max(1, math.ceil(cjk / 400 + words / 220))


def first_image(raw: str) -> str:
    for match in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)", raw):
        src = match.group(1).strip()
        if re.match(r"^(https?:|data:|/)", src):
            continue
        return src
    return ""


def front_matter(raw: str) -> dict[str, str]:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", raw, flags=re.S)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip("\"'")
    return fields


def iso_date(value: str) -> str:
    match = re.search(r"\d{4}-\d{2}-\d{2}", value or "")
    return match.group(0) if match else ""


def iso_timestamp(value: str) -> str:
    match = re.search(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?)?", value or "")
    return match.group(0).replace(" ", "T") if match else ""


def previous_meta() -> dict[str, dict[str, str]]:
    try:
        data = json.loads(OUTPUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    meta = {}
    for item in data.get("articles", []):
        path = item.get("path")
        if not isinstance(path, str):
            continue
        created = item.get("created") or item.get("date")
        updated = item.get("updated") or created
        meta[path] = {
            "created": created if isinstance(created, str) else "",
            "updated": updated if isinstance(updated, str) else "",
        }
    return meta


def article_files(category_dir: Path) -> list[Path]:
    files: list[Path] = []
    for md in sorted(category_dir.rglob("*.md")):
        parts = md.relative_to(category_dir).parts
        if any(part.startswith(".") or part.startswith("image_") or part.endswith("_image") for part in parts[:-1]):
            continue
        if len(parts) > 1:
            top = category_dir / parts[0]
            if (top / "README.md").exists() or (top / "SKILL.md").exists():
                continue
        files.append(md)
    return files


def build() -> list[dict]:
    articles = []
    if not ARTICLE_DIR.exists():
        return articles
    known = previous_meta()
    for category_dir in sorted(ARTICLE_DIR.iterdir()):
        if not category_dir.is_dir():
            continue
        for md in article_files(category_dir):
            raw = md.read_text(encoding="utf-8-sig", errors="replace")
            fm = front_matter(raw)
            title = md.stem.strip()
            excerpt = first_paragraph(raw)
            if len(excerpt) < 8:
                heads = [h for h in headings(raw) if h.lower() not in title.lower()][:4]
                excerpt = " · ".join(heads) or "一篇尚未写摘要的笔记。"
            if len(excerpt) > 150:
                excerpt = excerpt[:147].rstrip() + "…"
            stat = md.stat()
            relative = md.relative_to(ROOT).as_posix()
            fallback_created = known.get(relative, {}).get("created") or time.strftime(
                "%Y-%m-%d", time.localtime(stat.st_mtime)
            )
            created = iso_date(fm.get("created", "")) or fallback_created
            updated = iso_timestamp(fm.get("updated", "")) or known.get(relative, {}).get("updated") or created
            articles.append(
                {
                    "title": title,
                    "path": relative,
                    "hash": hashlib.sha256(raw.encode("utf-8")).hexdigest()[:10],
                    "category": category_dir.name,
                    "tags": pick_tags(title, raw),
                    "excerpt": excerpt,
                    "cover": first_image(raw),
                    "created": created,
                    "updated": updated,
                    "minutes": reading_time(raw),
                    "chars": len(CJK.findall(strip_markdown(raw))) + len(LATIN_WORD.findall(strip_markdown(raw))),
                }
            )
    articles.sort(key=lambda a: (a["created"], a["title"]), reverse=True)
    return articles


def main() -> None:
    articles = build()
    payload = {
        "count": len(articles),
        "articles": articles,
    }
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT.relative_to(ROOT)} ({len(articles)} articles)")


if __name__ == "__main__":
    main()
