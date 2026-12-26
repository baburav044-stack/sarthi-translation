import os
from playwright.sync_api import sync_playwright

with open("society_source.html", "r", encoding="utf-8") as f:
    html = f.read()

css = '<style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}html,body{margin:0!important;padding:0!important;background:#fff!important;font-family:"Noto Sans Gujarati","Noto Sans Devanagari",sans-serif!important;font-size:10pt!important;line-height:1.28!important;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}p,li,td,th,span{font-size:10pt!important;line-height:1.28!important}img{max-width:100%!important;height:auto!important;max-height:135mm!important;object-fit:contain!important}table{border-collapse:collapse!important;width:100%!important;margin:2px 0!important}td,th{padding:2px 4px!important}</style>'
html = html.replace("</head>", css + "</head>", 1) if "</head>" in html else css + html
with open("society_print.html", "w", encoding="utf-8") as f:
    f.write(html)
js = """async () => {
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  let pages = Array.from(document.querySelectorAll('body > .a4-page, body > .pdf-page, body > .page'));
  if (!pages.length) pages = Array.from(document.body.children).filter(el => ['DIV','SECTION'].includes(el.tagName));
  pages.forEach((p, idx) => {
    p.style.cssText = 'width:210mm!important;height:296mm!important;padding:6mm 15mm!important;margin:0!important;overflow:hidden!important;position:relative!important;box-sizing:border-box!important;page-break-after:' + (idx === pages.length - 1 ? 'auto' : 'always') + '!important;break-after:' + (idx === pages.length - 1 ? 'auto' : 'page') + '!important;';
    const cs = getComputedStyle(p);
    const maxH = p.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom) - 2;
    const inner = document.createElement('div');
    inner.style.width = '100%';
    while (p.firstChild) inner.appendChild(p.firstChild);
    p.appendChild(inner);
    let z = 1.0;
    while (inner.getBoundingClientRect().height > maxH && z > 0.45) {
      z = +(z - 0.02).toFixed(2);
      inner.style.zoom = String(z);
      inner.style.width = (100 / z).toFixed(2) + '%';
    }
  });
  return pages.length;
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 794, "height": 1123})
    p.goto("file://" + os.path.abspath("society_print.html"), wait_until="load", timeout=120000)
    p.wait_for_timeout(1500)
    count = p.evaluate(js)
    p.pdf(path="Sarrthi_Society_10pt_15mm.pdf", width="210mm", height="297mm", margin={"top":"0mm","right":"0mm","bottom":"0mm","left":"0mm"}, print_background=True, prefer_css_page_size=True)
    b.close()
print("EXACT PAGES:", count)
js = """async () => {
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  let pages = Array.from(document.querySelectorAll('body > .a4-page, body > .pdf-page, body > .page'));
  if (!pages.length) pages = Array.from(document.body.children).filter(el => ['DIV','SECTION'].includes(el.tagName));
  pages.forEach((p, idx) => {
    p.style.cssText = 'width:210mm!important;height:296mm!important;padding:6mm 15mm!important;margin:0!important;overflow:hidden!important;position:relative!important;box-sizing:border-box!important;page-break-after:' + (idx === pages.length - 1 ? 'auto' : 'always') + '!important;break-after:' + (idx === pages.length - 1 ? 'auto' : 'page') + '!important;';
    const cs = getComputedStyle(p);
    const maxH = p.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom) - 2;
    const inner = document.createElement('div');
    inner.style.width = '100%';
    while (p.firstChild) inner.appendChild(p.firstChild);
    p.appendChild(inner);
    let z = 1.0;
    while (inner.getBoundingClientRect().height > maxH && z > 0.45) {
      z = +(z - 0.02).toFixed(2);
      inner.style.zoom = String(z);
      inner.style.width = (100 / z).toFixed(2) + '%';
    }
  });
  return pages.length;
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 794, "height": 1123})
    p.goto("file://" + os.path.abspath("society_print.html"), wait_until="load", timeout=120000)
    p.wait_for_timeout(1500)
    count = p.evaluate(js)
    p.pdf(path="Sarrthi_Society_10pt_15mm.pdf", width="210mm", height="297mm", margin={"top":"0mm","right":"0mm","bottom":"0mm","left":"0mm"}, print_background=True, prefer_css_page_size=True)
    b.close()
print("EXACT PAGES:", count)
