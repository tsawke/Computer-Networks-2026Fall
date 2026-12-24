"""Rebuild the supplied midterm question banks, their source views and Markdown."""
from pathlib import Path
from html import escape
from collections import Counter
import json
import re
from urllib.parse import quote

from math_markup import mathify
from practice_markdown import Markdown
from historical_teaching_map import TEACHING

ROOT = Path(__file__).resolve().parent
VERSION = '20261102-v10-teaching'
LANGS = ('en-US', 'zh-CN')
PAPERS = {
    'recall': dict(stem='midterm-recalled', file='CS305_期中回忆版_双语完整试卷.pdf', offset=10,
                   title=('Recalled midterm practice', '期中回忆整理卷')),
    '21fall': dict(stem='midterm-21fall', file='21fall_双语完整试卷.pdf', offset=11,
                   title=('2021 Fall-based midterm practice', '21fall 期中整理卷')),
}

class BankMarkdown(Markdown):
    def handle_starttag(self, tag, pairs):
        if not self.math_depth and tag == 'ol' and dict(pairs).get('type') == 'A':
            self.lists.append(['A', 0])
            self.parts.append('\n\n')
        elif not self.math_depth and tag == 'li' and self.lists and self.lists[-1][0] == 'A':
            self.lists[-1][1] += 1
            self.parts.append('\n' + chr(64 + self.lists[-1][1]) + '. ')
        else:
            super().handle_starttag(tag, pairs)

def md(html):
    parser = BankMarkdown()
    parser.feed(html)
    return re.sub(r'\n[ \t]*\n+', '\n\n', ''.join(parser.parts)).strip()

def tr(lang, en, zh):
    return zh if lang == 'zh-CN' else en

def name(stem, lang):
    return stem + ('.zh-CN' if lang == 'zh-CN' else '') + '.html'

def value(record, field, lang):
    result = record.get(field, '')
    return result.get(lang, result.get('en-US', '')) if isinstance(result, dict) else result

def title(exam, lang):
    return PAPERS[exam]['title'][lang == 'zh-CN']

def scope_label(scope, lang):
    return {'in': tr(lang, 'In scope', '范围内'),
            'mixed': tr(lang, 'Partly in scope', '部分在范围内'),
            'out': tr(lang, 'Beyond section 3.4', '超出 3.4 范围')}[scope]

def chapter_link(record, lang):
    chapter, anchor = TEACHING.get(record['id'], (record['chapter'], 'scope'))
    label = {'introduction': tr(lang, 'Introduction', '绪论'),
             'application': tr(lang, 'Application layer', '应用层'),
             'transport': tr(lang, 'Transport layer', '传输层')}[chapter]
    action = tr(lang,'Scope boundary','范围说明') if record['scope']=='out' else tr(lang,'Read explanation','对应讲解')
    return f'<a href="{name(chapter, lang)}#{anchor}">{action} · {label}</a>'

def provenance(lang):
    return tr(lang,
        'These are the two supplied bilingual completed/adapted practice editions, typeset on 26 October 2026. Their status as verbatim original exam papers is unverified. A star in the source marks a completed or adapted item. The two editions overlap substantially and do not provide independent exam-frequency evidence. Questions below restate the supplied material; expandable source pages preserve its exact wording. Solutions are study explanations checked against the stated conditions, rather than verified official answers.',
        '这里整理的是你提供的两份双语补全／改编练习版，排版日期为 2026-10-26；尚未核实为逐字还原的原始试卷。原卷星号表示补全或改编，两份内容高度重合，不能作为两次独立考试的频率统计。下方按原题号重述题意，准确原文保留在可展开的原页中；解答是按题设核算的复习讲解，未认定为官方标准答案。')

def scope_note(lang):
    return tr(lang,
        'The current midterm ends at and includes section 3.4, Principles of Reliable Data Transfer. Earlier TCP/UDP service and socket concepts remain in scope. Detailed TCP byte sequence/ACK questions and Reno congestion-window questions are retained as labelled reference entries. A mixed item is split in its solution so the historical paper does not expand the current syllabus.',
        '本次期中截止并包含 3.4 可靠数据传输原理（Principles of Reliable Data Transfer）。此前讲过的 TCP/UDP 服务概览和套接字概念仍在范围内。详细 TCP 字节序号／ACK 题与 Reno 拥塞窗口题保留题号并标记为范围外；混合题在解答中区分范围，按本次通知复习。')

def source(record, lang):
    import pypdfium2 as pdfium
    exam = record['exam']
    info = PAPERS[exam]
    page = record['page'] + (info['offset'] if lang == 'zh-CN' else 0)
    asset = f'assets/exams/{exam}-p{page}.png'
    target = ROOT / asset
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        original = ROOT.parent.parent / 'reference-materials/historical-exams' / info['file']
        with pdfium.PdfDocument(str(original)) as pdf:
            pdf[page - 1].render(scale=1.5).to_pil().save(target)
    label = f'{title(exam, lang)} Q{record["number"]}'
    description = tr(lang,
        f'Physical PDF page {page}; the printed page number is not separately verified. Open the image to zoom. The English and Chinese halves use different physical pages.',
        f'PDF 物理第 {page} 页；未另行核实印刷页码。点击原图可放大查看。中英文位于 PDF 的不同物理页。')
    return f'<details class="source"><summary>{tr(lang,"Original practice page","原题整理页")} · {escape(label)}</summary><p>{description}</p><a href="{asset}" target="_blank" rel="noopener"><img class="question" loading="lazy" src="{asset}" alt="{escape(label)} — PDF {page}"></a></details>'

def shell(lang, page_title, description, body, side, stem):
    other = 'en-US' if lang == 'zh-CN' else 'zh-CN'
    switch = f'<nav class="language-switch" aria-label="{tr(lang,"Language","语言")}"><span aria-current="page">{tr(lang,"English","中文")}</span><a href="{name(stem,other)}">{tr(lang,"Chinese","English")}</a></nav>'
    topnav = f'<a href="{name("index",lang)}">{tr(lang,"Overview","总览")}</a><a href="{name("historical-midterms",lang)}">{tr(lang,"Midterm papers","历年期中题")}</a><a href="{name("practice",lang)}">{tr(lang,"Assignment practice","作业练习")}</a>'
    body = re.sub(r'(<table\b.*?</table>)',r'<div class="table-scroll">\1</div>',body,flags=re.S)
    return mathify(f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(page_title)} · CS305</title><link rel="stylesheet" href="style.css?v={VERSION}"><link rel="stylesheet" href="historical.css?v={VERSION}"><link rel="stylesheet" href="assets/katex/katex.min.css"><script defer src="assets/katex/katex.min.js"></script><script defer src="math-render.js?v={VERSION}"></script><script defer src="app.js?v={VERSION}"></script></head><body><a class="skip-link" href="#main">{tr(lang,"Skip to content","跳至正文")}</a><header class="mobile-head"><a class="mobile-brand" href="{name("index",lang)}">{tr(lang,"Computer Networks · Midterm Review","计算机网络 · 期中复习")}</a><nav class="mobile-nav" aria-label="{tr(lang,"Review navigation","复习导航")}">{topnav}{side}</nav></header><div class="layout"><aside class="side"><a class="brand" href="{name("index",lang)}">{tr(lang,"Computer<br>Networks","计算机<br>网络")}<small>CS305 · {tr(lang,"Midterm practice","期中题目")}</small></a><a class="practice-link" href="{name("historical-midterms",lang)}">{tr(lang,"Midterm question bank →","历年期中题库 →")}</a><nav aria-label="{tr(lang,"On this page","本页目录")}">{side}</nav><p class="side-foot">{topnav}</p></aside><main class="content" id="main"><div class="wrap"><header class="hero"><div class="hero-top">{switch}</div><h1>{escape(page_title)}</h1><p class="lead">{description}</p></header>{body}<div class="end"><a href="{name("historical-midterms",lang)}">{tr(lang,"Midterm question bank","历年期中题库")}</a> / <a href="{name("index",lang)}">{tr(lang,"All chapters","全部章节")}</a></div></div></main></div></body></html>''')

def write_paper(items, exam, lang):
    questions, solutions = [], []
    previous = None
    for record in items:
        group = record['number'].split('(')[0]
        if group != previous:
            questions.append(f'<h3 class="question-group" id="group-{escape(group)}">Q{escape(group)}</h3>')
            previous = group
        ident = record['id']
        heading = f'Q{record["number"]} — {value(record,"title",lang)}'
        relation = value(record, 'relation', lang)
        conditions = value(record, 'conditions', lang)
        lecture = value(record, 'lecture', lang)
        meta = f'<p class="practice-topics"><span class="scope-label scope-{record["scope"]}">{scope_label(record["scope"],lang)}</span> · {chapter_link(record,lang)}</p>'
        conditions_html = f'<div class="notice"><strong>{tr(lang,"Conditions. ","条件。")}</strong>{conditions}</div>' if conditions else ''
        question = f'<h4>{escape(heading)}</h4>{meta}<p>{relation}</p>{conditions_html}<div class="problem-statement">{value(record,"question",lang)}</div>{source(record,lang)}<a class="solution-jump" data-open-solution href="#{ident}-solution">{tr(lang,"View the separate solution ↓","查看对应解答 ↓")}</a>'
        if record['scope'] == 'out':
            question = f'<details class="out-of-scope"><summary>{escape(heading)} · {scope_label("out",lang)}</summary>{question}</details>'
        questions.append(f'<article class="practice-question" id="{ident}-question" data-scope="{record["scope"]}">{question}</article>')
        solutions.append(f'<details class="practice-solution" id="{ident}-solution" data-scope="{record["scope"]}"><summary>{escape(heading)} · {scope_label(record["scope"],lang)}</summary><div class="solution-body">{value(record,"solution",lang)}{("<p>"+lecture+"</p>") if lecture else ""}<p><a href="#{ident}-question">{tr(lang,"Return to question ↑","返回题目 ↑")}</a> / {chapter_link(record,lang)}</p></div></details>')
    side = f'<a href="#questions">{tr(lang,"Questions","题目")}</a>' + ''.join(f'<a href="#group-{n}">Q{n}</a>' for n in range(1,9)) + f'<a href="#solutions">{tr(lang,"Solutions","解答区")}</a>'
    intro = f'<div class="notice">{scope_note(lang)}</div><p>{provenance(lang)}</p><p><a href="#questions">{tr(lang,"Start questions →","开始做题 →")}</a> / <a href="#solutions">{tr(lang,"Open solutions","进入解答区")}</a></p>'
    body = intro + f'<section id="questions"><h2>{tr(lang,"Questions by original number","按原题号整理的题目")}</h2>{"".join(questions)}</section><section id="solutions"><h2>{tr(lang,"Solutions","解答区")}</h2><p>{tr(lang,"Attempt a question before opening its answer. Out-of-scope references stay explicitly labelled.","建议先独立作答，再展开对应解答；范围外条目保持明确标记。")}</p>{"".join(solutions)}</section>'
    return shell(lang, title(exam,lang), tr(lang,'All original question numbers, with source pages, conditions and separate solutions.','逐题保留原编号，附原页、条件与独立解答区。'), body, side, PAPERS[exam]['stem'])

def write_hub(records, lang):
    entries = []
    for exam in PAPERS:
        items = [r for r in records if r['exam'] == exam]
        leaf_count = sum(len(r.get('source_keys',[r['number']])) for r in items)
        rows = ''.join(f'<tr><td><a href="{name(PAPERS[exam]["stem"],lang)}#{r["id"]}-question">Q{escape(r["number"])}</a></td><td>{escape(value(r,"title",lang))}</td><td>{scope_label(r["scope"],lang)}</td><td>{chapter_link(r,lang)}</td></tr>' for r in items)
        entries.append(f'<section id="paper-{exam}"><h2><a href="{name(PAPERS[exam]["stem"],lang)}">{title(exam,lang)} →</a></h2><p>{tr(lang,f"Original questions 1–8, with {leaf_count} numbered prompts. Open the paper for the full statements and answers.",f"原编号第 1–8 题，细分共 {leaf_count} 个题目单元；进入本卷查看完整题干与解答。")}</p><div class="table-scroll"><table><thead><tr><th>{tr(lang,"Question","题号")}</th><th>{tr(lang,"Topic","考点")}</th><th>{tr(lang,"Current scope","本次范围")}</th><th>{tr(lang,"Explanation","对应讲解")}</th></tr></thead><tbody>{rows}</tbody></table></div></section>')
    side = ''.join(f'<a href="#paper-{exam}">{title(exam,lang)}</a>' for exam in PAPERS)
    counts = Counter({scope:sum(len(r.get('source_keys',[r['number']])) for r in records if r['scope']==scope) for scope in ('in','mixed','out')})
    summary = tr(lang,f"58 original numbered prompts: {counts['in']} in scope, {counts['mixed']} partly in scope, and {counts['out']} beyond the cutoff.",f"共 58 个原编号题目单元：{counts['in']} 个范围内，{counts['mixed']} 个部分在范围内，{counts['out']} 个超出截止范围。")
    body = f'<p><strong>{summary}</strong></p><div class="notice">{scope_note(lang)}</div><p>{provenance(lang)}</p><p>{tr(lang,"This bank complements the written assignments. The supplied 2023 final photographs have a separate scope audit and are not another midterm paper.","本题库补充作业练习。所给 2023 期末照片另有范围核查，不计为第三套期中卷。")}</p>' + ''.join(entries)
    return shell(lang, tr(lang,'Past midterm question bank','历年期中题库'), tr(lang,'The two supplied papers, organized question by question. Choose a paper or jump directly to a topic.','将你提供的两套期中资料逐题整理，可整卷练习，也可直接进入对应考点。'), body, side, 'historical-midterms')

def write_markdown(records, lang):
    parts = ['# ' + tr(lang, 'Past Midterm Question Bank', '历年期中题库'), scope_note(lang), provenance(lang)]
    for exam in PAPERS:
        info = PAPERS[exam]
        items = [r for r in records if r['exam'] == exam]
        parts += ['## ' + title(exam,lang), '### ' + tr(lang,'Questions','题目')]
        for record in items:
            page = record['page'] + (info['offset'] if lang == 'zh-CN' else 0)
            source_path = '../reference-materials/historical-exams/' + quote(info['file'])
            parts += ['#### Q' + record['number'] + ' — ' + value(record,'title',lang), scope_label(record['scope'],lang), tr(lang,'Source: ','来源：') + f'[{title(exam,lang)}, PDF {page}]({source_path}#page={page}).', md(mathify(value(record,'relation',lang))), md(mathify(value(record,'conditions',lang))), md(mathify(value(record,'question',lang)))]
        parts += ['### ' + tr(lang,'Solutions','解答')]
        for record in items:
            parts += ['#### Q' + record['number'] + ' — ' + value(record,'title',lang), scope_label(record['scope'],lang), md(mathify(value(record,'solution',lang))), md(mathify(value(record,'lecture',lang)))]
    (ROOT.parent / f'historical-midterms.{lang}.md').write_text('\n\n'.join(p for p in parts if p) + '\n',encoding='utf-8',newline='\n')

def write_teaching_map(records, lang):
    parts=['# '+tr(lang,'Historical Questions and Their Explanations','历年题与章节讲解对应表'),scope_note(lang),tr(lang,'This index maps all 46 in-scope prompts and two mixed-scope prompts to the section that teaches the relevant concept or method. Full historical statements and solutions remain in the separate question bank. The detailed Q8 trace is linked from the transport chapter.', '本表将 46 个范围内题目单元及 2 个混合范围单元，逐一对应到讲解相关概念或方法的章节。完整历史题干与解答保留在独立题库；传输层讲解另有完整 Q8 时序的直达入口。'),'| '+tr(lang,'Paper | Question | Topic | Explanation | Question and solution |','资料 | 题号 | 考点 | 对应讲解 | 题目与答案 |'),'| --- | --- | --- | --- | --- |']
    for r in records:
        if r['id'] not in TEACHING:continue
        chapter,anchor=TEACHING[r['id']]
        lecture=f'interactive/{name(chapter,lang)}#{anchor}'
        question=f'interactive/{name(PAPERS[r["exam"]]["stem"],lang)}#{r["id"]}-question'
        parts.append(f'| {title(r["exam"],lang)} | Q{r["number"]} | {value(r,"title",lang)} | [{tr(lang,"Read explanation","讲解")}]({lecture}) | [{tr(lang,"Open question","题目与解答")}]({question}) |')
    (ROOT.parent/f'historical-teaching-map.{lang}.md').write_text('\n\n'.join(parts[:3])+'\n\n'+'\n'.join(parts[3:])+'\n',encoding='utf-8',newline='\n')

def add_entries(root):
    # A marked block makes this hook safe both after a clean build and standalone.
    for path in root.glob('*.html'):
        if path.stem.startswith(('historical-midterms','midterm-recalled','midterm-21fall')):
            continue
        lang = 'zh-CN' if '.zh-CN.' in path.name else 'en-US'
        html = path.read_text(encoding='utf-8')
        html = re.sub(r'<!--historical-entry-->.*?<!--/historical-entry-->','',html,flags=re.S)
        link = f'<a class="practice-link" href="{name("historical-midterms",lang)}">{tr(lang,"Past midterm questions + answers →","历年期中题与答案 →")}</a>'
        marked = '<!--historical-entry-->' + link + '<!--/historical-entry-->'
        html = re.sub(r'(<aside class="side">.*?)(<nav\b)',lambda m:m[1]+marked+m[2],html,count=1,flags=re.S)
        html = re.sub(r'(<nav class="mobile-nav"[^>]*>)',lambda m:m[1]+marked,html,count=1)
        if path.name.startswith('index'):
            entry = f'<!--historical-entry--><section class="practice-home"><h2>{tr(lang,"Past midterm questions","历年期中题")}</h2><p><a href="{name("historical-midterms",lang)}">{tr(lang,"Open both supplied papers, original pages and separate solutions →","查看两套资料、原题页与独立解答 →")}</a></p></section><!--/historical-entry-->'
            html = html.replace('<section class="practice-home">',entry+'<section class="practice-home">',1)
        html = re.sub(r'((?:style\.css|app\.js|math-render\.js)\?v=)[^"\s]+',lambda m:m[1]+VERSION,html)
        path.write_text(html,encoding='utf-8',newline='\n')

def build(root=ROOT):
    from historical_concepts import records as concepts
    from historical_calculations import records as calculations
    records = concepts() + calculations()
    def order(record):
        nums = [int(n) for n in re.findall(r'\d+',record['number'])]
        return (list(PAPERS).index(record['exam']),nums)
    records.sort(key=order)
    ids = [r['id'] for r in records]
    assert len(ids) == len(set(ids)), 'Duplicate historical record IDs'
    for r in records:
        assert r['exam'] in PAPERS and r['scope'] in ('in','mixed','out')
        assert r['page'] >= 1
        for field in ('title','question','solution'):
            assert value(r,field,'en-US') and value(r,field,'zh-CN'), (r['id'],field)
    for exam, counts in {'recall':{1:3,2:3,3:9,4:2,5:2,7:4},'21fall':{1:8,2:6,3:9,4:2,5:2,7:4}}.items():
        expected = {f'{group}({i})' for group,count in counts.items() for i in range(1,count+1)} | {'6','8'}
        covered = [key for r in records if r['exam']==exam for key in r.get('source_keys',[r['number']])]
        assert set(covered) == expected, (exam,'Missing',expected-set(covered),'Unexpected',set(covered)-expected)
        assert len(covered) == len(set(covered)), (exam,'Repeated source subquestion')
    assert set(TEACHING)=={r['id'] for r in records if r['scope'] in ('in','mixed')},'Incomplete teaching map'
    for ident,(chapter,anchor) in TEACHING.items():
        for lang in LANGS:
            assert f'id="{anchor}"' in (ROOT/name(chapter,lang)).read_text(encoding='utf-8'),(ident,chapter,anchor)
    for lang in LANGS:
        for exam, info in PAPERS.items():
            (ROOT/name(info['stem'],lang)).write_text(write_paper([r for r in records if r['exam']==exam],exam,lang),encoding='utf-8',newline='\n')
        (ROOT/name('historical-midterms',lang)).write_text(write_hub(records,lang),encoding='utf-8',newline='\n')
        write_markdown(records,lang)
        write_teaching_map(records,lang)
    add_entries(Path(root))
    manifest = {'version':VERSION,'records':records,'counts':{exam:dict(Counter(r['scope'] for r in records if r['exam']==exam)) for exam in PAPERS}}
    work = ROOT.parent/'work/historical-midterms'
    work.mkdir(parents=True,exist_ok=True)
    (work/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Historical midterms:',len(records),'records; counts:',manifest['counts'])
    return manifest

if __name__ == '__main__':
    build()
