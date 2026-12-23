"""Rebuild the exact Quran texts that were scanned and check them against matched_translations.csv.

python rebuild_texts.py            downloads five files from tanzil.net, writes texts/<verses>_<translation>.txt
Each text is the listed verses, one per line, without verse numbers. Paste one file at a time into GPTZero.
"""
import csv, hashlib, re, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "texts"
OUT.mkdir(exist_ok=True)
rows = list(csv.DictReader(open(HERE / "matched_translations.csv", encoding="utf-8")))
books, bad = {}, 0
for r in rows:
    t = r["tanzil_file"]
    if t not in books:
        req = urllib.request.Request(f"https://tanzil.net/trans/{t}", headers={"User-Agent": "Mozilla/5.0"})
        raw = urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig")
        # The Hilali-Khan file has a stray line-break character (U+0085) in 3:21. Our script cut the verse there, so the
        # scanned text lacks its last six words. The same cut is made here to reproduce exactly what was scanned.
        books[t] = {(int(m[1]), int(m[2])): m[3].strip() for m in re.finditer(r"^(\d+)\|(\d+)\|([^\r\n\x85]*)", raw, re.M)}
    s, a, b = map(int, re.match(r"(\d+):(\d+)-(\d+)$", r["verses"]).groups())
    text = "\n".join(books[t][s, v] for v in range(a, b + 1)).strip()
    ok = hashlib.sha1(text.encode("utf-8")).hexdigest() == r["text_sha1"]
    bad += not ok
    (OUT / f"{s}_{a}-{b}_{t}.txt").write_text(text, encoding="utf-8", newline="\n")
    if not ok:
        print("differs from the scanned text:", r["verses"], t)
print(f"{len(rows)} texts written, {len(rows) - bad} identical to the scanned ones")
