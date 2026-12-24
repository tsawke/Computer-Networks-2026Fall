"""Shared source and question helpers for the evidence-focused review pages."""
from pathlib import Path
from html import escape
from functools import lru_cache
import re
from math_markup import mathify

ROOT = Path(__file__).resolve().parent

def tr(lang, en, zh):
    return zh if lang == 'zh-CN' else en

def slide(lang, file, page, label, inline=False):
    stem = re.sub(r'[^A-Za-z0-9]+','-',Path(file).stem).strip('-')
    asset = f'assets/{stem}-p{page}.png'
    path = ROOT / asset
    if not path.exists():
        import pypdfium2 as pdfium
        with pdfium.PdfDocument(str(ROOT.parent.parent / 'lecs' / file)) as pdf:
            pdf[page-1].render(scale=1.8).to_pil().save(path)
    title=escape(label)
    image=f'<a href="{asset}" target="_blank"><img class="question" loading="lazy" src="{asset}" alt="{title}, PDF {page}"></a>'
    caption=tr(lang,f'{file} · physical PDF page {page}. Printed numbering not separately verified.',f'{file} · PDF 物理第 {page} 页；此处未另行核实印刷页码。')
    detail=f'<details class="source"><summary>{tr(lang,"Lecture source","课件原页")} · {title}</summary><p>{escape(caption)}</p>{image}</details>'
    if inline:
        detail=f'<figure>{image}<figcaption>{title} · PDF {page}</figcaption></figure>'+detail
    return detail

def history(lang, exam, page, question):
    files={'recall':'CS305_期中回忆版_双语完整试卷.pdf','21fall':'21fall_双语完整试卷.pdf'}
    file=files[exam]
    asset=f'assets/exams/{exam}-p{page}.png';path=ROOT/asset
    if not path.exists():
        import pypdfium2 as pdfium
        source=ROOT.parent.parent/'reference-materials/historical-exams'/file
        path.parent.mkdir(parents=True,exist_ok=True)
        with pdfium.PdfDocument(str(source)) as pdf:
            pdf[page-1].render(scale=1.5).to_pil().save(path)
    display=tr(lang,'Recalled midterm: completed practice' if exam=='recall' else '2021 Fall-based midterm practice',file)
    desc=tr(lang,'Completed/adapted practice; authenticity as an original examination is unverified. A starred item was completed or adapted.','补全／改编练习；未证实为原卷逐字还原，星号题含补全或改编。')
    return f'<details class="source"><summary>{tr(lang,"Historical practice reference","历年整理题依据")} · {escape(question)}</summary><p>{escape(display)} · PDF {page}. {desc}</p><a href="{asset}" target="_blank"><img class="question" loading="lazy" src="{asset}" alt="{escape(question)} original practice page"></a></details>'

def final_source(lang, photo, question):
    asset=f'assets/exams/2023-{photo}.jpg';target=ROOT/asset
    if not target.exists():
        from shutil import copy2
        target.parent.mkdir(parents=True,exist_ok=True)
        copy2(ROOT.parent/'source-notes/extracted'/f'2023-{photo}.jpg',target)
    desc=tr(lang,'2023 final photograph; source authenticity and the supplied solution are not independently verified. Only the cited in-scope subpart is used.','2023 期末照片；来源及配套整理答案未独立验证，仅使用所注明的范围内子问。')
    return f'<details class="source"><summary>{tr(lang,"Historical photograph","历年题照片")} · {escape(question)}</summary><p>{desc} {tr(lang,"Photo","照片")} {photo}.</p><a href="{asset}" target="_blank"><img class="question" loading="lazy" src="{asset}" alt="2023 {escape(question)}"></a></details>'

def exercise(lang,title,question,solution,provenance,conditions=''):
    label=tr(lang,'Show solution','展开解答')
    note=f'<p class="practice-topics">{provenance}</p>'
    condition=f'<p><strong>{tr(lang,"Conditions: ","条件：")}</strong>{conditions}</p>' if conditions else ''
    return mathify(f'<div class="worked-example"><h3>{title}</h3>{note}{condition}<div class="problem-statement">{question}</div><details class="practice-solution"><summary>{label}</summary><div class="solution-body">{solution}</div></details></div>')

@lru_cache(maxsize=2)
def _items(lang):
    from practice_foundations import build as foundation
    from practice_application import build as application
    from practice_transport import build as transport
    return {q['id']:q for q in foundation(lang)+application(lang)+transport(lang)}

def assignment_link(lang, ident):
    item=_items(lang)[ident]
    n,q=item['assignment'],item['number'];suffix='.zh-CN' if lang=='zh-CN' else ''
    label=tr(lang,f'Assignment {n} Q{q}',f'作业 {n} Q{q}')
    asset=f'../../Assignments/assets/cs305-homework{n}-q{q}.png'
    return f'<p><a href="practice{suffix}.html#{ident}-question">{tr(lang,"Full question and detailed solution","完整题目与详细解答")} · {label} →</a></p><details class="source"><summary>{tr(lang,"Original assignment question","原始作业题")} · {label}</summary><p>PDF {item["pdf_page"]}.</p><a href="{asset}" target="_blank"><img class="question" loading="lazy" src="{asset}" alt="{label}"></a></details>'

def check(lang,question,options,answer,explanation):
    opts=''.join(f'<label><input type="radio" name="q" value="{i}"> {mathify(o)}</label>' for i,o in enumerate(options))
    return f'<form class="quiz" data-answer="{answer}" data-explanation="{escape(explanation,quote=True)}"><h3>{tr(lang,"Self-check","自测")}</h3><p>{mathify(question)}</p>{opts}<button type="submit">{tr(lang,"Check answer","检查答案")}</button> <button type="button" class="reset-quiz">{tr(lang,"Reset","重置")}</button><p class="feedback" aria-live="polite"></p></form>'
