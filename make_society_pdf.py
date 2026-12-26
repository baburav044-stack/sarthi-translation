import os
from playwright.sync_api import sync_playwright

with open("society_source.html", "r", encoding="utf-8") as f:
    html = f.read()

css = '<style>@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}html,body{margin:0!important;padding:0!important;background:#fff!important;color:#000!important;font-size:10pt!important;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}p,li,td,th,span{font-size:10pt!important}h1{font-size:13.5pt!important;font-weight:700!important;color:#000!important}h2{font-size:11.5pt!important;font-weight:700!important;color:#111827!important}h3{font-size:10.8pt!important;font-weight:700!important;color:#1e3a8a!important}h4,h5,h6{font-size:10.4pt!important;font-weight:700!important;color:#1f2937!important;text-decoration:underline!important}img{max-width:100%!important;height:auto!important}.pg-num{position:absolute;bottom:1.5mm;font-size:7pt!important;color:#475569!important}</style>'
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
    p.style.cssText = 'width:210mm!important;height:295mm!important;max-height:295mm!important;padding:' + pad + '!important;margin:0!important;overflow:hidden!important;position:relative!important;box-sizing:border-box!important;page-break-inside:avoid!important;break-inside:avoid!important;page-break-after:' + brk + '!important;break-after:' + (brk === 'auto' ? 'auto' : 'page') + '!important;';
    const cs = getComputedStyle(p);
    const maxW = p.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const maxH = p.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom) - 10;
    const inner = document.createElement('div');
    inner.style.cssText = 'width:100%;transform-origin:top left;';
    while (p.firstChild) inner.appendChild(p.firstChild);
    p.appendChild(inner);
    let z = 1.0;
    const cw = inner.scrollWidth;
    const ch = inner.scrollHeight;
    if (cw > maxW) z = Math.min(z, maxW / cw);
    if (ch > maxH) z = Math.min(z, maxH / ch);
    z = Math.max(0.45, +z.toFixed(3));
    if (z < 1.0) { inner.style.width = (100 / z).toFixed(2) + '%'; inner.style.transform = 'scale(' + z + ')'; }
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
    p.wait_for_timeout(2000)
    count = p.evaluate(js)
    p.pdf(path="Sarrthi_Society_10pt_15mm.pdf", width="210mm", height="297mm", margin={"top":"0mm","right":"0mm","bottom":"0mm","left":"0mm"}, print_background=True, prefer_css_page_size=True)
    b.close()
print("EXACT PAGES:", count)
