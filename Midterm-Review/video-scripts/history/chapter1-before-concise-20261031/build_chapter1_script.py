"""Assemble the Chapter 1 Chinese recording script from workspace sources."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
PARTS = [
    ROOT / "work/00-guide.zh-CN.md",
    ROOT / "00-series-opening.zh-CN.md",
    ROOT / "work/01-network-switching.zh-CN.md",
    ROOT / "work/02-delay.zh-CN.md",
    ROOT / "work/03-layers-security.zh-CN.md",
    ROOT / "work/04-closing-and-sources.zh-CN.md",
]
OUTPUT = ROOT / "01-chapter1-full.zh-CN.md"


def read_part(path):
    text = path.read_text(encoding="utf-8-sig").strip()
    if path.name == "00-series-opening.zh-CN.md":
        text = re.sub(r"\A# [^\n]+\n+", "", text)
        text += "\n\n[画面：进入 Chapter 1 目录。]\n\n今天这一期，我们先把第一章完整串起来。我们会先看互联网由什么组成，再看资源怎么共享、时间花在哪里，接着讲分层和封装，最后补上网络安全的入门概念。遇到计算题，我会把条件、符号和单位一起讲清楚，大家可以跟着页面上的图和公式往下看。"
    elif path.name.startswith(("01-", "02-", "03-")):
        # Contributor modules may start with a document title; keep one H1 overall.
        text = re.sub(r"^# ", "## ", text, flags=re.M)
    text = text.replace("【", "[").replace("】", "]").replace("［", "[").replace("］", "]")
    text = text.replace("画面提示，不口播：", "画面：")
    text = re.sub(r"^(#{2,3}) 0([3-5])(?=[ .])", r"\1 \2", text, flags=re.M)
    text = re.sub(r"^## ([3-5]) ", r"## \1. ", text, flags=re.M)
    # Use common Markdown math syntax consistently.
    text = re.sub(r"\\\[(.*?)\\\]", lambda m: "\n\n$$\n" + m.group(1).strip() + "\n$$\n\n", text, flags=re.S)
    text = re.sub(r"\\\((.*?)\\\)", lambda m: "$" + m.group(1) + "$", text, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", text)


def main():
    missing = [str(p) for p in PARTS if not p.is_file()]
    if missing:
        raise FileNotFoundError("Missing source parts: " + ", ".join(missing))
    result = "\n\n".join(read_part(p) for p in PARTS) + "\n"
    if result.count("Hello guys, here is Felix") != 1:
        raise ValueError("The script must contain the agreed series opening once.")
    OUTPUT.write_text(result, encoding="utf-8", newline="\n")
    report = {
        "output": str(OUTPUT),
        "sources": [str(p) for p in PARTS],
        "characters": len(result),
        "han_characters": len(re.findall(r"[\u4e00-\u9fff]", result)),
        "words_and_numbers": len(re.findall(r"[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*", result)),
        "headings": re.findall(r"^#{1,3} .+$", result, flags=re.M),
        "display_math_blocks": len(re.findall(r"\$\$(.*?)\$\$", result, flags=re.S)),
        "recording_cues": len(re.findall(r"^\[画面[：:]", result, flags=re.M)),
    }
    (ROOT / "work/chapter1-script-build.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "headings"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
