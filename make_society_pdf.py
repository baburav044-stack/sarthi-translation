import os
from playwright.sync_api import sync_playwright

with open("society_source.html", "r", encoding="utf-8") as f:
    html = f.read()

css = '<style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}html,body{margin:0!important;padding:0!important;background:#fff!important;color:#000!important;font-family:"Noto Sans Gujarati","Noto Sans Devanagari",sans-serif!important;font-size:10pt!important;line-height:1.16!important;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}p,li,td,th,span{font-size:10pt!important;line-height:1.16!important;color:#000!important;word-wrap:break-word!important}p,li{margin:1px 0!important}ul,ol{margin:1px 0!important;padding-left:14px!important}h1{font-size:13.5pt!important;font-weight:700!important;color:#000!important;border-bottom:1px solid #cbd5e1!important;margin:3px 0 2px!important;padding-bottom:1px!important;line-height:1.18!important}h2{font-size:11.5pt!important;font-weight:700!important;color:#111827!important;margin:3px 0 1px!important;line-height:1.18!important}h3{font-size:10.8pt!important;font-weight:700!important;color:#1e3a8a!important;margin:2px 0 1px!important;line-height:1.16!important}h4,h5,h6{font-size:10.4pt!important;font-weight:700!important;color:#1f2937!important;text-decoration:underline!important;text-underline-offset:2px!important;margin:1px 0!important;line-height:1.16!important}img{max-width:100%!important;height:auto!important;display:block!important;object-fit:contain!important}table{border-collapse:collapse!important;width:100%!important;table-layout:fixed!important;margin:1px 0!important}td,th{padding:1px 3px!important;vertical-align:top!important;word-wrap:break-word!important}.pg-num{position:absolute;bottom:1.5mm;font-size:7pt!important;color:#475569!important;line-height:1!important}</style>'
html = html.replace("</head>", css + "</head>", 1) if "</head>" in html else css + html
with open("society_print.html", "w", encoding="utf-8") as f:
    f.write(html)
js = """async () => {
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  let pages = Array.from(document.querySelectorAll('body > .a4-page, body > .pdf-page, body > .page'));
  if (!pages.length) pages = Array.from(document.body.children).filter(el => ['DIV','SECTION'].includes(el.tagName));
  const junkRe = /(95690\\s*93856|ask@sarrthi\\.com|www\\.sarrthiias\\.com|MAINS\\s*MODULE\\s*\\|\\s*Society)/i;
  pages.forEach((p, idx) => {
    p.querySelectorAll('tr').forEach(tr => { if (!tr.textContent.replace(/[\\s•·|]/g,'') && !tr.querySelector('img')) tr.remove(); });
    p.querySelectorAll('p, div, span, footer, header').forEach(el => {
      if (!el.children.length && !el.querySelector('img') && junkRe.test(el.textContent || '')) el.remove();
    });
    const isOdd = (idx + 1) % 2 === 1;
    const pad = isOdd ? '5mm 5mm 5mm 10mm' : '5mm 10mm 5mm 5mm';
    const brk = idx === pages.length - 1 ? 'auto' : 'always';
    p.style.cssText = 'width:210mm!important;height:296.5mm!important;padding:' + pad + '!important;margin:0!important;overflow:hidden!important;position:relative!important;box-sizing:border-box!important;page-break-after:' + brk + '!important;break-after:' + (brk === 'auto' ? 'auto' : 'page') + '!important;';
    const maxW = p.clientWidth - (isOdd ? 57 : 57);
    const maxH = p.clientHeight - 40;
    const inner = document.createElement('div');
    inner.style.cssText = 'width:100%;transform-origin:top left;';
    while (p.firstChild) inner.appendChild(p.firstChild);
    p.appendChild(inner);
    let z = 1.0;
    while (inner.scrollHeight * z > maxH && z > 0.50) {
      z = +(z - 0.015).toFixed(3);
      inner.style.transform = 'scale(' + z + ')';
      inner.style.width = '100%';
    }
    if (inner.scrollWidth * z > maxW) {
      const zw = +(maxW / inner.scrollWidth).toFixed(3);
      if (zw < z) {
        z = zw;
        inner.style.transform = 'scale(' + z + ')';
      }
    }
    const pn = document.createElement('div');
    pn.className = 'pg-num';
    pn.textContent = String(idx + 1);
    pn.style[isOdd ? 'right' : 'left'] = '5mm';
    p.appendChild(pn);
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
