import os
from playwright.sync_api import sync_playwright

with open("society_source.html", "r", encoding="utf-8") as f:
    html = f.read()

css = '<style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}html,body{margin:0!important;padding:0!important;background:#fff!important;font-family:"Noto Sans Gujarati",sans-serif!important;font-size:10pt!important;line-height:1.32!important;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}p,li,td,th,div,span{font-size:10pt!important;line-height:1.32!important}.a4-page,.page,.pdf-page,[class*="page"]{width:210mm!important;height:295mm!important;padding:10mm 15mm!important;margin:0!important;overflow:hidden!important;break-inside:avoid!important;page-break-after:always!important;break-after:page!important}.a4-page:last-child,.page:last-child{break-after:auto!important;page-break-after:auto!important}img{max-width:100%!important;height:auto!important}table{border-collapse:collapse!important;width:100%!important;margin:4px 0!important}</style>'
js = '<script>async function fitAll(){if(document.fonts&&document.fonts.ready)await document.fonts.ready;document.querySelectorAll(".a4-page,.page,.pdf-page").forEach(p=>{const c=p.querySelector(".page-content")||p.firstElementChild||p;const cs=getComputedStyle(p);const maxH=p.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)-4;let z=1;while(c.getBoundingClientRect().height>maxH&&z>0.35){z=+(z-0.02).toFixed(2);c.style.zoom=String(z);}});}</script>'
html = html.replace("</head>", css + js + "</head>", 1) if "</head>" in html else css + js + html
with open("society_print.html", "w", encoding="utf-8") as f:
    f.write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 794, "height": 1123})
    p.goto("file://" + os.path.abspath("society_print.html"), wait_until="load", timeout=120000)
    p.evaluate("fitAll()")
    p.pdf(path="Sarrthi_Society_10pt_15mm.pdf", width="210mm", height="297mm", margin={"top":"0mm","right":"0mm","bottom":"0mm","left":"0mm"}, print_background=True, prefer_css_page_size=True)
    b.close()
print("PDF ready")
