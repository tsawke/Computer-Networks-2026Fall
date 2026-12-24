/* Local KaTeX; all dynamic math uses text and attributes, never HTML input. */
function renderCourseMath(root = document) {
  root.querySelectorAll('[data-latex]:not([data-rendered])').forEach(node => {
    try {
      katex.render(node.dataset.latex, node, {
        displayMode: node.dataset.display === 'true',
        throwOnError: true, strict: 'error', trust: false,
        output: 'htmlAndMathml'
      });
      node.dataset.rendered = 'true';
    } catch (error) {
      node.classList.add('math-error');
      console.error('Course formula could not be rendered', node.dataset.latex, error);
    }
  });
}
function setCourseMath(node, expression, display = false) {
  node.replaceChildren();
  const formula = document.createElement('span');
  formula.className = display ? 'math math-display' : 'math';
  formula.dataset.latex = expression;
  formula.dataset.display = String(display);
  formula.textContent = expression;
  node.append(formula);
  renderCourseMath(node);
}
function setCourseTextMath(node, text) {
  node.replaceChildren();
  const pattern = /\\\((.*?)\\\)|\\\[(.*?)\\\]/gs;
  let start = 0;
  for (const match of text.matchAll(pattern)) {
    node.append(document.createTextNode(text.slice(start, match.index)));
    const formula = document.createElement('span');
    formula.className = 'math';
    formula.dataset.latex = match[1] ?? match[2];
    formula.dataset.display = String(match[2] !== undefined);
    formula.textContent = formula.dataset.latex;
    node.append(formula);
    start = match.index + match[0].length;
  }
  node.append(document.createTextNode(text.slice(start)));
  renderCourseMath(node);
}
renderCourseMath();
