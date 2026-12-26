import os
from playwright.sync_api import sync_playwright

with open("society_source.html", "r", encoding="utf-8") as f:
    html = f.read()

css = '<style>@page{size:A4 portrait;margin:10mm 15mm}*{box-sizing:border-box}html,body{margin:0!important;padding:0!important;background:#fff!important;font-family:"Noto Sans Gujarati","Noto Sans Devanagari",sans-serif!important;font-size:10pt!important;line-height:1.35!important;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}p,li,td,th,span{font-size:10pt!important;line-height:1.35!important}img{max-width:100%!important;height:auto!important}table{border-collapse:collapse!important;width:100%!important}.a4-page,.pdf-page{page-break-after:always!important;break-after:page!important;overflow:visible!important;height:auto!important;min-height:0!important}</style>'
html = html.replace("</head>", css + "</head>", 1) if "</head>" in html else css + html
with open("society_print.html", "w", encoding="utf-8") as f:
    f.write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 794, "height": 1123})
    p.goto("file://" + os.path.abspath("society_print.html"), wait_until="networkidle", timeout=120000)
    p.wait_for_timeout(2000)
    p.pdf(path="Sarrthi_Society_10pt_15mm.pdf", format="A4", margin={"top":"10mm","right":"15mm","bottom":"10mm","left":"15mm"}, print_background=True)
    b.close()
print("FIXED PDF READY")
