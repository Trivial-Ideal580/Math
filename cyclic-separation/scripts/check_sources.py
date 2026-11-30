"""Check translation structure and the declared formal-audit boundary."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]


def read_text(path):
    # 显式 UTF-8：Windows 中文环境的默认编码是 GBK，read_text() 会直接抛 UnicodeDecodeError。
    return Path(path).read_text(encoding="utf-8")


zh = read_text(root / "paper/cyclic-separation-zh.tex")
en = read_text(root / "paper/cyclic-separation-en.tex")
for environment in ("thm", "prop", "cor", "proof"):
    token = "\\begin{" + environment + "}"
    assert zh.count(token) == en.count(token), environment
labels = lambda text: re.findall(r"\\label\{([^}]+)\}", text)
for text in (zh, en):
    defined = labels(text)
    assert len(defined) == len(set(defined)), "Duplicate labels"
    refs = re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", text)
    assert set(refs) <= set(defined), "Unresolved reference"
assert set(labels(zh)) == set(labels(en)), "Translation label mismatch"
assert not re.search("[\u4e00-\u9fff]", en), "Untranslated Chinese text"

def theorem_order(text):
    return re.findall(r"\\begin\{(thm|prop|cor)\}", text)
assert theorem_order(zh) == theorem_order(en)
assert len(json.loads(read_text(root / "audit/coverage.json"))) == 30
for filename in ("cyclic-separation-zh.tex", "cyclic-separation-en.tex"):
    text = read_text(root / "paper" / filename)
    appendix = text.split("\\begin{verbatim}\n")[-1].split("\\end{verbatim}")[0]
    assert appendix.strip() == read_text(root / "scripts/threshold_certificate.py").strip()
for path in (root / "lean").rglob("*.lean"):
    if ".lake" in path.parts:
        continue
    source = read_text(path)
    source = re.sub(r"/-.*?-/", "", source, flags=re.S)
    source = re.sub(r"--[^\n]*", "", source)
    assert not re.search(r"\b(sorry|admit|axiom|native_decide)\b", source), path
print("Translation structure, certificate correspondence, and Lean source checks passed.")
