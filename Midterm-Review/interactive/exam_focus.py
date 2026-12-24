"""Publish focused chapters while retaining rebuildable complete chapters."""
from pathlib import Path
from html import escape
import re,json
from exam_focus_support import tr
VERSION='v8-beginner'
CHAPTERS=('introduction','application','transport')

def _full_name(name):
    return re.sub(r'(\.zh-CN)?\.html$',lambda m:'-complete'+(m.group(1) or '')+'.html',name)

def _banner(lang, href, full=False):
    if full:
        text=tr(lang,'Complete review retained for reference.','完整讲解保留供查阅。')
        label=tr(lang,'Return to exam-focused review','返回备考精简版')
    else:
        text=tr(lang,'This version follows the current assignments and supplied historical practice. These are study priorities, not a guarantee of exam coverage. Scope ends at section 3.4.','此版按本学期作业与所给历年整理题组织复习主线，不据此保证考题覆盖；范围截止并包含第 3.4 节。')
        label=tr(lang,'Open complete review','查看完整讲解')
    return f'<div class="notice"><p>{text} <a href="{href}">{label} →</a></p></div>'

def _inject_banner(html,banner):
    if '<header class="hero">' in html:
        return re.sub(r'(<header class="hero">.*?</header>)',lambda m:m[1]+banner,html,count=1,flags=re.S)
    return re.sub(r'(<p class="lead">.*?</p>)',lambda m:m[1]+banner,html,count=1,flags=re.S)

def build(root):
    from exam_focus_introduction import build as intro
    from exam_focus_application import build as app
    from exam_focus_transport import build as transport
    builders=dict(zip(CHAPTERS,(intro,app,transport)))
    root=Path(root);report={}
    for lang in ('en','zh-CN'):
        suffix='.zh-CN' if lang=='zh-CN' else ''
        # This hook runs after the complete builder and practice generation.
        for chapter in ('index',)+CHAPTERS:
            name=chapter+suffix+'.html'
            original=(root/name).read_text(encoding='utf-8')
            full=re.sub(r'href="(index|introduction|application|transport)(\.zh-CN)?\.html([^"]*)"',lambda m:f'href="{m[1]}-complete{m[2] or ""}.html{m[3]}"',original)
            full=_inject_banner(full,_banner(lang,name,True))
            full=full.replace('20261031-practice-v6',VERSION)
            (root/_full_name(name)).write_text(full,encoding='utf-8',newline='\n')
        for chapter in CHAPTERS:
            name=chapter+suffix+'.html';original=(root/name).read_text(encoding='utf-8')
            sections=builders[chapter](lang)
            ids=[x[0] for x in sections]
            if len(ids)!=len(set(ids)):raise ValueError(f'Duplicate focus section in {name}')
            blocks=''.join(f'<section id="{ident}"><div class="section-head"><span class="num">{number}.</span><h2>{escape(title)}</h2></div><div class="section-body">{body}</div></section>' for ident,number,title,body in sections)
            found=list(re.finditer(r'<section id="[^"]+">.*?</section>',original,re.S))
            if not found:raise ValueError('No chapter sections: '+name)
            focused=original[:found[0].start()]+blocks+original[found[-1].end():]
            side=''.join(f'<a href="#{ident}">{number}. {escape(title)}</a>' for ident,number,title,body in sections)
            focused=re.sub(r'(<aside class="side">.*?)(<nav\b[^>]*>).*?</nav>',lambda m:m[1]+'<nav aria-label="'+tr(lang,'On this page','本页目录')+'">'+side+'</nav>',focused,count=1,flags=re.S)
            focused=re.sub(r'(<nav class="mobile-nav")[^>]*>',lambda m:m[1]+' aria-label="'+tr(lang,'Chapter navigation','章节导航')+'">',focused,count=1)
            focused=re.sub(r'(<nav class="language-switch")[^>]*>',lambda m:m[1]+' aria-label="'+tr(lang,'Language','语言')+'">',focused,count=1)
            # Mobile navigation contains chapter links followed by the old anchors.
            focused=re.sub(r'(<nav class="mobile-nav"[^>]*>)(.*?)(</nav>)',lambda m:m[1]+re.sub(r'<a href="#[^"]+">.*?</a>','',m[2],flags=re.S)+side+m[3],focused,count=1,flags=re.S)
            focused=re.sub(r'(<div class="hero-bottom"><span><b>)\d+(</b>)',lambda m:m[1]+str(len(sections))+m[2],focused,count=1)
            focused=_inject_banner(focused,_banner(lang,_full_name(name)))
            focused=focused.replace('20261031-practice-v6',VERSION)
            (root/name).write_text(focused,encoding='utf-8',newline='\n')
            report[name]={'sections':ids,'characters':len(focused),'complete_page':_full_name(name)}
        name='index'+suffix+'.html';home=(root/name).read_text(encoding='utf-8')
        home=_inject_banner(home,_banner(lang,_full_name(name)))
        home=re.sub(r'<p class="lead">.*?</p>',lambda m:'<p class="lead">'+tr(lang,'Study the concepts and methods used by the assignments and historical practice. Open the complete review when you need more background.','按作业和历年整理题复习概念、解题方法与代表例题；需要背景细节时切换完整讲解。')+'</p>',home,count=1,flags=re.S)
        for chapter in CHAPTERS:
            count=len(report[chapter+suffix+'.html']['sections'])
            description=tr(lang,f'{count} topics · assignment methods · worked questions',f'{count} 个主题 · 作业方法 · 配套例题')
            pattern=r'(<a class="card" href="'+re.escape(chapter+suffix+'.html')+r'">.*?<p>).*?(</p>)'
            home=re.sub(pattern,lambda m:m[1]+description+m[2],home,count=1,flags=re.S)
        home=home.replace('20261031-practice-v6',VERSION)
        (root/name).write_text(home,encoding='utf-8',newline='\n')
    (root.parent/'work/exam-focus/page-manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return report
