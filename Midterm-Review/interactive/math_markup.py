"""Explicit, escaped LaTeX markup shared by all course chapter builders."""
from html import escape, unescape
import re


def tex(expression, display=False):
    expression = str(expression)
    kind = 'math math-display' if display else 'math'
    return f'<span class="{kind}" data-latex="{escape(expression, quote=True)}" data-display="{str(display).lower()}">{escape(expression)}</span>'


def mathify(html):
    """Convert explicit LaTeX delimiters in already escaped HTML text."""
    return re.sub(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', lambda m: tex(unescape(m.group(1) if m.group(1) is not None else m.group(2)), m.group(2) is not None), html, flags=re.S)
