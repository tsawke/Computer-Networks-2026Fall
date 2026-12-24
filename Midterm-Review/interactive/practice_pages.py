"""Build independent assignment practice, with questions and solutions separated."""
from pathlib import Path
from html import escape
from html import unescape
import json
import re
import pypdfium2 as pdfium

VERSION = '20261031-practice-v6'
COMPACT = {'a1-q3', 'a1-q4', 'a1-q5', 'a1-q6', 'a1-q7', 'a1-q8', 'a1-q9', 'a2-q1', 'a2-q2'}

def build(root):
    from practice_foundations import build as foundations
    from practice_application import build as application
    from practice_transport import build as transport
    root = Path(root)
    manifest = {}
    for lang in ('en', 'zh-CN'):
        zh = lang == 'zh-CN'
        suffix = '.zh-CN' if zh else ''
        def tr(en, cn): return cn if zh else en
        def filename(stem): return stem + suffix + '.html'
        all_items = foundations(lang) + application(lang) + transport(lang)
        all_items = [dict(q, title=q['title'].split('—', 1)[-1].strip()) for q in all_items]
        assert len(all_items) == 11 and len({q['id'] for q in all_items}) == 11
        for mode in ('complete', 'compact'):
            stem = 'practice' if mode == 'complete' else 'practice-compact'
            items = [q for q in all_items if mode == 'complete' or q['id'] in COMPACT]
            name = tr('Complete practice', '完整版练习') if mode == 'complete' else tr('Compact practice', '精简版练习')
            other_stem = 'practice-compact' if mode == 'complete' else 'practice'
            other_name = tr('Compact practice', '精简版练习') if mode == 'complete' else tr('Complete practice', '完整版练习')
            side = ''.join(f'<a href="#{q["id"]}-question">A{q["assignment"]} Q{q["number"]} · {escape(q["title"])}</a>' for q in items)
            topnav = f'<a href="{filename("index")}">{tr("Overview", "总览")}</a><a href="#questions">{tr("Questions", "题目")}</a><a href="#solutions">{tr("Solutions", "解答")}</a><a href="{filename(other_stem)}">{other_name}</a>'
            question_blocks, solution_blocks = [], []
            for item in items:
                ident = item['id']
                label = tr(f'Assignment {item["assignment"]} Q{item["number"]}', f'作业 {item["assignment"]} 第 {item["number"]} 题')
                topics = item['topics']
                if isinstance(topics, (tuple, list)): topics = ' · '.join(topics)
                image = f'../../Assignments/assets/cs305-homework{item["assignment"]}-q{item["number"]}.png'
                original = f'<details class="source"><summary>{tr("Original question", "原始作业题目")} · {label}</summary><p>{tr("PDF physical page", "PDF 物理页码")} {item["pdf_page"]}. {tr("Open the image to enlarge.", "点击图片可放大。")}</p><a href="{image}" target="_blank"><img class="question" loading="lazy" src="{image}" alt="{escape(label)}"></a></details>'
                sources = ''
                for title, file, page in item['refs']:
                    asset = re.sub(r'[^A-Za-z0-9]+', '-', Path(file).stem).strip('-') + f'-p{page}.png'
                    path = root / 'assets' / asset
                    if not path.exists():
                        with pdfium.PdfDocument(str(root.parent.parent / 'lecs' / file)) as pdf:
                            pdf[page - 1].render(scale=1.8).to_pil().save(path)
                    title = escape(title)
                    sources += f'<details class="source"><summary>{tr("Lecture source", "课件依据")} · {title}</summary><p>{tr("PDF physical page", "PDF 物理页码")} {page}; {tr("printed slide number not independently verified here", "此处未另行核实印刷页码")}.</p><p><a href="../../lecs/{escape(file)}#page={page}" target="_blank">{tr("Open the original PDF at this page ↗", "打开对应原始 PDF 页 ↗")}</a></p><a href="assets/{asset}" target="_blank"><img class="question" loading="lazy" src="assets/{asset}" alt="{title}, PDF {page}"></a></details>'
                assumptions = f'<div class="notice"><strong>{tr("Conditions and scope. ", "条件与范围。")}</strong>{item["assumptions"]}</div>' if item['assumptions'] else ''
                question_blocks.append(f'<article class="practice-question" id="{ident}-question"><h3>{label} — {escape(item["title"])}</h3><p class="practice-topics">{escape(topics)}</p>{assumptions}<div class="problem-statement">{item["question"]}</div>{original}{sources}<a class="solution-jump" data-open-solution href="#{ident}-solution">{tr("Go to the solution ↓", "查看对应解答 ↓")}</a></article>')
                solution_blocks.append(f'<details class="practice-solution" id="{ident}-solution"><summary>{label} — {escape(item["title"])}</summary><div class="solution-body">{item["solution"]}<p><a href="#{ident}-question">{tr("Return to the question ↑", "返回题目 ↑")}</a></p></div></details>')
            supplement = ''
            extras = []
            if mode == 'complete':
                checks = []
                for chapter, chapter_title in [('introduction', tr('Introduction', '绪论')), ('application', tr('Application layer', '应用层')), ('transport', tr('Transport layer', '传输层'))]:
                    html = (root / filename(chapter)).read_text(encoding='utf-8')
                    forms = re.findall(r'<form class="quiz".*?</form>', html, re.S)
                    for form in forms:
                        answer = int(re.search(r'data-answer="(\d+)"', form).group(1))
                        explanation = unescape(re.search(r'data-explanation="([^"]*)"', form).group(1))
                        question = re.search(r'</h3><p>(.*?)</p>', form, re.S).group(1)
                        options = re.findall(r'<label><input[^>]+>\s*(.*?)</label>', form, re.S)
                        extras.append(dict(chapter=chapter_title, file=filename(chapter), answer=answer, explanation=explanation, question=question, options=options))
                    checks.append(f'<details class="practice-checks"><summary>{chapter_title} · {len(forms)} {tr("concept checks", "道概念自测")}</summary><p><a href="{filename(chapter)}">{tr("Open the chapter explanations", "打开本章讲解")}</a></p>{"".join(forms)}</details>')
                supplement = f'<section id="concept-checks"><h2>{tr("Additional concept checks", "补充概念自测")}</h2><p>{tr("These checks are taken from the chapter review pages. They are supplementary practice, separate from the original assignment questions above.", "这些题来自章节讲解页，是补充自测，与上方原始作业题分开组织。")}</p>{"".join(checks)}</section>'
            from practice_markdown import write as write_markdown
            write_markdown(root.parent, mode, lang, items, extras)
            switch = f'<nav class="language-switch" aria-label="{tr("Language", "语言")}"><span aria-current="page">{tr("English", "中文")}</span><a href="{stem + (".html" if zh else ".zh-CN.html")}">{tr("Chinese", "English")}</a></nav>'
            description = tr('Work through the questions first, then open the separate solution section. Each assignment group includes its source image and conditions.', '先完成题目，再进入独立的解答区。每组作业题均附原题图片、考点和必要条件。')
            scope = tr('Coverage ends at section 3.4, Principles of Reliable Data Transfer. Assignment 1 is included; Assignment 2 contributes Q1 and the GBN/SR part of Q2(a). Detailed TCP and the original three-protocol comparison are beyond the cutoff.', '范围截止并包含 3.4 可靠数据传输原理。作业 1 全部纳入；作业 2 纳入 Q1 和 Q2(a) 的 GBN/SR 部分。详细 TCP 及原题的三协议比较位于截止位置之外。')
            provenance = tr('Questions are prepared from the current written assignments; original wording is available in the expandable question images. Solutions are course-aligned study explanations. Additional assumptions are stated beside the question.', '题目依据本学期书面作业整理，准确原文可展开原题截图核对。解答为依据课程内容编写的复习讲解；额外假设在题目旁明确列出。')
            html = f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{name} · CS305</title><link rel="stylesheet" href="style.css?v={VERSION}"><link rel="stylesheet" href="assets/katex/katex.min.css"><script defer src="assets/katex/katex.min.js"></script><script defer src="math-render.js?v={VERSION}"></script><script defer src="app.js?v={VERSION}"></script></head><body><a class="skip-link" href="#main">{tr('Skip to the questions','跳至题目')}</a><header class="mobile-head"><a class="mobile-brand" href="{filename('index')}">{tr('Computer Networks · Practice','计算机网络 · 练习题')}</a><nav class="mobile-nav">{topnav}</nav></header><div class="layout"><aside class="side"><a class="brand" href="{filename('index')}">{tr('Computer<br>Networks','计算机<br>网络')}<small>CS305 · {name}</small></a><strong>{name}</strong><nav><a href="#questions">{tr('All questions','全部题目')}</a>{side}<a href="#solutions">{tr('Solutions','解答区')}</a></nav><p class="side-foot"><a href="{filename(other_stem)}">{other_name}</a><br><a href="{filename('index')}">{tr('All chapters','全部章节')}</a></p></aside><main class="content" id="main"><div class="wrap"><header class="hero"><div class="hero-top"><span>CS305 · {name}</span>{switch}</div><div class="hero-content"><div><h1>{name}</h1><p class="lead">{description}</p><div class="hero-actions"><a class="primary-link" href="#questions">{tr('Start the questions →','开始做题 →')}</a><a href="#solutions">{tr('Solutions','解答区')}</a><a href="{filename(other_stem)}">{other_name}</a></div></div><div class="formula-plate"><strong>{len(items)} {tr('assignment groups','组作业题')}</strong><p>{tr('Questions and solutions in separate sections.','题目与解答分区。')}</p></div></div></header><div class="notice">{scope}</div><p>{provenance}</p><section id="questions"><h2>{tr('Questions','题目')}</h2>{''.join(question_blocks)}</section><section id="solutions"><h2>{tr('Solutions','解答')}</h2><p>{tr('Open a solution when you are ready to check your work.','需要核对时，再展开对应解答。')}</p>{''.join(solution_blocks)}</section>{supplement}<div class="end"><a href="{filename('index')}">{tr('← Return to overview','← 返回总览')}</a></div></div></main></div></body></html>'''
            (root / filename(stem)).write_text(html, encoding='utf-8')
            manifest[filename(stem)] = [q['id'] for q in items]
        # Make the exercises findable from the existing home and chapter pages.
        for chapter in ('index', 'introduction', 'application', 'transport'):
            path = root / filename(chapter)
            html = path.read_text(encoding='utf-8')
            if chapter == 'index':
                entry = f'<section class="practice-home"><h2>{tr("Practice questions", "练习题")}</h2><div class="cards"><a class="card" href="{filename("practice-compact")}"><span>09</span><div><h3>{tr("Compact practice", "精简版练习")}</h3><p>{tr("Nine representative assignment groups, with separate solutions.", "9 组代表性作业题，题目与解答分区。")}</p></div></a><a class="card" href="{filename("practice")}"><span>11</span><div><h3>{tr("Complete practice", "完整版练习")}</h3><p>{tr("Every in-scope written-assignment group, plus chapter concept checks.", "全部范围内书面作业题，并附章节概念自测。")}</p></div></a></div></section>'
                html = html.replace('<h2 style="margin-top:3rem">', entry + '<h2 style="margin-top:3rem">', 1)
            else:
                link = f'<a class="practice-link" href="{filename("practice")}">{tr("Practice questions →", "练习题 →")}</a>'
                html = re.sub(r'(<aside class="side">.*?)(<nav\b)', lambda m: m.group(1) + link + m.group(2), html, count=1, flags=re.S)
                html = re.sub(r'(<nav class="mobile-nav"[^>]*>)', lambda m: m.group(1) + link, html, count=1)
            path.write_text(html, encoding='utf-8')
    (root.parent / 'work' / 'practice-page-manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
