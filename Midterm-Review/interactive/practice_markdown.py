"""Keep the bilingual Markdown exercise documents synchronized with web content."""
from html.parser import HTMLParser
from html import unescape
from pathlib import Path
import re

class Markdown(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.math_depth = 0
        self.lists = []
        self.row = 0
        self.cells = 0
        self.header = False
        self.in_pre = False
    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if self.math_depth:
            self.math_depth += 1
            return
        if 'data-latex' in attrs:
            display = attrs.get('data-display') == 'true'
            expr = attrs['data-latex']
            self.parts.append('\n\n$$\n' + expr + '\n$$\n\n' if display else '$' + expr + '$')
            self.math_depth = 1
        elif tag in ('p', 'div'): self.parts.append('\n\n')
        elif tag in ('h3', 'h4'): self.parts.append('\n\n#### ')
        elif tag in ('strong', 'b'): self.parts.append('**')
        elif tag == 'em': self.parts.append('*')
        elif tag == 'code':
            if not self.in_pre: self.parts.append('`')
        elif tag == 'pre': self.in_pre = True; self.parts.append('\n\n```text\n')
        elif tag in ('ol', 'ul'): self.lists.append([tag, 0]); self.parts.append('\n\n')
        elif tag == 'li':
            self.lists[-1][1] += 1
            self.parts.append('\n' + (str(self.lists[-1][1]) + '. ' if self.lists[-1][0] == 'ol' else '- '))
        elif tag == 'br': self.parts.append(' ')
        elif tag == 'table': self.row = 0; self.parts.append('\n\n')
        elif tag == 'tr': self.parts.append('\n|'); self.cells = 0; self.header = False
        elif tag in ('th', 'td'): self.parts.append(' '); self.cells += 1; self.header |= tag == 'th'
    def handle_endtag(self, tag):
        if self.math_depth:
            self.math_depth -= 1
            return
        if tag in ('p', 'div', 'h3', 'h4', 'table'): self.parts.append('\n\n')
        elif tag in ('strong', 'b'): self.parts.append('**')
        elif tag == 'em': self.parts.append('*')
        elif tag == 'code':
            if not self.in_pre: self.parts.append('`')
        elif tag == 'pre': self.in_pre = False; self.parts.append('\n```\n\n')
        elif tag in ('ol', 'ul'): self.lists.pop(); self.parts.append('\n\n')
        elif tag in ('td', 'th'): self.parts.append(' |')
        elif tag == 'tr':
            if self.header: self.parts.append('\n|' + ' --- |' * self.cells)
            self.row += 1
    def handle_data(self, data):
        if not self.math_depth: self.parts.append(data)

def md(html):
    parser = Markdown()
    parser.feed(html)
    return re.sub(r'\n[ \t]*\n+', '\n\n', ''.join(parser.parts)).strip()

def write(review, mode, lang, items, extras=()):
    zh = lang == 'zh-CN'
    def tr(en, cn): return cn if zh else en
    title = tr('Complete Practice', '完整版练习') if mode == 'complete' else tr('Compact Practice', '精简版练习')
    parts = ['# ' + title, tr('Coverage ends at section 3.4, Principles of Reliable Data Transfer. Questions and solutions are separated below; original question images preserve the assignment wording. Additional conditions are stated explicitly.', '范围截止并包含 3.4 可靠数据传输原理。下方将题目和解答分开组织；准确题干可核对原始作业截图，额外条件另行注明。'), '## ' + tr('Questions', '题目')]
    for item in items:
        title = item['title'].split('—', 1)[-1].strip()
        label = tr(f'Assignment {item["assignment"]} Q{item["number"]}', f'作业 {item["assignment"]} 第 {item["number"]} 题')
        topics = item['topics']
        if isinstance(topics, (list, tuple)): topics = ' · '.join(topics)
        parts += ['### ' + label + ' — ' + title, tr('Topics: ', '考点：') + topics, tr('Source: ', '来源：') + label + tr(', PDF physical page ', '，PDF 物理页码 ') + str(item['pdf_page']) + f'; [{tr("original question image", "原题截图")}](../Assignments/assets/cs305-homework{item["assignment"]}-q{item["number"]}.png).', md(item['assumptions']), md(item['question'])]
        refs = []
        for source_title, file, page in item['refs']:
            from urllib.parse import quote
            refs.append(f'[{source_title}, PDF {page}](../lecs/{quote(file)}#page={page})')
        parts.append(tr('Lecture sources: ', '课件依据：') + '; '.join(refs))
    if extras:
        parts += ['## ' + tr('Additional concept checks', '补充概念自测'), tr('These checks come from the chapter review pages and supplement the assignment questions. Answers follow the assignment solutions.', '以下自测来自章节讲解页，用于补充作业题；答案位于作业解答之后。')]
        for index, check in enumerate(extras, 1):
            parts += ['### ' + tr('Check ', '自测 ') + str(index) + ' — ' + check['chapter'], md(check['question'])]
            parts += [f'{chr(65+i)}. {md(option)}' for i, option in enumerate(check['options'])]
            parts.append(f'[{tr("Review explanation", "对应讲解")}](interactive/{check["file"]})')
    parts.append('## ' + tr('Solutions', '解答'))
    for item in items:
        label = tr(f'Assignment {item["assignment"]} Q{item["number"]}', f'作业 {item["assignment"]} 第 {item["number"]} 题')
        parts += ['### ' + label, md(item['solution'])]
    if extras:
        from math_markup import mathify
        from html import escape
        parts.append('## ' + tr('Answers to additional checks', '补充自测答案'))
        for index, check in enumerate(extras, 1):
            parts += ['### ' + tr('Check ', '自测 ') + str(index), chr(65+check['answer']) + '. ' + md(mathify(escape(check['explanation'])))]
    (Path(review) / f'practice-{mode}.{"zh-CN" if zh else "en-US"}.md').write_text('\n\n'.join(part for part in parts if part) + '\n', encoding='utf-8')
