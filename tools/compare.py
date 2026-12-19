"""Compare rebuilt figures and paper text in OUT with the committed ones in paper/.
Usage: python3 tools/compare.py paper build-output"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageChops

paper, out = Path(sys.argv[1]), Path(sys.argv[2])
ok = True
for f in sorted((out / "figures").glob("*.png")):
    a = Image.open(paper / "figures" / f.name).convert("RGB")
    b = Image.open(f).convert("RGB")
    if a.size != b.size:
        print(f"DIFFERENT SIZE  {f.name}: {a.size} vs {b.size}"); ok = False; continue
    diff = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 40 else 0)
    n = sum(diff.histogram()[255:])
    share = 100 * n / (a.width * a.height)
    print(f"{'same' if n == 0 else 'DIFFERS'}  {f.name}: {n} pixels differ ({share:.3f}%)")
    ok &= n == 0
name = "Lilliputian_Compact_R14.pdf"
txt = [subprocess.run(["pdftotext", "-layout", str(p / name), "-"], capture_output=True, text=True).stdout
       for p in (paper, out)]
same = txt[0] == txt[1]
print(f"{'same' if same else 'DIFFERS'}  {name}: text {'identical' if same else 'differs'}")
ok &= same
print("VERIFY PASSED" if ok else "VERIFY FOUND DIFFERENCES")
sys.exit(0 if ok else 1)
