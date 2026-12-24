const chinese = document.documentElement.lang === 'zh-CN';
document.querySelectorAll('[data-open-solution]').forEach(link => {
  link.addEventListener('click', () => {
    const href = link.getAttribute('href');
    const solution = href?.startsWith('#') ? document.getElementById(decodeURIComponent(href.slice(1))) : null;
    if (solution?.tagName === 'DETAILS') solution.open = true;
  });
});
document.querySelectorAll('.quiz').forEach((form, index) => {
  const key = 'cs305-review:' + location.pathname + ':' + index;
  try {
    const saved = localStorage.getItem(key);
    const input = saved === null ? null : form.querySelector('input[value="' + saved + '"]');
    if (input) input.checked = true;
  } catch (_) {}
  form.addEventListener('submit', event => {
    event.preventDefault();
    const input = form.querySelector('input:checked');
    const message = input ? (input.value === form.dataset.answer ? (chinese ? '回答正确。' : 'Correct. ') : (chinese ? '再想一想。' : 'Try again. ')) + form.dataset.explanation : (chinese ? '请先选择一个答案。' : 'Choose an answer first.');
    setCourseTextMath(form.querySelector('.feedback'), message);
    if (input) { try { localStorage.setItem(key, input.value); } catch (_) {} }
  });
  form.querySelector('.reset-quiz')?.addEventListener('click', () => {
    form.reset();
    form.querySelector('.feedback').replaceChildren();
    try { localStorage.removeItem(key); } catch (_) {}
  });
});
const bits = document.querySelector('#bits'), rate = document.querySelector('#rate');
if (bits && rate) {
  const calculate = () => {
    const length = Number(bits.value), capacity = Number(rate.value), output = document.querySelector('#calc');
    if (length > 0 && capacity > 0 && Number.isFinite(length / capacity)) {
      setCourseMath(output, String.raw`d_{\mathrm{trans}}=\frac{L}{R}=\frac{${length}}{${capacity}\times 10^6}\,\mathrm{s}=${(length / capacity / 1000).toFixed(3)}\,\mathrm{ms}`);
    } else output.textContent = chinese ? '请输入有限的正数。' : 'Enter positive, finite values.';
  };
  bits.addEventListener('input', calculate); rate.addEventListener('input', calculate); calculate();
}
const lost = document.querySelector('#lost');
if (lost) {
  const recover = () => {
    const packet = Number(lost.value);
    const packets = Array.from({length: 6 - packet}, (_, i) => packet + i).join(', ');
    setCourseTextMath(document.querySelector('#recovery'), chinese ? 'GBN 重传分组 ' + packets + '；SR 只重传分组 ' + packet + String.raw`。数据发送总次数：\(N_{\mathrm{GBN}}=${11 - packet}\)，\(N_{\mathrm{SR}}=6\)。` : 'GBN retransmits packets ' + packets + '; SR retransmits packet ' + packet + String.raw`. Total data transmissions: \(N_{\mathrm{GBN}}=${11 - packet}\), \(N_{\mathrm{SR}}=6\).`);
  };
  lost.addEventListener('change', recover); recover();
}
const objects = document.querySelector('#objects'), connections = document.querySelector('#connections');
if (objects && connections) {
  const calculateHttp = () => {
    const n = Number(objects.value), c = Number(connections.value), output = document.querySelector('#httpcalc');
    if (Number.isInteger(n) && n >= 0 && Number.isInteger(c) && c > 0) {
      const groups = Math.ceil(n / c);
      setCourseTextMath(output, chinese ? String.raw`DNS 解析完成后，设服务器往返时间为 \(R\)：\(T=2R+2\lceil n/c\rceil R=${2 + 2 * groups}R\)。基础对象耗时 \(2R\)，随后分 ${groups} 组下载，每组耗时 \(2R\)。` : String.raw`After DNS, with server round-trip time \(R\): \(T=2R+2\lceil n/c\rceil R=${2 + 2 * groups}R\). The base object takes \(2R\), then ${groups} groups each take \(2R\).`);
    } else output.textContent = chinese ? '对象数请输入非负整数，并行连接数请输入正整数。' : 'Enter nonnegative objects and a positive integer connection count.';
  };
  objects.addEventListener('input', calculateHttp); connections.addEventListener('input', calculateHttp); calculateHttp();
}
const anchorLinks = [...document.querySelectorAll('.side nav a[href^="#"]')];
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) anchorLinks.forEach(link => {
        const active = link.getAttribute('href') === '#' + entry.target.id;
        link.classList.toggle('active', active);
        if (active) link.setAttribute('aria-current', 'location'); else link.removeAttribute('aria-current');
      });
    });
  }, {rootMargin: '-15% 0px -70% 0px'});
  anchorLinks.map(link => document.querySelector(link.getAttribute('href'))).filter(Boolean).forEach(section => observer.observe(section));
}
