#!/usr/bin/env python3
"""anda-office/app.html + office_map.png  ->  anda-office/index.html & downloads/anda_office.html"""
import base64, io, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
WS = ROOT.parent

src_png = ROOT / "office_map.png"
src_html = ROOT / "app.html"

# JPEG for a small single-file payload (illustration with soft gradients -> q92 is visually lossless)
im = Image.open(src_png).convert("RGB")
buf = io.BytesIO()
im.save(buf, "JPEG", quality=92, optimize=True, progressive=True)
jpg = buf.getvalue()
(ROOT / "office_map.jpg").write_bytes(jpg)

b64 = base64.b64encode(jpg).decode("ascii")
data_uri = "data:image/jpeg;base64," + b64

html = src_html.read_text(encoding="utf-8")
if "{{IMG}}" not in html:
    raise SystemExit("placeholder {{IMG}} not found")
html = html.replace("{{IMG}}", data_uri)

out_site = ROOT / "index.html"
out_single = WS / "downloads" / "anda_office.html"
out_site.write_text(html, encoding="utf-8")
out_single.write_text(html, encoding="utf-8")

print("jpeg bytes:", len(jpg))
print("html bytes:", len(html.encode("utf-8")))
print("site:", out_site)
print("single:", out_single)
