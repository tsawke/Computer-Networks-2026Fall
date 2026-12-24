from pathlib import Path
from html import escape
import re
import pypdfium2 as pdfium
from math_markup import tex, mathify

ROOT = Path(__file__).resolve().parent

def ref(title, file, page, printed, question=None):
    path = '../../lecs/' + file
    src = escape(path, quote=True) + '#page=' + str(page)
    name = re.sub(r'[^A-Za-z0-9]+', '-', Path(file).stem).strip('-') + f'-p{page}.png'
    image = ROOT / 'assets' / name
    image.parent.mkdir(exist_ok=True)
    if not image.exists():
        pdf = pdfium.PdfDocument(str(ROOT.parent.parent / 'lecs' / file))
        pdf[page - 1].render(scale=1.8).to_pil().save(image)
        pdf.close()
    out = f'<details class="source"><summary>Original source · {escape(title)}</summary><p>PDF physical page {page}; printed slide {escape(printed)}. Tap the slide to enlarge.</p><p><a href="{src}" target="_blank">Open the original PDF at this page ↗</a></p><a href="assets/{name}" target="_blank"><img class="question" loading="lazy" src="assets/{name}" alt="{escape(title)} original slide, physical PDF page {page}"></a>'
    if question:
        image = f'../../Assignments/assets/cs305-homework{question[0]}-q{question[1]}.png'
        out += f'<p>Written Assignment {question[0]}, question {question[1]}: original question image. Tap to enlarge.</p><a href="{image}" target="_blank"><img class="question" src="{image}" alt="Original assignment {question[0]} question {question[1]}"></a>'
    return out + '</details>'

def assignment(n, q):
    image = f'../../Assignments/assets/cs305-homework{n}-q{q}.png'
    return f'<details class="source"><summary>Original source · Assignment {n}, Q{q}</summary><p>Tap the image to enlarge. The image reproduces the question; explanations on this page are study notes.</p><a href="{image}" target="_blank"><img class="question" src="{image}" alt="Original assignment {n} question {q}"></a></details>'

def quiz(question, options, correct, explanation):
    opts = ''.join(f'<label><input type="radio" name="q" value="{i}"> {mathify(escape(o))}</label>' for i,o in enumerate(options))
    return f'<form class="quiz" data-answer="{correct}" data-explanation="{escape(explanation, quote=True)}"><h3>Check your understanding</h3><p>{mathify(escape(question))}</p>{opts}<button type="submit">Check answer</button> <button type="button" class="reset-quiz">Reset</button><p class="feedback" aria-live="polite"></p></form>'

def show_slide(body):
    if re.search(r'<figure\b[^>]*>.*?<img\b', body, re.S):
        return body
    pattern = r'<details class="source"><summary>Original source · ([^<]+)</summary><p>PDF physical page (\d+);.*?<a href="(assets/[^\"]+)" target="_blank"><img class="question" loading="lazy" src="([^\"]+)" alt="([^\"]+)">'
    found = re.search(pattern, body, re.S)
    if not found:
        return body
    title, page, href, src, alt = found.groups()
    figure = f'<figure class="slide-figure"><a href="{href}" target="_blank"><img loading="lazy" src="{src}" alt="{alt}"></a><figcaption>Original lecture slide: {title} · PDF physical page {page}. Open the image to zoom; see the source below for the original PDF.</figcaption></figure>'
    return body[:found.start()] + figure + body[found.start():]

http_demo = '''<div class="interactive"><h3>Parallel connections</h3><p>Fetch the base object first, then fetch embedded objects in parallel groups. Assume a new connection per object, equal RTT, negligible transmission time, and exclude DNS time.</p><label>Embedded objects <input id="objects" type="number" min="0" max="100" value="8"></label><label>Parallel connections <input id="connections" type="number" min="1" max="100" value="5"></label><p id="httpcalc" aria-live="polite"></p></div>'''
from transport_content import build as build_transport
from introduction_content import build as build_introduction
from application_content import build as build_application
sections = {}
sections['introduction'] = build_introduction(ref, assignment, quiz)
sections['application'] = [(ident, number, title, body + http_demo if ident == 'http-delay' else body) for ident, number, title, body in build_application(ref, assignment, quiz)]
sections['transport'] = build_transport(ref, assignment, quiz)
sections['transport'] = [(ident, f'{index:02}', title, body) for index, (ident, _, title, body) in enumerate(sections['transport'], 1)]
sections['application'] = [(ident, number, title, body.replace('The TCP congestion window', 'The response status code')) for ident, number, title, body in sections['application']]
titles = {'introduction':'Introduction', 'application':'Application layer', 'transport':'Transport layer'}
css = (ROOT / 'reader.css').read_text(encoding='utf-8')
js = (ROOT / 'reader.js').read_text(encoding='utf-8')

nav = '<a href="index.html">Overview</a>' + ''.join(f'<a href="{key}.html">{title}</a>' for key,title in titles.items())
glossary = '''<details class="source"><summary>Key terminology · English and Chinese</summary><p>Internet Protocol (IP，互联网协议)；Transmission Control Protocol (TCP，传输控制协议)；User Datagram Protocol (UDP，用户数据报协议)；Hypertext Transfer Protocol (HTTP，超文本传输协议)；Domain Name System (DNS，域名系统)；round-trip time (RTT，往返时间)；acknowledgment (ACK，确认)；Frequency Division Multiplexing (FDM，频分复用)；Time Division Multiplexing (TDM，时分复用)；peer-to-peer (P2P，点对点)；Go-Back-N (GBN，回退 N 帧)；Selective Repeat (SR，选择重传)；Maximum Segment Size (MSS，最大报文段长度)；Simple Mail Transfer Protocol (SMTP，简单邮件传输协议)；top-level domain (TLD，顶级域)；Content Delivery Network (CDN，内容分发网络)；Dynamic Adaptive Streaming over HTTP (DASH，基于 HTTP 的动态自适应流媒体). QUIC is the protocol name; “Quick UDP Internet Connections” is its historical expansion.</p></details>'''
glossary = glossary.replace('Maximum Segment Size (MSS，最大报文段长度)；', '')
glossary = glossary.replace('</p></details>', '；Hypertext Markup Language (HTML，超文本标记语言)；Internet Message Access Protocol (IMAP，互联网邮件访问协议)；Post Office Protocol version 3 (POP3，邮局协议第 3 版)；time to live (TTL，生存时间)；Digital Subscriber Line (DSL，数字用户线路)；Internet Service Provider (ISP，互联网服务提供商)；Internet Exchange Point (IXP，互联网交换点)；Open Systems Interconnection (OSI，开放系统互连)；negative acknowledgment (NAK，否定确认)；reliable data transfer (rdt，可靠数据传输)；local area network (LAN，局域网)；distributed denial of service (DDoS，分布式拒绝服务)；Uniform Resource Locator (URL，统一资源定位符).</p></details>')
heroes = {'introduction': ('Understand the network.', 'Follow every packet.', 'From the Internet’s architecture to delay, throughput, switching and layers.', 'One packet, one link', 'Transmission time = L / R', 'L is the packet size in bits; R is the link rate in bits per second.'), 'application': ('Connect applications.', 'Trace every request.', 'Follow web, email, DNS and file distribution from the application to the transport service.', 'One request', 'DNS → connection → response', 'Count each event under the assumptions stated in the question.'), 'transport': ('Make delivery reliable.', 'Understand the protocol.', 'Build reliable transfer from checksums and acknowledgments to pipelining and sliding windows.', 'One condition', 'W ≤ M / 2', 'For equal Selective Repeat windows in a sequence space of size M.')}
for key, items in sections.items():
    side = ''.join(f'<a href="#{ident}">{num}. {escape(title)}</a>' for ident,num,title,body in items)
    contents = ''.join(f'<section id="{ident}"><div class="section-head"><span class="num">{num}.</span><h2>{escape(title)}</h2></div><div class="section-body">{show_slide(body)}</div></section>' for ident,num,title,body in items)
    first,second,desc,plate,formula,hint = heroes[key]
    first_id = items[0][0]
    if key == 'introduction':
        formula = tex(r'd_{\mathrm{trans}}=\frac{L}{R}')
        hint = mathify(r'\(L\) is packet size in bits; \(R\) is link rate in bits per second.')
    elif key == 'transport':
        formula = tex(r'W\le \frac{M}{2}')
        hint = mathify(r'For equal Selective Repeat windows \(W\) in a sequence space of size \(M\).')
    else:
        formula = escape(formula)
    html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{titles[key]} · CS305 Review</title><link rel="stylesheet" href="style.css?v=20261031-practice-v6"><link rel="stylesheet" href="assets/katex/katex.min.css"><script defer src="assets/katex/katex.min.js"></script><script defer src="math-render.js?v=20261031-practice-v6"></script><script defer src="app.js?v=20261031-practice-v6"></script></head><body><a class="skip-link" href="#main">Skip to the lesson</a><header class="mobile-head"><a class="mobile-brand" href="index.html">Computer Networks · Midterm Review</a><nav class="mobile-nav" aria-label="Chapter navigation">{nav}{side}</nav></header><div class="layout"><aside class="side"><a class="brand" href="index.html">Computer<br>Networks<small>CS305 · Midterm Review</small></a><strong>{escape(titles[key])}</strong><nav aria-label="On this page">{side}</nav><p class="side-foot">A course-aligned study guide.<br><a href="index.html">All chapters</a></p></aside><main class="content" id="main"><div class="wrap"><header class="hero"><div class="hero-top"><span>Computer Networks</span><span>Study guide / {escape(titles[key])}</span></div><div class="hero-content"><div><h1>{escape(first)}<br><span>{escape(second)}</span></h1><p class="lead">{escape(desc)} The current midterm includes content through section 3.4.</p><div class="hero-actions"><a class="primary-link" href="#{first_id}">Start the lesson →</a><a href="index.html">All chapters</a></div></div><div class="formula-plate"><strong>{formula}</strong><p>{hint}</p></div></div><div class="hero-bottom"><span><b>{len(items)}</b> guided topics</span><span>Original lecture pages and questions</span><span>Self-checks</span></div></header>{glossary}{contents}<div class="end"><a href="index.html">← Return to chapter overview</a></div></div></main></div></body></html>'
    (ROOT / f'{key}.html').write_text(html,encoding='utf-8')
cards = ''.join(f'<a class="card" href="{key}.html"><span>{i:02}</span><div><h2>{title}</h2><p>{len(sections[key])} guided topics · original slides · worked examples and self-checks</p><strong>Open chapter →</strong></div></a>' for i,(key,title) in enumerate(titles.items(),1))
(ROOT/'index.html').write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>CS305 Midterm Review</title><link rel="stylesheet" href="style.css?v=20261031-practice-v6"></head><body><header class="home-header"><a class="mobile-brand" href="index.html">Computer Networks · Midterm Review</a></header><main class="home"><h1>Computer Networks<br><span style="color:#25594c">Midterm Review.</span></h1><p class="lead">Follow the course from foundations through reliable data transfer. Read each concept, explore the original slides, and check your understanding.</p><div class="formula-plate"><strong>Through section 3.4</strong><p>Latest notice: Monday of Week 9 during course time. The detailed TCP chapter and congestion control are beyond this cutoff.</p></div><h2 style="margin-top:3rem">Choose a chapter.</h2><div class="cards">{cards}</div><p>Source page numbers refer to PDF physical pages. Printed slide numbers are provided when verified. Assignment screenshots open at full size.</p></main></body></html>',encoding='utf-8')
(ROOT/'style.css').write_text(css,encoding='utf-8')
(ROOT/'app.js').write_text(js,encoding='utf-8')


from localization import finalize
finalize(ROOT)
from practice_pages import build as build_practice
build_practice(ROOT)
from exam_focus import build as build_exam_focus
build_exam_focus(ROOT)
from historical_pages import build as build_historical_midterms
build_historical_midterms(ROOT)
print('Built focused and complete chapters, assignment and historical-midterm practice in English and Chinese.')
