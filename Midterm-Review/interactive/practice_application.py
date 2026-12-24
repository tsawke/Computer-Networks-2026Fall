"""Complete, standalone Assignment 1 Q6--Q9 practice in English and Chinese.

Questions are transcribed or faithfully restated from the original assignment.
PDF page numbers are physical pages counted from one. Course scope ends at 3.4.
"""
from html import escape
from math_markup import tex


HTTP_REQUEST = (
    'GET /cs453/index.html HTTP/1.1<cr><lf>\n'
    'Host: gaia.cs.umass.edu<cr><lf>\n'
    'User-Agent: Mozilla/5.0 (Windows;U; Windows NT 5.1; en-US; rv:1.7.2) Gecko/20040804 Netscape/7.2 (ax) <cr><lf>\n'
    'Accept:ext/xml, application/xml, application/xhtml+xml, text/html;q=0.9, text/plain;q=0.8, image/png,*/*;q=0.5<cr><lf>\n'
    'Accept-Language: en-us, en;q=0.5<cr><lf>\n'
    'Accept-Encoding: zip, deflate<cr><lf>\n'
    'Accept-Charset: ISO-8859-1, utf-8;q=0.7,*;q=0.7<cr><lf>\n'
    'Keep-Alive: 300<cr><lf>\n'
    'Connection:keep-alive<cr><lf>\n'
    '<cr><lf>'
)


def _p(text):
    return '<p>' + text + '</p>'


def _ol(items, kind=None):
    attr = ' type="' + kind + '"' if kind else ''
    return '<ol' + attr + '>' + ''.join('<li>' + x + '</li>' for x in items) + '</ol>'


def _eq(value):
    return tex(value, display=True)


def build(lang):
    """Return four independently answerable, source-mapped exercise records."""
    if lang not in ('en', 'zh-CN'):
        raise ValueError("lang must be 'en' or 'zh-CN'")
    zh = lang == 'zh-CN'
    W3, W4, W5 = 'Week3-Application(1).pdf', 'Week4-Application(1).pdf', 'Week5-Application.pdf'
    request = '<pre class="protocol"><code>' + escape(HTTP_REQUEST) + '</code></pre>'

    if zh:
        q6 = _p('<strong>(i)</strong> 以下为 Wireshark 捕获的超文本传输协议（Hypertext Transfer Protocol，HTTP）GET 请求，内容为美国信息交换标准代码（American Standard Code for Information Interchange，ASCII）字符。<code>&lt;cr&gt;&lt;lf&gt;</code> 标记表示回车与换行（Carriage Return and Line Feed，CRLF）。原题的显示折行已合并；这里按明确的 CRLF 边界分行，保留各字段内容。') + request
        q6 += _p('请回答下列问题，并指出从报文的哪个位置得到答案。') + _ol([
            '浏览器所请求文档的统一资源定位符（Uniform Resource Locator，URL）是什么？',
            '请求采用哪个 HTTP 版本？',
            '浏览器请求非持久连接还是持久连接？',
            '运行该浏览器的主机，其互联网协议（Internet Protocol，IP）地址是什么？若无法确定，请说明。',
            '哪种浏览器发出了此消息？HTTP 请求中提供浏览器类型有什么作用？'
        ], 'a')
        q6 += _p('<strong>(ii)</strong> 某电子商务网站希望为每位顾客保存购买记录。说明如何借助 Cookie 实现。')
        s6 = _p('<strong>(i) 按字段定位答案</strong>') + _ol([
            '<strong>URL：</strong><code>http://gaia.cs.umass.edu/cs453/index.html</code>。请求行给出路径 <code>/cs453/index.html</code>，<code>Host</code> 给出主机名 <code>gaia.cs.umass.edu</code>；在题目所用普通 HTTP 模型中组合二者即可。',
            '<strong>版本：</strong>HTTP/1.1，由请求行末尾的 <code>HTTP/1.1</code> 判断。',
            '<strong>连接：</strong>请求持久连接，由 <code>Connection:keep-alive</code> 判断。它表达请求方希望复用连接，并不保证服务器一定接受。',
            '<strong>客户端 IP：</strong>所给 HTTP 文本中没有客户端 IP 地址，不能据此确定。<code>Host</code> 指服务器；客户端地址应从相应 IP 报文的源地址等网络层信息取得。',
            '<strong>浏览器：</strong><code>User-Agent</code> 声明 Netscape/7.2，运行于 Windows NT 5.1；<code>Mozilla/5.0</code> 是兼容性标识。服务器可利用客户端软件信息选择兼容的页面表示。该字段是客户端报告的信息，并非身份认证。'
        ], 'a')
        s6 += _p('<strong>(ii) Cookie 与服务器端记录</strong>') + _ol([
            '首次访问时，服务器生成一个顾客标识符，在数据库中建立对应记录，通过响应首部 <code>Set-Cookie</code> 发送标识符。',
            '浏览器保存 Cookie，并在以后匹配的请求中通过 <code>Cookie</code> 首部回传该标识符。',
            '服务器据此找到顾客记录，在每次购买后更新数据库；后续访问继续关联到同一购买历史。Cookie 可以仅保存标识符，购买明细保存在服务器数据库中。'
        ])
        a6 = _p('完整请求依据原题 CRLF 标记转录。原题的 <code>Accept:ext/xml</code> 和 <code>Accept-Encoding: zip, deflate</code> 按原文保留；不擅自改成其他字段值。这些字面值不影响所问五个字段的判断。')
        t6 = '作业 1 第 6 题 — HTTP 请求与 Cookie'
        topics6 = ['HTTP 报文解析', '持久连接', '客户端与服务器地址', 'Cookie 状态']
    else:
        q6 = _p('<strong>(i)</strong> The following Hypertext Transfer Protocol (HTTP) GET request was captured by Wireshark as American Standard Code for Information Interchange (ASCII) characters. The markers <code>&lt;cr&gt;&lt;lf&gt;</code> represent Carriage Return and Line Feed (CRLF). Visual wrapping in the assignment has been joined; the display below starts a new line at each explicit CRLF boundary and retains the field contents.') + request
        q6 += _p('Answer the following questions and identify where in the message each answer is found.') + _ol([
            'What is the Uniform Resource Locator (URL) of the document requested by the browser?',
            'Which HTTP version does the request use?',
            'Does the browser request a non-persistent or a persistent connection?',
            'What is the Internet Protocol (IP) address of the host running the browser? Explain if it cannot be determined.',
            'Which type of browser initiates this message, and why is browser-type information useful in an HTTP request?'
        ], 'a')
        q6 += _p('<strong>(ii)</strong> An e-commerce site wants to keep a purchase record for each customer. Describe how it can do so using cookies.')
        s6 = _p('<strong>(i) Locate each answer in the fields</strong>') + _ol([
            '<strong>URL:</strong> <code>http://gaia.cs.umass.edu/cs453/index.html</code>. The request line supplies <code>/cs453/index.html</code> and <code>Host</code> supplies <code>gaia.cs.umass.edu</code>; combine them under the ordinary HTTP model used in the question.',
            '<strong>Version:</strong> HTTP/1.1, from <code>HTTP/1.1</code> at the end of the request line.',
            '<strong>Connection:</strong> a persistent connection is requested by <code>Connection:keep-alive</code>. This states the requester’s intent to reuse the connection; it does not guarantee server acceptance.',
            '<strong>Client IP:</strong> it is absent from the supplied HTTP text. <code>Host</code> identifies the server. Obtain the client address from appropriate network-layer information such as the source address of the corresponding IP packet.',
            '<strong>Browser:</strong> <code>User-Agent</code> reports Netscape/7.2 on Windows NT 5.1, with <code>Mozilla/5.0</code> as a compatibility identifier. The server can use client-software information to select a compatible representation. It is a client-supplied description rather than authentication.'
        ], 'a')
        s6 += _p('<strong>(ii) Connect a cookie to a server-side record</strong>') + _ol([
            'On the first visit, create a customer identifier and an associated database record. Send the identifier in the response’s <code>Set-Cookie</code> header.',
            'The browser stores the cookie and includes the identifier in the <code>Cookie</code> header of later matching requests.',
            'Use the identifier to find and update the customer’s purchase record on the server. Later requests recover the same history. The cookie can contain only the identifier; the purchase details remain in the server database.'
        ])
        a6 = _p('The full request is transcribed using the original CRLF markers. The assignment’s literal <code>Accept:ext/xml</code> and <code>Accept-Encoding: zip, deflate</code> are retained without silent correction. These literal values do not change the five requested field interpretations.')
        t6 = 'Assignment 1 Q6 — HTTP request and cookies'
        topics6 = ['HTTP message interpretation', 'Persistent connections', 'Client and server addressing', 'Cookie state']

    delta = tex(r'\Delta=L/R')
    cache_params = _eq(r'L=850{,}000\ \mathrm{bit},\quad\beta=16\ \mathrm{s}^{-1},\quad R=15\times10^6\ \mathrm{bit/s},\quad d_I=3\ \mathrm{s}')
    cache_model = _eq(r'd_{\mathrm{access}}=\frac{\Delta}{1-\Delta\beta},\qquad\Delta=\frac{L}{R}')
    delta_calc = _eq(r'\Delta=\frac{850{,}000}{15{,}000{,}000}\ \mathrm{s}=\frac{17}{300}\ \mathrm{s}\approx0.0566667\ \mathrm{s}')
    nocache_calc = _eq(r'\rho=\Delta\beta\approx0.9066667<1,\qquad d_{\mathrm{access}}=\frac{\Delta}{1-\rho}=\frac{17}{28}\ \mathrm{s}\approx0.6071429\ \mathrm{s}')
    nocache_total = _eq(r'T_{\mathrm{no\ cache}}=d_I+d_{\mathrm{access}}\approx3.6071429\ \mathrm{s}')
    miss_calc = _eq(r'\beta_{\mathrm{miss}}=0.4\beta=6.4\ \mathrm{s}^{-1},\quad\rho_{\mathrm{miss}}=\Delta\beta_{\mathrm{miss}}\approx0.3626667<1')
    miss_delay = _eq(r'd_{\mathrm{access,miss}}=\frac{\Delta}{1-\Delta\beta_{\mathrm{miss}}}=\frac{85}{956}\ \mathrm{s}\approx0.0889121\ \mathrm{s}')
    miss_total = _eq(r'T_{\mathrm{miss}}=d_I+d_{\mathrm{access,miss}}\approx3.0889121\ \mathrm{s}')
    cache_average = _eq(r'\overline T=0.6T_{\mathrm{hit}}+0.4T_{\mathrm{miss}}\approx0.6(0)+0.4(3.0889121)\ \mathrm{s}\approx1.2355649\ \mathrm{s}')
    if zh:
        q7 = _p('某机构网络通过一条接入链路连接到 Internet。图 2.12 的接入速率为 '+tex(r'15\ \mathrm{Mbit/s}')+'；机构局域网（Local Area Network，LAN）为高速网络，图示标为 '+tex(r'100\ \mathrm{Mbit/s}')+'。浏览器向源服务器发出请求，平均对象长度、请求到达率和平均 Internet 时延为：') + cache_params
        q7 += _p('将总平均响应时间建模为平均接入时延与平均 Internet 时延之和。题目规定接入时延采用下式，其中 '+delta+' 是一个对象在接入链路上的平均发送时间，'+tex(r'\beta')+' 是对象到达接入链路的速率：') + cache_model
        q7 += _ol(['未安装缓存时，求总平均响应时间。','现在在机构 LAN 中安装缓存，未命中率为 '+tex(r'0.4')+'。求所有请求的总平均响应时间。'], 'a')
        s7 = _p('<strong>(a) 未安装缓存</strong>') + _ol(['先计算单个对象的平均发送时间：'+delta_calc,'所有请求均通过接入链路，检验模型适用条件并求接入时延：'+nocache_calc,'加上 Internet 时延：'+nocache_total])
        s7 += _p('<strong>(b) 安装缓存</strong>') + _ol(['只有未命中请求通过接入链路，因此先改变链路上的到达率：'+miss_calc,'用未命中到达率代入同一个给定模型，而非继续使用全部请求速率：'+miss_delay,'一个未命中请求仍需经历 Internet 时延：'+miss_total,'再按命中与未命中概率对全部请求加权；取命中时延可忽略：'+cache_average])
        s7 += _p('答案约为：无缓存 '+tex(r'3.607\ \mathrm{s}')+'，有缓存 '+tex(r'1.236\ \mathrm{s}')+'。后者是所有请求的平均值，不是单个未命中请求的响应时间。')
        a7 = _p('采用 Q7 题干数值；附带教材及讲义示例参数不同，不能替换题干条件。原图的链路速率可用于本题。按题目要求的时延模型，忽略 LAN、很小的请求报文及缓存命中响应时延；若命中时延不可忽略，保留加权式中的 '+tex(r'T_{\mathrm{hit}}')+'。模型要求相应的 '+tex(r'\Delta\beta<1')+'；全程使用未舍入中间值。')
        t7, topics7 = '作业 1 第 7 题 — 缓存与平均响应时间', ['Web 缓存', '接入链路负载', '加权平均', '单位换算']
    else:
        q7 = _p('An institutional network is connected to the Internet through the '+tex(r'15\ \mathrm{Mbit/s}')+' access link in Figure 2.12. The institution has a high-speed Local Area Network (LAN), labeled '+tex(r'100\ \mathrm{Mbit/s}')+' in the figure. Browsers request objects from origin servers. The mean object size, request rate and mean Internet delay are:') + cache_params
        q7 += _p('Model total average response time as average access delay plus average Internet delay. The question supplies the following access-delay model; '+delta+' is the mean time to send one object over the access link, and '+tex(r'\beta')+' is the object arrival rate at that link:') + cache_model
        q7 += _ol(['Find the total average response time without a cache.','A cache is installed in the institutional LAN, with miss probability '+tex(r'0.4')+'. Find total average response time over all requests.'], 'a')
        s7 = _p('<strong>(a) Without a cache</strong>') + _ol(['Compute the average object transmission time:'+delta_calc,'All requests traverse the access link. Check the model’s condition and compute access delay:'+nocache_calc,'Add Internet delay:'+nocache_total])
        s7 += _p('<strong>(b) With a cache</strong>') + _ol(['Only misses cross the access link, changing its arrival rate:'+miss_calc,'Apply the same given model with the miss arrival rate, rather than all requests:'+miss_delay,'Each miss still incurs Internet delay:'+miss_total,'Average hits and misses over all requests, taking negligible hit delay:'+cache_average])
        s7 += _p('The answers are approximately '+tex(r'3.607\ \mathrm{s}')+' without cache and '+tex(r'1.236\ \mathrm{s}')+' with cache. The latter is the all-request average, not a miss response time.')
        a7 = _p('Use Q7’s stated numerical conditions. The accompanying textbook and lecture examples use different values and do not override this prompt; use the link rate from the figure. Under the requested delay model, neglect LAN delay, very small request messages and cache-hit response delay. If hit delay is not negligible, retain '+tex(r'T_{\mathrm{hit}}')+' in the weighted mean. The corresponding '+tex(r'\Delta\beta<1')+' is required. Do not round intermediate values prematurely.')
        t7, topics7 = 'Assignment 1 Q7 — Cache and average response time', ['Web caching', 'Access-link load', 'Weighted average', 'Units']

    dns_params = _eq(r'\mathrm{RTT}_1,\ldots,\mathrm{RTT}_n')
    dns_sum = _eq(r'D=\sum_{i=1}^{n}\mathrm{RTT}_i')
    base_time = _eq(r'T_{(i)}=D+\mathrm{RTT}_0+\mathrm{RTT}_0=D+2\mathrm{RTT}_0')
    serial_time = _eq(r'T_{(ii)(a)}=D+2(1+8)\mathrm{RTT}_0=D+18\mathrm{RTT}_0')
    parallel_time = _eq(r'\left\lceil\frac{8}{5}\right\rceil=2,\qquad T_{(ii)(b)}=D+2\mathrm{RTT}_0+2(2\mathrm{RTT}_0)=D+6\mathrm{RTT}_0')
    pipeline_time = _eq(r'T_{(ii)(c),\mathrm{pipelined}}=D+\mathrm{RTT}_0+\mathrm{RTT}_0+\mathrm{RTT}_0=D+3\mathrm{RTT}_0')
    persistent_serial = _eq(r'T_{(ii)(c),\mathrm{serial}}=D+\mathrm{RTT}_0+\mathrm{RTT}_0+8\mathrm{RTT}_0=D+10\mathrm{RTT}_0')
    if zh:
        q8 = _p('<strong>(i)</strong> 在浏览器中点击一个网页链接。相关主机的 IP 地址未缓存，因此需要通过域名系统（Domain Name System，DNS）查询。获得地址之前，依次访问 '+tex(r'n')+' 台 DNS 服务器，各次访问的往返时间（Round-Trip Time，RTT）分别为：') + dns_params
        q8 += _p('设 '+tex(r'\mathrm{RTT}_0')+' 为本地主机与 Web 服务器之间的往返时间。网页恰好只有一个很小的超文本标记语言（Hypertext Markup Language，HTML）对象，忽略对象发送时间。从点击链接到收到对象需要多久？')
        q8 += _p('<strong>(ii)</strong> 在 (i) 的条件下，基础 HTML 文件又引用同一服务器上的八个很小对象。仍忽略发送时间，分别求：') + _ol(['非持久 HTTP，且不允许并行传输控制协议（Transmission Control Protocol，TCP）连接。','非持久 HTTP，浏览器最多配置五条并行 TCP 连接。','持久 HTTP。'], 'a')
        s8 = _p('<strong>(i) DNS 与基础对象</strong>') + _ol(['DNS 访问串行发生，所以相加：'+dns_sum,'按课程模型，建立 TCP 需要一个服务器 RTT，HTTP 请求与响应再需要一个 RTT：'+base_time])
        s8 += _p('<strong>(ii)(a) 串行非持久连接</strong>') + _p('基础对象加八个嵌入对象，共九个对象。每个使用新连接，依次花费两个服务器 RTT；DNS 只计一次。') + serial_time
        s8 += _p('<strong>(ii)(b) 五条并行非持久连接</strong>') + _p('先取得基础 HTML，才能发现其引用对象。基础对象耗时两个 RTT；八个嵌入对象分为两批，每批至多五个，每批新连接的建立与请求共两个 RTT。') + parallel_time
        s8 += _p('<strong>(ii)(c) 持久连接：明确调度假设</strong>') + _ol(['按 Week 3 第 53 个 PDF 物理页所示的最少耗时模型，复用基础对象的连接，并将八个引用对象的请求流水线发送：DNS、一次 TCP 建立、基础对象请求/响应、引用对象整批请求/响应各计相应 RTT。'+pipeline_time,'若使用持久连接但每次等到一个对象完成后才发送下一个请求，则另有八个请求/响应 RTT：'+persistent_serial])
        s8 += _p('原题 (ii)(c) 未明确是否使用流水线，应说明采用的课程约定，并保留串行替代结果。持久连接只表示复用连接，本身并不能确定八个请求如何调度。')
        a8 = _p('保持题干中的顺序 DNS 访问、同一对象服务器和零发送时间条件；按课程简化模型忽略额外处理及排队时延。先获取基础 HTML，再获取嵌入对象；只做一次 DNS 解析。持久连接部分将流水线作为明确假设，而非默默补充的题目条件。')
        t8, topics8 = '作业 1 第 8 题 — DNS 与 HTTP 时序', ['DNS 串行查询', '非持久 HTTP', '并行连接', '持久连接与流水线']
    else:
        q8 = _p('<strong>(i)</strong> You click a web link in a browser. Its IP address is not cached locally, so a Domain Name System (DNS) lookup is needed. The lookup successively visits '+tex(r'n')+' DNS servers with Round-Trip Times (RTTs):') + dns_params
        q8 += _p('Let '+tex(r'\mathrm{RTT}_0')+' denote the round-trip time between the local host and the Web server. The page contains exactly one small Hypertext Markup Language (HTML) object. Assuming zero object transmission time, how long elapses from the click until that object arrives?')
        q8 += _p('<strong>(ii)</strong> Under the conditions in (i), the base HTML file references eight very small objects on the same server. Neglect transmission times and find the elapsed time for:') + _ol(['Non-persistent HTTP with no parallel Transmission Control Protocol (TCP) connections.','Non-persistent HTTP with the browser configured for five parallel TCP connections.','Persistent HTTP.'], 'a')
        s8 = _p('<strong>(i) DNS and the base object</strong>') + _ol(['DNS visits are successive, so add their round-trip times:'+dns_sum,'The course model needs one server RTT for TCP establishment and one for the HTTP request and response:'+base_time])
        s8 += _p('<strong>(ii)(a) Serial non-persistent connections</strong>') + _p('There are nine objects: the base plus eight embedded objects. Each uses a new connection and two server RTTs, successively. DNS is counted once.') + serial_time
        s8 += _p('<strong>(ii)(b) Five parallel non-persistent connections</strong>') + _p('Obtain the base HTML first to discover its references. The base costs two RTTs. The eight embedded objects need two batches of at most five objects, each costing two RTTs for new connections and requests.') + parallel_time
        s8 += _p('<strong>(ii)(c) Persistent connection: specify scheduling</strong>') + _ol(['Under the minimum-time model on Week 3 physical PDF page 53, reuse the base-object connection and pipeline the eight referenced-object requests. Count DNS, one TCP setup, the base request/response and one batch request/response:'+pipeline_time,'If the connection is persistent but requests are strictly serial, waiting for each object before requesting the next, add eight further request/response RTTs:'+persistent_serial])
        s8 += _p('The original (ii)(c) does not explicitly specify pipelining. State the course-model assumption and retain the serial alternative. Connection reuse alone does not determine the schedule of the eight requests.')
        a8 = _p('Keep the successive DNS visits, common object server and zero transmission-time conditions. Use the course simplification of no additional processing or queueing delay. Fetch the base HTML before its embedded objects, with one DNS resolution. Pipelining in the persistent case is an explicit assumption rather than an unstated prompt condition.')
        t8, topics8 = 'Assignment 1 Q8 — DNS and HTTP timing', ['Successive DNS queries', 'Non-persistent HTTP', 'Parallel connections', 'Persistence and pipelining']

    condition_a, condition_b = tex(r'u_s/N\le d_{\min}'), tex(r'u_s/N\ge d_{\min}')
    target_a, target_b = tex(r'NF/u_s'), tex(r'F/d_{\min}')
    bounds = _eq(r'T\ge\frac{NF}{u_s},\qquad T\ge\frac{F}{d_{\min}}')
    schedule_a = _eq(r'r_i=\frac{u_s}{N}\le d_{\min}\le d_i,\quad\sum_{i=1}^{N}r_i=u_s,\quad T_a=\frac{F}{u_s/N}=\frac{NF}{u_s}')
    schedule_b = _eq(r'r_i=d_{\min}\le d_i,\quad\sum_{i=1}^{N}r_i=Nd_{\min}\le u_s,\quad T_b=\frac{F}{d_{\min}}')
    case_a = _eq(r'\frac{u_s}{N}\le d_{\min}\ \Longrightarrow\ \frac{NF}{u_s}\ge\frac{F}{d_{\min}}')
    case_b = _eq(r'\frac{u_s}{N}\ge d_{\min}\ \Longrightarrow\ \frac{F}{d_{\min}}\ge\frac{NF}{u_s}')
    optimum = _eq(r'T_{\min}=\max\!\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}')
    if zh:
        q9 = _p('用客户端—服务器体系结构，将大小为 '+tex(r'F')+' 比特的文件分发给 '+tex(r'N')+' 个对等方。采用流体模型：服务器可同时向多个对等方发送，为不同对等方分配不同速率，只要总上传速率不超过 '+tex(r'u_s')+'。令 '+tex(r'd_{\min}')+' 为各对等方下载容量的最小值。')
        q9 += _ol(['若 '+condition_a+'，构造一个分发时间为 '+target_a+' 的方案。','若 '+condition_b+'，构造一个分发时间为 '+target_b+' 的方案。','由此证明一般情况下最短分发时间为 '+tex(r'\max\{NF/u_s,F/d_{\min}\}')+'。'], 'a')
        s9 = _p('令第 '+tex(r'i')+' 个对等方下载上限为 '+tex(r'd_i')+'，分配速率为 '+tex(r'r_i')+'。先给出对任何调度都成立的两个下界：') + _ol(['服务器是全部文件副本的唯一发送来源，必须总计上传 '+tex(r'NF')+' 比特，因此 '+tex(r'Tu_s\ge NF')+'。','最慢的对等方必须接收 '+tex(r'F')+' 比特，而其速率不能超过 '+tex(r'd_{\min}')+'，因此 '+tex(r'Td_{\min}\ge F')+'。']) + bounds
        s9 += _p('<strong>(a) 服务器上传受限</strong>') + _p('从起始时刻同时向每个对等方发送一份副本，每方均分服务器上传能力。该速率不超过任何对等方的下载上限，总速率恰好符合服务器限制：') + schedule_a
        s9 += _p('所有副本同时完成，因此该调度达到服务器上传下界。')
        s9 += _p('<strong>(b) 最慢客户端下载受限</strong>') + _p('从起始时刻同时向每个对等方以最小下载容量的速率发送。即便部分对等方可下载得更快，也不必使用其全部容量：') + schedule_b
        s9 += _p('所有对等方均在所需时间内收到完整副本；总上传不超过服务器容量，因此调度可行并达到最慢客户端下载下界。')
        s9 += _p('<strong>(c) 两个下界的最大值可达到</strong>') + case_a + case_b + _p('两种条件覆盖所有情况。每种情况下，相应构造都达到两个下界中的最大值；因此下界也是最优值：') + optimum
        s9 += _p('等号情形两种构造一致。仅证明下界不等于证明最优，还必须给出达到下界的可行方案。此题是客户端—服务器分发，对等方不相互上传。')
        a9 = _p('题设流体模型忽略分组化与协议开销，允许连续速率分配。使用正的 '+tex(r'F,u_s,d_{\min}')+' 和正整数 '+tex(r'N')+'，假设除所给上传、下载容量外无其他路径瓶颈。速率以 bit/s、文件大小以 bit 计时，分发时间单位为 s。')
        t9, topics9 = '作业 1 第 9 题 — 文件分发的下界与可达性', ['客户端—服务器分发', '容量下界', '构造调度', '最优性证明']
    else:
        q9 = _p('Distribute a file of '+tex(r'F')+' bits to '+tex(r'N')+' peers using a client-server architecture. Assume a fluid model: the server can transmit simultaneously to multiple peers at different rates, provided their sum does not exceed its upload capacity '+tex(r'u_s')+'. Let '+tex(r'd_{\min}')+' denote the smallest peer download capacity.')
        q9 += _ol(['If '+condition_a+', specify a scheme with distribution time '+target_a+'.','If '+condition_b+', specify a scheme with distribution time '+target_b+'.','Conclude that the minimum distribution time is generally '+tex(r'\max\{NF/u_s,F/d_{\min}\}')+'.'], 'a')
        s9 = _p('Write '+tex(r'd_i')+' for peer '+tex(r'i')+'’s download limit and '+tex(r'r_i')+' for its allocated rate. First establish two lower bounds that apply to every scheme:') + _ol(['The server is the source of all copies and must upload '+tex(r'NF')+' bits in total, so '+tex(r'Tu_s\ge NF')+'.','The slowest peer must receive '+tex(r'F')+' bits at no more than '+tex(r'd_{\min}')+', so '+tex(r'Td_{\min}\ge F')+'.']) + bounds
        s9 += _p('<strong>(a) Server upload is limiting</strong>') + _p('Start all copies at the same time and split server upload equally. Each rate is within every peer’s download capacity, and the aggregate equals the server limit:') + schedule_a
        s9 += _p('All copies complete simultaneously, attaining the server-upload lower bound.')
        s9 += _p('<strong>(b) The slowest peer is limiting</strong>') + _p('Start all copies together and give every peer the minimum download capacity as its rate. Faster peers do not need to use their entire capacity:') + schedule_b
        s9 += _p('Every peer receives a full copy by the target time, and aggregate upload is within server capacity. This feasible schedule attains the slowest-download lower bound.')
        s9 += _p('<strong>(c) Achieve the maximum of the bounds</strong>') + case_a + case_b + _p('The two conditions cover every case. In each case the corresponding schedule attains the larger lower bound, establishing the optimum:') + optimum
        s9 += _p('At equality the two constructions coincide. A lower-bound argument alone is not an optimality proof: exhibit a feasible schedule attaining it. This is client-server distribution; peers do not upload to one another.')
        a9 = _p('The stated fluid model neglects packetization and protocol overhead and allows continuous rate allocation. Use positive '+tex(r'F,u_s,d_{\min}')+' and positive integer '+tex(r'N')+', with no further path bottleneck beyond the specified upload/download capacities. File size in bits and rates in bit/s yield time in seconds.')
        t9, topics9 = 'Assignment 1 Q9 — Distribution bounds and attainability', ['Client-server distribution', 'Capacity lower bounds', 'Constructive schedules', 'Optimality proof']

    return [
        dict(id='a1-q6', title=t6, topics=topics6, question=q6, solution=s6, assumptions=a6, assignment=1, number=6, pdf_page=2, refs=[('HTTP request and response' if not zh else 'HTTP 请求与响应', W3, 55), ('HTTP message format' if not zh else 'HTTP 报文格式', W3, 56), ('Cookies and state' if not zh else 'Cookie 与状态', W3, 66)]),
        dict(id='a1-q7', title=t7, topics=topics7, question=q7, solution=s7, assumptions=a7, assignment=1, number=7, pdf_page=2, refs=[('Web caching' if not zh else 'Web 缓存', W4, 3), ('Lecture caching example' if not zh else '讲义缓存例题', W4, 5), ('Cache response-time mixture' if not zh else '缓存响应时间加权', W4, 8)]),
        dict(id='a1-q8', title=t8, topics=topics8, question=q8, solution=s8, assumptions=a8, assignment=1, number=8, pdf_page=3, refs=[('Non-persistent response time' if not zh else '非持久连接响应时间', W3, 52), ('Persistent HTTP' if not zh else '持久 HTTP', W3, 53), ('Iterative DNS lookup' if not zh else '迭代 DNS 查询', W5, 16)]),
        dict(id='a1-q9', title=t9, topics=topics9, question=q9, solution=s9, assumptions=a9, assignment=1, number=9, pdf_page=3, refs=[('Client-server versus peer-to-peer distribution' if not zh else '客户端—服务器与点对点分发', W5, 33), ('Client-server distribution bounds' if not zh else '客户端—服务器分发下界', W5, 34)])
    ]
