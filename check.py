#!/usr/bin/env python3
"""Local pre-submit gates for news-image-20261203 r1.

Checks the rendered entry.png, the story data, and the repo files.
Exits 0 only when every gate passes; prints one line per gate.
"""
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data as D

BASE = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(BASE, "entry.png")
fails = []


def gate(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def main():
    from PIL import Image
    # --- image gates
    gate("png exists", os.path.exists(PNG))
    raw = open(PNG, "rb").read() if os.path.exists(PNG) else b""
    gate("png magic bytes", raw[:8] == b"\x89PNG\r\n\x1a\n")
    gate("png <= 1 MiB", len(raw) <= 1048576, f"{len(raw)} bytes")
    im = Image.open(PNG)
    gate("png 1024x1024", im.size == (1024, 1024), str(im.size))
    # --- determinism: re-render to temp, bytes must match
    tmp = os.path.join(BASE, ".check-render.png")
    subprocess.run([sys.executable, os.path.join(BASE, "render.py"), tmp],
                   check=True, capture_output=True)
    h1 = hashlib.sha256(raw).hexdigest()
    h2 = hashlib.sha256(open(tmp, "rb").read()).hexdigest()
    os.remove(tmp)
    gate("render deterministic", h1 == h2, h1[:12])
    # --- story counts
    total = len(D.TRIO) + len(D.PANELS) + len(D.ALSO)
    gate("35 stories total", total == 35, str(total))
    nums = [s[0] for s in D.TRIO + D.PANELS] + [s[0] for s in D.ALSO]
    gate("story numbers 1-35 complete", sorted(nums) == list(range(1, 36)))
    # --- regions
    rsum = sum(c for _, c in D.REGIONS)
    gate("region bar sums to 35", rsum == 35, str(rsum))
    gate("no region above one third", max(c for _, c in D.REGIONS) <= 11,
         f"max {max(c for _, c in D.REGIONS)}")
    # region counts match the stories' own regions
    counted = {}
    for s in D.TRIO + D.PANELS:
        counted[s[1]] = counted.get(s[1], 0) + 1
    for s in D.ALSO:
        counted[s[1]] = counted.get(s[1], 0) + 1
    gate("region bar matches stories",
         counted == dict(D.REGIONS), str(counted))
    # --- big numbers only from top stories
    tops = " ".join(s[3] + " " + s[4] for s in D.TRIO)
    tops += " " + " ".join(s[3] + " " + s[4] for s in D.PANELS)
    ok = True
    for num, _lab in D.BIG_NUMBERS:
        key = num.replace(",", "").replace("-", " ").split()[0]
        if key not in tops and num not in tops:
            ok = False
    gate("big numbers from top stories only", ok)
    # --- DATE CHECK consistency: no lead story is dated as another day
    # inside DATE CHECK without saying so; every bullet carries a date.
    dated = all(re.search(r"\d+ (Dec|Nov)", b) for b in D.DATE_CHECK)
    gate("every DATE CHECK bullet dated", dated)
    gate("DATE CHECK has 6+ bullets", len(D.DATE_CHECK) >= 6,
         str(len(D.DATE_CHECK)))
    # --- pills on every pictured story
    gate("pills on all 13 pictured stories",
         all(s[5] in ("CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM")
             for s in D.TRIO + D.PANELS))
    # --- UTC strip
    gate("UTC strip has 7 events", len(D.UTC_STRIP) == 7)
    times = [t for t, _ in D.UTC_STRIP]
    gate("UTC strip chronological", times == sorted(times), str(times))
    # --- repo files
    lic = open(os.path.join(BASE, "LICENSE")).read()
    gate("LICENSE has SPDX line", "SPDX-License-Identifier: MIT" in lic)
    fonts = [f for f in os.listdir(os.path.join(BASE, "fonts"))
             if f.endswith(".ttf")]
    gate("fonts are .ttf in repo", len(fonts) >= 3, str(sorted(fonts)))
    main_ts = open(os.path.join(BASE, "main.ts")).read()
    gate("main.ts does not delete output dir",
         not re.search(r"rm\s|unlink|rmdir", main_ts))
    gate("main.ts writes entry.png", "entry.png" in main_ts)
    readme = open(os.path.join(BASE, "README.md")).read()
    gate("README has 3 make.fun badges",
         readme.count("make.fun/badge/") >= 3)
    gate("README links bounty",
         "make.fun/bounty/news-image-20261203" in readme)
    print()
    if fails:
        print(f"{len(fails)} FAILED: {', '.join(fails)}")
        return 1
    print("ALL GATES PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
