const { chromium } = require('playwright');
(async () => {
  const [,, inp, out, footer] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + inp); 
  await p.pdf({ path: out, format: 'A4', preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: `<div style="font-family:'Liberation Sans';font-size:7px;color:#343434;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>${footer}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>` });
  await b.close();
})();
