#!/usr/bin/env python3
"""Lightweight cross-platform style linter for Yifei Academic Style v2."""
import math
import re
import sys
from pathlib import Path

BANNED_RE = re.compile(
    r"\b(crucially|notably|importantly|fundamentally|critically|strikingly|decisively|"
    r"substantially|consistently|seamlessly|seamless|delve|realm|tapestry|multifaceted|"
    r"pivotal|leveraging|leverage|unlocks|circumvent|streamlined|designate|"
    r"operational scaffolding|non-linear disparities|remains an open challenge)\b",
    re.IGNORECASE,
)
PART_RE = re.compile(
    r",\s+(forcing|making|leading|aiming|enabling|allowing|resulting|creating|providing|"
    r"ensuring|causing|yielding|achieving|outperforming|capturing|requiring|reducing|"
    r"improving|highlighting|demonstrating|revealing|thereby)\b",
    re.IGNORECASE,
)
DASH_RE = re.compile(r"—|---|(?<!\d|\])--(?!\d|\[)")
ANTITHESIS_RE = re.compile(r"\b(rather than|not merely)\b", re.IGNORECASE)
PASSIVE_RE = re.compile(r"\b(is|are|was|were|be|been|being)\s+[a-z]+(ed|en)\b", re.IGNORECASE)
FORMAL_RE = re.compile(
    r"^\s*(However|Moreover|Furthermore|Therefore|Thus|Hence|Nevertheless|"
    r"Specifically|In particular|In addition|Consequently),"
)


def lint(path: Path) -> int:
    raw = path.read_text(encoding="utf-8")
    clean = re.sub(r"(?m)^\s*%.*$", "", raw)
    clean = re.sub(r"\\begin\{(table|tabular|tabularx|equation|align|figure)\*?\}[\s\S]*?\\end\{\1\*?\}", " ", clean)
    clean = re.sub(r"\\cite[a-z]*\{[^}]*\}", "[CITE]", clean)
    clean = re.sub(r"\\(ref|eqref|label)\{[^}]*\}", "[REF]", clean)
    clean = re.sub(r"\$[^\$]+\$", "[MATH]", clean)
    clean = re.sub(r"\\(textbf|textit|emph|texttt)\{([^}]*)\}", r"\2", clean)

    words = re.findall(r"\b[A-Za-z]+\b", clean)
    avg_wl = sum(len(w) for w in words) / max(1, len(words))

    sents = [
        s.strip()
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\[])", re.sub(r"\s+", " ", clean).strip())
        if len(re.findall(r"\b[A-Za-z0-9]+\b", s)) >= 3
    ]
    lens = [len(re.findall(r"\b[A-Za-z0-9]+\b", s)) for s in sents]
    s_mean = sum(lens) / max(1, len(lens))
    s_std = math.sqrt(sum((x - s_mean) ** 2 for x in lens) / max(1, len(lens)))
    cv = s_std / s_mean if s_mean > 0 else 0.0

    issues = []
    for i, s in enumerate(sents, 1):
        flags = []
        if DASH_RE.search(s):
            flags.append("EM_DASH")
        if m := PART_RE.search(s):
            flags.append(f"PART_TAIL({m.group(1)})")
        if m := BANNED_RE.search(s):
            flags.append(f"BANNED({m.group(1)})")
        if m := ANTITHESIS_RE.search(s):
            flags.append(f"ANTITHESIS({m.group(1)})")
        if flags:
            snip = s[:120] + ("..." if len(s) > 120 else "")
            issues.append(f"  [S{i}] {', '.join(flags)} -> {snip}")

    we_1k = 1000.0 * len(re.findall(r"\b(we|our|us)\b", clean, re.IGNORECASE)) / max(1, len(words))
    passive_pct = 100.0 * sum(1 for s in sents if PASSIVE_RE.search(s)) / max(1, len(sents))
    formal_pct = 100.0 * sum(1 for s in sents if FORMAL_RE.search(s)) / max(1, len(sents))

    passed = (len(issues) == 0) and (avg_wl < 5.40)
    print(f"=== STYLE LINT: {'PASS (GREEN)' if passed else 'NEEDS SURGICAL FIX'} ===")
    print(f"Words={len(words)} | AvgWordLen={avg_wl:.2f} (target <5.35) | SentMean={s_mean:.1f} (target 17-20) | CV={cv:.3f} (target >=0.45)")
    print(f"We/1k={we_1k:.1f} (target 17-25) | Passive={passive_pct:.1f}% (target <14%) | FormalTrans={formal_pct:.1f}% (target <7%)")
    if issues:
        print(f"Offending sentences ({len(issues)}):")
        for line in issues:
            print(line)
    return 0 if passed else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 style_lint.py <draft.tex|draft.txt>")
        sys.exit(2)
    sys.exit(lint(Path(sys.argv[1])))
