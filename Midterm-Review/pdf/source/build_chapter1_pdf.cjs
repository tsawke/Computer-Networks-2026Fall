/* Export a print edition of the existing web chapter without changing the site. */
const fs = require('fs');
const path = require('path');
const {pathToFileURL} = require('url');
const {chromium} = require('playwright');
const sourceDir = __dirname;
const review = path.resolve(sourceDir, '../..');
const interactive = path.join(review, 'interactive');
const outputDir = path.resolve(sourceDir, '..');
const output = path.join(outputDir, 'Chapter1-Web-Preview.zh-CN.pdf');

(async () => {
  const browser = await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless:true});
  try {
    const page = await browser.newPage({viewport:{width:1280,height:1000}});
    const errors = [];
    page.on('pageerror', e => errors.push(String(e)));
    await page.goto(pathToFileURL(path.join(interactive, 'introduction.zh-CN.html')).href, {waitUntil:'networkidle'});
    await page.evaluate(async () => {
      await document.fonts.ready;
      const base = document.createElement('base');
      base.href = location.href;
      document.head.prepend(base);
      document.querySelectorAll('img').forEach(img => img.loading = 'eager');
      await Promise.all([...document.images].map(img => img.decode().catch(() => {})));
    });
    await page.addStyleTag({content:fs.readFileSync(path.join(sourceDir, 'chapter1-print.css'), 'utf8')});
    const report = await page.evaluate(() => {
      const chapter = document.querySelector('.wrap');
      const sections = [...chapter.querySelectorAll(':scope > section')];
      const contents = document.createElement('div');
      contents.className = 'print-contents';
      contents.innerHTML = '<h2>本章内容</h2>' + sections.map((section,index) => `<a href="#${section.id}">${index+1}. ${section.querySelector('h2').textContent}</a>`).join('');
      const label = document.createElement('div');
      label.className = 'print-label';
      label.textContent = 'CS305 · 计算机网络 · Chapter 1';
      document.querySelector('.hero').prepend(label);
      document.querySelector('.hero h1').innerHTML = 'Chapter 1 · 绪论<br><span>计算机网络复习</span>';
      const intro = document.createElement('p');
      intro.className = 'print-intro';
      intro.textContent = '网页内容的 A4 阅读样稿 · 2026-10-31。保留正文图示与公式；交互采用默认参数示例，自测答案集中在文末。课件引用采用 PDF 物理页码，原图保留资料原文。';
      document.querySelector('.hero').after(intro, contents);
      const glossaryDetails = [...document.querySelectorAll('details.source')].find(d => d.querySelector('summary')?.textContent === '关键术语');
      const glossarySection = document.createElement('section'); glossarySection.id = 'print-glossary';
      glossarySection.innerHTML = '<div class="section-head"><span class="num">附</span><h2>关键术语</h2></div>';
      const terms = document.createElement('div'); terms.className = 'print-glossary-list';
      if(glossaryDetails) {
        glossaryDetails.querySelector('p').textContent.split(/[;；]\s*/).filter(Boolean).forEach(text => { const p = document.createElement('p'); p.textContent = text; terms.append(p); });
        glossaryDetails.remove();
      }
      glossarySection.append(terms);
      contents.innerHTML += '<a href="#print-glossary">附录：关键术语</a><a href="#self-check-answers">自测答案与解析</a>';
      // Source disclosures become concise references; the inline lecture figures remain.
      document.querySelectorAll('details.source').forEach(details => {
        const summary = details.querySelector('summary').textContent;
        const citation = details.querySelector('p')?.textContent || '';
        const box = document.createElement('div');
        box.className = 'source source-citation';
        const link = document.createElement('a');
        link.href = 'https://tsawke.com/cn-review/introduction.zh-CN.html';
        link.textContent = summary + (citation ? ' · ' + citation.replace(/点击[^。]*。?/g, '').replace(/Tap[^.]*\./g, '') : '');
        box.append(link);
        details.replaceWith(box);
      });
      const answerSection = document.createElement('section');
      answerSection.id = 'self-check-answers';
      answerSection.innerHTML = '<div class="section-head"><span class="num">答</span><h2>自测答案与解析</h2></div>';
      const answerBody = document.createElement('div'); answerBody.className = 'section-body';
      const quizCount = document.querySelectorAll('form.quiz').length;
      document.querySelectorAll('form.quiz').forEach((form,index) => {
        const options = [...form.querySelectorAll('label')];
        const answer = Number(form.dataset.answer);
        const box = document.createElement('div'); box.className = 'quiz';
        box.innerHTML = `<h3>自测 ${index+1}</h3>` + form.querySelector('p').outerHTML;
        const list = document.createElement('ol'); list.className = 'print-options'; list.type = 'A';
        options.forEach(option => {
          const li = document.createElement('li'); li.innerHTML = option.innerHTML;
          li.querySelectorAll('input').forEach(input => input.remove()); list.append(li);
        });
        const target = document.createElement('a'); target.href = '#self-check-answers'; target.textContent = '答案见文末';
        box.append(list,target); form.replaceWith(box);
        const solution = document.createElement('div'); solution.className = 'print-answer';
        solution.innerHTML = `<h3>自测 ${index+1} · 答案 ${String.fromCharCode(65+answer)}</h3>`;
        const explanation = document.createElement('p'); solution.append(explanation);
        setCourseTextMath(explanation, form.dataset.explanation);
        answerBody.append(solution);
      });
      answerSection.append(answerBody); chapter.append(glossarySection, answerSection);
      document.querySelectorAll('.interactive').forEach(box => {
        const result = box.querySelector('#calc');
        box.querySelectorAll('label').forEach(label => label.remove());
        const params = document.createElement('p'); params.className = 'print-example';
        setCourseTextMath(params, String.raw`默认参数示例：分组长度 \(L=12{,}000\,\mathrm{bit}\)，链路速率 \(R=2\,\mathrm{Mbit/s}\)。`);
        box.insertBefore(params,result);
      });
      document.querySelectorAll('details:not(.source)').forEach(d => d.open = true);
      document.querySelectorAll('button,input,select,.feedback').forEach(e => e.remove());
      document.querySelectorAll('figure a').forEach(a => {
        const name = a.getAttribute('href');
        if(name?.startsWith('assets/')) a.href = 'https://tsawke.com/cn-review/' + name;
      });
      renderCourseMath();
      return {sections:sections.map(s=>s.querySelector('h2').textContent), quizzes:quizCount, images:[...document.images].filter(i=>i.isConnected).length, math:document.querySelectorAll('[data-latex]').length, mathErrors:document.querySelectorAll('.math-error').length};
    });
    await page.emulateMedia({media:'print'});
    await page.evaluate(async () => {
      await document.fonts.ready;
      document.querySelectorAll('.math-display').forEach(node => {
        const content = node.querySelector('.katex');
        if(content && content.getBoundingClientRect().width > node.clientWidth) {
          const ratio = node.clientWidth / content.getBoundingClientRect().width;
          node.style.fontSize = Math.max(11,parseFloat(getComputedStyle(node).fontSize)*ratio*.96) + 'px';
        }
      });
    });
    if(report.mathErrors || errors.length) throw new Error(JSON.stringify({report,errors}));
    fs.writeFileSync(path.join(sourceDir,'chapter1.zh-CN.print.html'), await page.content());
    await page.pdf({path:output, format:'A4', printBackground:true, preferCSSPageSize:true, displayHeaderFooter:true, headerTemplate:'<span></span>', footerTemplate:'<div style="width:100%;font-family:Arial,sans-serif;font-size:8px;color:#526a5d;margin:0 18mm;display:flex;justify-content:space-between"><span>CS305 · Chapter 1 · Web review</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'});
    fs.writeFileSync(path.join(sourceDir,'chapter1-export-report.json'),JSON.stringify({...report,output},null,2));
    console.log(JSON.stringify({...report,output}));
  } finally { await browser.close(); }
})().catch(error=>{console.error(error);process.exit(1)});
