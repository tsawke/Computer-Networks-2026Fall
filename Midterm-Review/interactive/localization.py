"""Deterministic English/Chinese rendering; math, source images and IDs are shared."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import json
import re

PAGES = ('index', 'introduction', 'application', 'transport')
ATTRS = {'alt', 'aria-label', 'data-explanation', 'title'}

def english_only(text):
    def parenthetical(match):
        value = match.group(1)
        if re.search(r'[\u3400-\u9fff]', value):
            head = re.split('[，,]', value, maxsplit=1)[0]
            return '(' + head + ')' if head and not re.search(r'[\u3400-\u9fff]', head) else ''
        return match.group(0)
    text = re.sub(r'\(([^()]*)\)', parenthetical, text)
    text = re.sub(r'（[^）]*[\u3400-\u9fff][^）]*）', '', text)
    return text.replace('Key terminology · English and Chinese', 'Key terminology').replace('；', '; ').replace('，', ', ')

class Localizer(HTMLParser):
    def __init__(self, mapping=None, chinese=False):
        super().__init__(convert_charrefs=True)
        self.mapping = mapping
        self.chinese = chinese
        self.stack = []
        self.output = []
        self.strings = {}
        self.missing = set()
    def translate(self, text, context):
        key = text.strip()
        if not key or not re.search('[A-Za-z]', key):
            return text
        self.strings.setdefault(key, context)
        if self.mapping is None:
            return text
        if key not in self.mapping:
            self.missing.add(key)
            return text
        return text[:len(text)-len(text.lstrip())] + self.mapping[key] + text[len(text.rstrip()):]
    def handle_decl(self, decl):
        self.output.append('<!' + decl + '>')
    def handle_comment(self, comment):
        self.output.append('<!--' + comment + '-->')
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        skip = tag in ('script', 'style', 'pre', 'code') or 'data-latex' in values or bool(self.stack and self.stack[-1][1])
        translated = []
        for key, value in attrs:
            if value is not None:
                if key in ATTRS:
                    value = self.translate(value, tag + ' @' + key)
                if self.chinese and key == 'href':
                    value = re.sub(r'^(index|introduction|application|transport)\.html(?=$|#|\?)', r'\1.zh-CN.html', value)
                if self.chinese and tag == 'html' and key == 'lang':
                    value = 'zh-CN'
            translated.append(key if value is None else key + '="' + escape(value, quote=True) + '"')
        self.output.append('<' + tag + (' ' + ' '.join(translated) if translated else '') + '>')
        if tag not in ('area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'):
            self.stack.append((tag, skip))
    def handle_endtag(self, tag):
        self.output.append('</' + tag + '>')
        for index in range(len(self.stack)-1, -1, -1):
            if self.stack[index][0] == tag:
                self.stack = self.stack[:index]
                break
    def handle_data(self, data):
        skip = self.stack and self.stack[-1][1]
        if skip:
            self.output.append(data if self.stack[-1][0] in ('script', 'style') else escape(data))
        else:
            context = '/'.join(tag for tag, _ in self.stack[-4:])
            self.output.append(escape(self.translate(data, context)))

def language_links(html, page, chinese):
    target = page + ('.html' if chinese else '.zh-CN.html')
    label = 'English' if chinese else 'Chinese'
    current = '中文' if chinese else 'English'
    switch = f'<nav class="language-switch" aria-label="{"语言" if chinese else "Language"}"><span aria-current="page">{current}</span><a href="{target}" lang="{"en" if chinese else "zh-CN"}">{label}</a></nav>'
    if page == 'index':
        return html.replace('</header>', switch + '</header>', 1)
    html = html.replace('</div><div class="hero-content">', switch + '</div><div class="hero-content">', 1)
    return html

def finalize(root, extract=False):
    root = Path(root)
    data_dir = root / 'i18n'
    data_dir.mkdir(exist_ok=True)
    for page in PAGES:
        path = root / (page + '.html')
        original = english_only(path.read_text(encoding='utf-8'))
        if re.search(r'[\u3400-\u9fff]', original):
            raise ValueError('Chinese text remains in English page: ' + page)
        parser = Localizer()
        parser.feed(original)
        (data_dir / (page + '.strings.json')).write_text(json.dumps([{'text': text, 'context': context} for text, context in parser.strings.items()], ensure_ascii=False, indent=2), encoding='utf-8')
        path.write_text(language_links(original, page, False), encoding='utf-8')
        if extract:
            continue
        mapping_file = data_dir / (page + '.zh-CN.json')
        mapping = json.loads(mapping_file.read_text(encoding='utf-8'))
        parser = Localizer(mapping, True)
        parser.feed(original)
        if parser.missing:
            raise ValueError(page + ' missing translations: ' + repr(sorted(parser.missing)))
        chinese = language_links(''.join(parser.output), page, True)
        (root / (page + '.zh-CN.html')).write_text(chinese, encoding='utf-8')
