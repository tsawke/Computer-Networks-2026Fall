"""Evidence-focused application-layer explanations; the complete edition is retained."""
from math_markup import mathify
from exam_focus_support import tr, slide, history, exercise, assignment_link, check


def build(lang):
    if lang not in ('en', 'zh-CN'):
        raise ValueError('lang must be en or zh-CN')

    def t(en, zh):
        return tr(lang, en, zh)

    def m(en, zh):
        return mathify(t(en, zh))

    def ex(title_en, title_zh, q_en, q_zh, a_en, a_zh, source_en, source_zh, cond_en='', cond_zh=''):
        return exercise(lang, t(title_en, title_zh), t(q_en, q_zh), t(a_en, a_zh), t(source_en, source_zh), t(cond_en, cond_zh))

    def quiz(q_en, q_zh, en_options, zh_options, correct, why_en, why_zh):
        return check(lang, t(q_en, q_zh), en_options if lang == 'en' else zh_options, correct, t(why_en, why_zh))

    W3, W4, W5, W6 = ('Week3-Application(1).pdf', 'Week4-Application(1).pdf', 'Week5-Application.pdf', 'Week6-Transport.pdf')
    sections = []

    body = m(r'''<p>Applications run in <strong>processes on end systems</strong>. A socket is the application's interface to transport. Identify the destination host and port, then ask what service the application needs: reliability, throughput, timing or security. A client requests service; a server supplies it. In peer-to-peer (P2P) exchanges, one peer can request a chunk in one exchange and supply another chunk in another.</p><p>Transmission Control Protocol (TCP) provides a connection-oriented, reliable ordered byte stream while a connection works. User Datagram Protocol (UDP) supplies connectionless datagrams without built-in delivery or ordering guarantees. Neither ordinary TCP nor UDP guarantees a minimum throughput, a delivery deadline or encryption. Reliable delivery and fast delivery are different requirements.</p><span id="sockets"></span><p>Use the lecture's server model: one UDP socket bound to one local address and port can receive from many clients; a TCP server has one listening socket and a separate accepted socket for each established connection. For \(n\) accepted connections, count \(n+1\) TCP sockets. TCP is a byte stream, so one receive operation need not contain one complete application message. These are concepts; implementation code is retained in the complete edition.</p>''',
        r'''<p>网络应用运行在<strong>端系统的进程</strong>中，socket（套接字）是应用使用传输服务的接口。先确定目的主机和端口，再判断应用需要可靠性、吞吐量、时间保证还是安全性。客户端请求服务，服务器提供服务；在 peer-to-peer（P2P，点对点）交互中，同一节点可以在不同交互里分别请求和提供文件块。</p><p>Transmission Control Protocol（TCP，传输控制协议）面向连接，在连接成功工作时提供可靠、有序字节流；User Datagram Protocol（UDP，用户数据报协议）提供无连接数据报，没有内建的交付、顺序保证。普通 TCP 和 UDP 都不保证最低吞吐量、交付截止时间，也不自带加密。可靠和及时是两类需求。</p><span id="sockets"></span><p>按课件服务器模型，同一本地地址、端口上的一个 UDP socket 可接收多个客户端的数据；TCP 有一个监听 socket，每个已接受连接另有一个连接 socket，\(n\) 个连接共 \(n+1\) 个。TCP 是字节流，一次接收未必对应一条完整应用消息。这里掌握模型，代码细节留在完整版。</p>''')
    body += ex('Transport requirements and server sockets', '传输需求与服务器 socket',
        '<p>An application needs reliable, ordered delivery and a fixed deadline. Does choosing TCP satisfy both? In the lecture model, how many UDP and TCP server sockets serve three clients with three accepted TCP connections? Explain whether a P2P peer can be a client and server.</p>',
        '<p>应用需要可靠、有序交付，并要求固定截止时间。选 TCP 能同时保证两者吗？按课件模型，三个客户端、三个已接受 TCP 连接分别需要多少个 UDP、TCP 服务器 socket？P2P 节点能同时承担客户端和服务器角色吗？</p>',
        '<p>TCP supplies reliable ordered delivery while the connection works, but no fixed deadline. One UDP socket suffices at the specified local endpoint; TCP uses three connection sockets plus one listener, hence four. A P2P peer can request and supply data in different exchanges; the roles still exist.</p>',
        '<p>TCP 在连接成功工作时提供可靠、有序交付，但不保证截止时间。指定本地端点只需一个 UDP socket；TCP 为三个连接 socket 加一个监听 socket，共四个。P2P 节点可在不同交互中请求或提供数据，客户端与服务器角色仍存在。</p>',
        'Adapted from Assignment 1 Q2(ii), Q3 and 21fall practice 3(8); the latter is an unverified completed practice edition.',
        '根据作业 1 Q2(ii)、Q3 与 21fall 整理练习 3(8) 改编；后者为未验证的补全练习版。')
    body += assignment_link(lang, 'a1-q2') + assignment_link(lang, 'a1-q3')
    body += slide(lang, W3, 35, t('TCP and UDP application services', 'TCP 与 UDP 的应用服务'))
    body += slide(lang, W6, 19, t('TCP server socket model', 'TCP 服务器 socket 模型'))
    body += history(lang, '21fall', 5, '3(8)')
    body += quiz('Does reliable TCP delivery guarantee a minimum throughput?', 'TCP 的可靠交付是否保证最低吞吐量？',
        ['No; these are different services.', 'Yes, for every connection.', 'Only if the application uses cookies.'],
        ['不保证，这是不同的服务。', '所有连接都保证。', '使用 Cookie 后保证。'], 0,
        'Reliability is not a minimum-rate or deadline guarantee.', '可靠性不等于最低速率或截止时间保证。')
    sections.append(('apps', '01', t('Application roles and transport services', '应用角色与传输服务'), body))

    body = m(r'''<p>The Hypertext Transfer Protocol (HTTP) uses request and response messages. A request line gives the method, target path and version; headers end at an empty line. A response starts with a version, status code and phrase. <code>Host</code> identifies the server, not the client. <code>User-Agent</code> is a client-reported software description; a server may use it to choose compatible content or a representation. It does not authenticate the client.</p><p>HTTP is stateless: its protocol does not inherently retain a user's sequence of transactions. Cookies can link separate requests to server-side state: the server sends <code>Set-Cookie</code>, the browser later returns <code>Cookie</code>, and a database associates the identifier with purchase records. The records need not be stored in the cookie.</p><p><strong>GET</strong> requests a representation; <strong>HEAD</strong> requests its response headers without the response body. A <code>304 Not Modified</code> response also has no object body. <code>200</code> denotes success and <code>404</code> a missing resource. Do not assume every response contains a body. Use the explicit message boundaries rather than visual line wrapping in the question.</p>''',
        r'''<p>Hypertext Transfer Protocol（HTTP，超文本传输协议）使用请求与响应报文。请求行给出方法、目标路径和版本，首部后以空行结束；响应先给版本、状态码和短语。<code>Host</code> 指服务器，不是客户端地址；<code>User-Agent</code> 是客户端自报的软件信息；服务器可据此选择兼容内容或表示方式，它本身不认证客户端身份。原题中显示折行不等于真实报文边界。</p><p>HTTP 是无状态协议，本身不自动保留用户连续交易的状态。Cookie 可把请求关联到服务器状态：响应发 <code>Set-Cookie</code>，浏览器后续请求回传 <code>Cookie</code>，服务器数据库用标识符找到购买记录。Cookie 可以只放标识符，明细保存在服务器。</p><p>GET 请求资源表示；HEAD 获取对应响应首部而不接收正文；<code>304 Not Modified</code> 也不携带对象正文。<code>200</code> 表示成功，<code>404</code> 表示资源未找到。因此不能把“每个 HTTP 响应都有正文”当作规则。</p>''')
    body += ex('Read the request fields', '按字段读请求',
        '<p>Read this excerpt of the key lines from Assignment 1 Q6. Determine the URL, HTTP version and requested connection type. Can the client IP address be obtained?</p>',
        '<p>读取作业 1 Q6 的关键行摘录，判断 URL、HTTP 版本、请求的连接类型。能否确定客户端 IP 地址？</p>',
        '<p>The URL is <code>http://gaia.cs.umass.edu/cs453/index.html</code>; the version is HTTP/1.1; <code>keep-alive</code> requests persistence. The client IP is absent from this HTTP text. In the full question, <code>User-Agent</code> reports Netscape/7.2; this is software information supplied by the client. A server can associate a later cookie identifier with its database record.</p>',
        '<p>URL 为 <code>http://gaia.cs.umass.edu/cs453/index.html</code>；版本 HTTP/1.1；<code>keep-alive</code> 请求持久连接。所给 HTTP 文本没有客户端 IP。完整原题的 <code>User-Agent</code> 声明 Netscape/7.2，这是客户端报告的软件信息。后续 Cookie 标识符可关联服务器数据库记录。</p>',
        'Assignment 1 Q6, selected original lines; see the full request and source image below.',
        '作业 1 Q6，摘录原题关键行；完整报文与原图见下方。')
    # Keep the excerpt short without silently changing original field values.
    excerpt = '<pre class="protocol"><code>GET /cs453/index.html HTTP/1.1\nHost: gaia.cs.umass.edu\nConnection:keep-alive\n</code></pre>'
    body = body.replace('<div class="problem-statement">', '<div class="problem-statement">' + excerpt, 1)
    body += assignment_link(lang, 'a1-q6')
    body += slide(lang, W3, 56, t('HTTP request message', 'HTTP 请求报文'))
    body += slide(lang, W3, 66, t('Cookie exchange', 'Cookie 交互'))
    body += history(lang, '21fall', 1, '1(2), 1(5)')
    body += quiz('Which statement is correct?', '哪一项正确？',
        ['Every HTTP response has an object body.', 'A HEAD response has no response body.', 'Host gives the client IP address.'],
        ['每个 HTTP 响应都有对象正文。', 'HEAD 响应没有响应正文。', 'Host 给出客户端 IP 地址。'], 1,
        'HEAD omits the response body. A 304 response also carries no object body.', 'HEAD 响应省略正文；304 响应也没有对象正文。')
    sections.append(('http-message', '02', t('HTTP messages, state and cookies', 'HTTP 报文、状态与 Cookie'), body))

    body = m(r'''<p>Count <strong>DNS, connection establishment, request/response and transmission</strong> separately. Write \(D=\sum_i\mathrm{RTT}_i\) for sequential DNS round-trip times and \(R=\mathrm{RTT}_0\) for the host-to-web-server round-trip time (RTT). A new non-persistent connection for one small object costs \(D+2R\): one RTT for connection establishment and one for request/response. A specified non-negligible object transmission time must be added.</p><p>Fetch the base HTML first, then its referenced objects. With \(m\) embedded objects and at most \(c\) parallel non-persistent connections, the equal-RTT batch model gives:</p>\[T=D+2R+2\left\lceil\frac{m}{c}\right\rceil R.\]<p>This assumes \(m\ge0\), positive integer \(c\), one DNS lookup, one server and negligible transmission/processing. Persistence reuses a connection; whether requests are serial or pipelined changes the time. State the scheduling assumption rather than silently choosing it.</p>''',
        r'''<p>HTTP 时延题把 <strong>DNS、建连、请求响应、对象发送</strong>分开计数。设串行 DNS 查询往返时间之和为 \(D=\sum_i\mathrm{RTT}_i\)，主机到 Web 服务器的 Round-Trip Time（RTT，往返时间）为 \(R=\mathrm{RTT}_0\)。新建非持久连接获取一个小对象，需要 \(D+2R\)：建连一个 RTT，请求响应一个。若对象发送时间不能忽略，要另加。</p><p>先拿基础 HTML，再根据其中引用下载对象。\(m\) 个嵌入对象、最多 \(c\) 条并行非持久连接时，等 RTT 分批模型为：</p>\[T=D+2R+2\left\lceil\frac{m}{c}\right\rceil R.\]<p>条件是 \(m\ge0\)、\(c\) 为正整数、一次 DNS、同一服务器，忽略发送和处理时间。持久连接复用已有连接，但串行请求与流水线不同；题目没说明时，应给出假设。</p>''')
    body += ex('Eight embedded objects: count the batches', '八个嵌入对象：先数批次',
        '<p>Assignment 1 Q8 has one base object and eight small embedded objects at the same server. Give the total time for serial non-persistent, five parallel non-persistent and persistent HTTP.</p>',
        '<p>作业 1 Q8：同一服务器上的一个基础对象与八个小嵌入对象。分别计算无并行非持久、五条并行非持久和持久 HTTP 的总时间。</p>',
        r'''<p>One object: \(D+2R\). Serial non-persistent: \(D+2(1+8)R=D+18R\). Five parallel connections: \(\lceil8/5\rceil=2\) batches after the base, hence \(D+2R+4R=D+6R\).</p><p>Persistent with pipelined referenced requests: \(D+3R\), counting establishment, base object and one pipelined batch. Persistent without pipelining: \(D+10R\), counting establishment, the base request and eight serial requests. The original part (c) does not specify pipelining; preserve both interpretations and state which course model is used.</p>''',
        r'''<p>单对象：\(D+2R\)。非持久且无并行：\(D+2(1+8)R=D+18R\)。五条并行时，基础对象之后有 \(\lceil8/5\rceil=2\) 批，所以 \(D+2R+4R=D+6R\)。</p><p>持久连接且引用对象请求流水线发送：\(D+3R\)，分别计建连、基础对象、一次流水请求响应；不用流水线：\(D+10R\)，计建连与九次串行请求响应。原题 (c) 没明确是否流水线，应保留两种解释并声明采用的课件模型。</p>''',
        'Assignment 1 Q8; the connection schedule is an explicit assumption.', '作业 1 Q8；连接调度方式是必须声明的假设。',
        'Small objects, one server, one DNS lookup, negligible object transmission and processing; the base object precedes its references.',
        '对象很小、同一服务器、一次 DNS、忽略对象发送与处理；先收到基础对象，才能获取引用。')
    body += '<div class="interactive"><h3>' + t('Try non-persistent batching', '试算非持久连接分批') + '</h3><p>' + t('After DNS; use the same small-object, equal-RTT assumptions.', 'DNS 完成后，使用相同的小对象、等 RTT 假设。') + '</p><label>' + t('Embedded objects', '嵌入对象数') + ' <input id="objects" type="number" min="0" step="1" value="8"></label><label>' + t('Maximum parallel connections', '最大并行连接数') + ' <input id="connections" type="number" min="1" step="1" value="5"></label><p id="httpcalc" aria-live="polite"></p></div>'
    body += assignment_link(lang, 'a1-q8')
    body += slide(lang, W3, 53, t('Persistent HTTP and pipelining', '持久 HTTP 与流水线'), inline=True)
    sections.append(('http-delay', '03', t('HTTP timing and connection reuse', 'HTTP 时延与连接复用'), body))

    body = m(r'''<p>A cache hit uses a stored object; only misses cross the access link. With hit probability \(h\) and request rate \(\beta\), the external arrival rate is \((1-h)\beta\). Compute the miss delay at that rate, then weight hit and miss response times. Multiplying the original total delay by \(1-h\) misses the queue-load change.</p><p>In Assignment 1 Q7, \(\Delta=L/R_a\) is one object's access-link transmission time, and the supplied queue model is \(d_a=\Delta/(1-\Delta\beta_a)\). It requires \(\Delta\beta_a<1\); a non-positive denominator is not a valid finite-delay result. Use the question's numbers, which replace old labels in its reused figure.</p><p>A conditional GET can validate a stored copy using <code>If-Modified-Since</code>. An unchanged object receives <code>304 Not Modified</code>; a changed object can receive <code>200 OK</code> with its content. Validation still involves an exchange, so distinguish local hit, revalidation and miss in a given timing model.</p>''',
        r'''<p>缓存命中可使用已存对象，只有未命中请求穿过接入链路。命中率 \(h\)、请求率 \(\beta\) 时，外部到达率为 \((1-h)\beta\)。先用新负载算未命中时延，再按命中、未命中概率加权，不能只把原总时延乘未命中率 \(1-h\)。</p><p>作业 Q7 中，\(\Delta=L/R_a\) 是单对象接入链路发送时间，题给模型为 \(d_a=\Delta/(1-\Delta\beta_a)\)，必须满足 \(\Delta\beta_a<1\)。分母非正时不能解释为有限时延。题干参数覆盖重用配图中的旧参数。</p><p>条件 GET 可用 <code>If-Modified-Since</code> 验证旧副本；未修改返回 <code>304 Not Modified</code>，已修改可用 <code>200 OK</code> 返回内容。验证仍有通信过程，题目若区分本地命中、重新验证和未命中，需要分别计时。</p>''')
    body += ex('Assignment 1 Q7: recompute the miss load', '作业 Q7：先更新未命中负载',
        r'<p>Use \(L=850{,}000\,\mathrm{bit}\), \(\beta=16\,\mathrm{s}^{-1}\), \(R_a=15\,\mathrm{Mbit/s}\), Internet delay \(d_I=3\,\mathrm{s}\) and hit probability \(h=0.6\). Find the mean response time without and with caching.</p>',
        r'<p>给定 \(L=850{,}000\,\mathrm{bit}\)、\(\beta=16\,\mathrm{s}^{-1}\)、\(R_a=15\,\mathrm{Mbit/s}\)、互联网时延 \(d_I=3\,\mathrm{s}\)、命中率 \(h=0.6\)，求无缓存与有缓存的平均响应时间。</p>',
        r'''<p>\(\Delta=850000/(15\times10^6)=0.0566667\,\mathrm{s}\). Without caching, \(\rho=\Delta(16)=0.9066667<1\), so \(d_a\approx0.607143\,\mathrm{s}\) and \(T_0\approx3.607143\,\mathrm{s}\).</p><p>With caching, \(\beta_a=0.4(16)=6.4\,\mathrm{s}^{-1}\) and \(\rho_a\approx0.362667<1\). Thus \(d_{a,\mathrm{miss}}\approx0.088912\,\mathrm{s}\). With negligible hit delay, \(\overline T=0.6(0)+0.4(3+0.088912)\approx1.235565\,\mathrm{s}\). Keep unrounded intermediate values.</p>''',
        r'''<p>\(\Delta=850000/(15\times10^6)=0.0566667\,\mathrm{s}\)。无缓存时 \(\rho=\Delta(16)=0.9066667<1\)，故 \(d_a\approx0.607143\,\mathrm{s}\)，\(T_0\approx3.607143\,\mathrm{s}\)。</p><p>有缓存时 \(\beta_a=0.4(16)=6.4\,\mathrm{s}^{-1}\)，\(\rho_a\approx0.362667<1\)，算得未命中接入时延 \(d_{a,\mathrm{miss}}\approx0.088912\,\mathrm{s}\)。忽略命中时延，\(\overline T=0.6(0)+0.4(3+0.088912)\approx1.235565\,\mathrm{s}\)。中间过程保留足够精度。</p>''',
        'Assignment 1 Q7(a)(b), using its stated values rather than old figure labels.', '作业 1 Q7(a)(b)，采用题干数值而非配图旧标注。',
        'Use the supplied queue model; negligible local-network and hit delay. Internet delay is added for misses.',
        '使用题给排队模型；忽略局域网与命中时延；只有未命中加入互联网时延。')
    body += assignment_link(lang, 'a1-q7')
    body += slide(lang, W4, 5, t('Web-cache access-link model', 'Web 缓存接入链路模型'))
    body += slide(lang, W4, 10, t('Conditional GET', '条件 GET'))
    body += quiz(r'With \(h=0.6\) and \(\beta=16\,\mathrm{s}^{-1}\), what request rate crosses the access link?',
        r'\(h=0.6\)、\(\beta=16\,\mathrm{s}^{-1}\) 时，穿过接入链路的请求率是多少？',
        [r'\(6.4\,\mathrm{s}^{-1}\)', r'\(9.6\,\mathrm{s}^{-1}\)', r'\(16\,\mathrm{s}^{-1}\)'],
        [r'\(6.4\,\mathrm{s}^{-1}\)', r'\(9.6\,\mathrm{s}^{-1}\)', r'\(16\,\mathrm{s}^{-1}\)'], 0,
        r'Only misses cross: \((1-h)\beta=0.4\times16=6.4\,\mathrm{s}^{-1}\).',
        r'只有未命中穿过：\((1-h)\beta=0.4\times16=6.4\,\mathrm{s}^{-1}\)。')
    sections.append(('cache', '04', t('Caching and response-time models', '缓存与响应时间模型'), body))

    body = m('''<p>Simple Mail Transfer Protocol (SMTP) pushes mail over TCP. In the lecture's traditional-client path, the sender's user agent submits mail with SMTP, and mail servers relay it using SMTP. A recipient accesses a mailbox with Internet Message Access Protocol (IMAP) or Post Office Protocol version 3 (POP3); webmail uses HTTP between browser and mail service. Server-to-server transfer remains SMTP. Keep submission, relay and access as separate steps.</p><div class="flow" role="img" aria-label="Traditional mail client submits through SMTP, servers relay through SMTP, recipient accesses through IMAP or POP3">Sender client → SMTP → sender mail server → SMTP → recipient mail server → IMAP / POP3 → recipient client<br>Webmail browser ↔ HTTP ↔ mail service</div><p>SMTP envelope commands, such as <code>MAIL FROM</code> and <code>RCPT TO</code>, belong to the transfer dialogue. Message fields such as <code>From</code>, <code>To</code> and <code>Subject</code> are part of the message; the two kinds of information are distinct. A mail server holds a mailbox and can queue outgoing mail, allowing the recipient's personal device to be offline.</p>''',
        '''<p>Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）通过 TCP <strong>推送</strong>邮件。课件传统客户端路径中，发件用户代理用 SMTP 提交，邮件服务器之间继续用 SMTP 传送；收件端通过 Internet Message Access Protocol（IMAP，互联网邮件访问协议）或 Post Office Protocol version 3（POP3，邮局协议第三版）访问邮箱。网页邮件使用浏览器与邮件服务之间的 HTTP，服务器间仍是 SMTP。提交、服务器传送、收取是三个环节。</p><div class="flow" role="img" aria-label="传统客户端通过SMTP提交，服务器以SMTP转送，收件端用IMAP或POP3访问">发件客户端 → SMTP → 发件服务器 → SMTP → 收件服务器 → IMAP / POP3 → 收件客户端<br>网页邮件浏览器 ↔ HTTP ↔ 邮件服务</div><p><code>MAIL FROM</code>、<code>RCPT TO</code> 是传送过程中的信封命令；<code>From</code>、<code>To</code>、<code>Subject</code> 是邮件本身的首部，两者分开。邮件服务器保存邮箱并可排队重试，收件人的个人设备不必一直在线。</p>''')
    body += ex('Identify the mail protocols', '识别邮件各环节的协议',
        '<p>Which protocol submits mail from a traditional client, relays it between mail servers, and accesses the recipient mailbox? What changes at the browser-facing side for webmail? Is SMTP a pull protocol?</p>',
        '<p>传统客户端提交、邮件服务器间转送、收件人访问邮箱分别用什么协议？网页邮件在浏览器一侧有什么变化？SMTP 是拉取协议吗？</p>',
        '<p>Traditional submission and server relay use SMTP over TCP. Mailbox access uses IMAP or POP3. Webmail uses HTTP between browser and service. SMTP pushes mail; mailbox access is a separate operation, so SMTP is not the general retrieval protocol.</p>',
        '<p>传统客户端提交与服务器转送使用 TCP 上的 SMTP；邮箱访问用 IMAP 或 POP3；网页邮件浏览器与服务之间用 HTTP。SMTP 是推送式，访问收件邮箱是另一项操作。</p>',
        'Recalled practice 1(2), 3(2)(3), PDF pp.1 and 3; 21fall practice 3(3)(4), PDF p.4. Completed/adapted practice, not verified original examinations.',
        '回忆整理练习 1(2)、3(2)(3)，PDF 第 1、3 页；21fall 整理练习 3(3)(4)，第 4 页。均为未验证原卷的补全／改编练习。')
    body += slide(lang, W4, 31, t('Mail delivery sequence', '邮件传递过程'))
    body += slide(lang, W4, 43, t('Mail access protocols', '邮件访问协议'))
    body += history(lang, 'recall', 3, '3(2), 3(3)')
    body += quiz('Which statement matches the lecture mail model?', '哪一项符合课件邮件模型？',
        ['SMTP pulls a mailbox into the browser.', 'SMTP pushes mail; webmail uses HTTP at the browser interface.', 'DNS transfers the message body.'],
        ['SMTP 把邮箱拉取到浏览器。', 'SMTP 推送邮件；网页邮件的浏览器接口用 HTTP。', 'DNS 传送邮件正文。'], 1,
        'Submission/relay and mailbox access are distinct; the web interface uses HTTP.', '提交／转送与邮箱访问不同；网页接口使用 HTTP。')
    sections.append(('http-email', '05', t('Email: submission, relay and access', '邮件：提交、转送与访问'), body))

    body = m(r'''<p>The Domain Name System (DNS) is a distributed naming service. A host normally asks its configured <strong>local resolver</strong> first. On a cache miss the resolver may contact root, top-level-domain (TLD) and authoritative servers; root and TLD responses can refer it onward. Caching avoids repeated work. A record's time to live (TTL) limits its cache lifetime, so every lookup need not visit every level.</p><p>A recursive query asks the contacted server to obtain a result; an iterative query allows a referral and leaves the requester to continue. In the course example, host → local resolver is recursive, while the resolver queries the hierarchy iteratively. Small conventional DNS queries normally use UDP to destination port 53; DNS can also use TCP.</p><p>For a resource record <code>(name, value, type, TTL)</code>, the type determines the meaning: <strong>A</strong> maps a name to an IPv4 address; <strong>NS</strong> names an authoritative server; <strong>CNAME</strong> maps an alias to a canonical name; <strong>MX</strong> names a mail server. A server name and its address are different records. Timing depends on which queries actually occur and their cache state.</p>''',
        r'''<p>Domain Name System（DNS，域名系统）是分布式名字服务。主机通常先问配置的<strong>本地解析器</strong>；未命中缓存时，解析器再联系根、Top-Level Domain（TLD，顶级域）和权威服务器，根或 TLD 可返回下一步线索。缓存避免重复查询；Time to Live（TTL，生存时间）限制缓存保存时间，因此每次解析未必走遍所有层级。</p><p>递归查询要求被问的服务器代为取得结果；迭代查询允许返回转介，由请求方继续。课件常见模型是“主机到本地解析器递归，本地解析器向层次结构迭代”。普通小型 DNS 查询通常使用目的端口 53 的 UDP；DNS 也可使用 TCP。</p><p>资源记录 <code>(name, value, type, TTL)</code> 中，type 决定字段含义：A 将名称映射到 IPv4 地址，NS 指明权威名字服务器，CNAME 把别名映射到规范名称，MX 指明邮件服务器名称。服务器名称与地址分属不同记录。时间题按实际发生的查询和缓存状态计数。</p>''')
    body += ex('Three DNS queries and one Web object', '三次 DNS 查询与一个网页对象',
        '<p>The local resolver makes three sequential uncached queries, each with a 10 ms RTT. The Web-server RTT is also 10 ms. A new connection fetches one small HTML object. Find the click-to-object time.</p>',
        '<p>本地解析器依次进行三次未缓存查询，每次 RTT 为 10 ms；Web 服务器 RTT 也是 10 ms。新连接获取一个小 HTML 对象，求点击到收到对象的时间。</p>',
        r'<p>DNS: \(D=3(10)=30\,\mathrm{ms}\). New-connection HTTP: \(2\mathrm{RTT}_0=20\,\mathrm{ms}\). Therefore \(T=50\,\mathrm{ms}\). A cached answer or different query path changes \(D\); three queries are a condition of this question.</p>',
        r'<p>DNS：\(D=3(10)=30\,\mathrm{ms}\)。新连接 HTTP：\(2\mathrm{RTT}_0=20\,\mathrm{ms}\)。因此 \(T=50\,\mathrm{ms}\)。缓存或查询路径改变时，\(D\) 也改变；三次查询是本题条件。</p>',
        'Recalled practice Q6, PDF p.7; 21fall practice Q6, PDF p.8. Their completed models are not authenticated originals.',
        '回忆整理练习 Q6，PDF 第 7 页；21fall 整理练习 Q6，第 8 页。补全模型不等于已验证历史原卷。',
        'Empty relevant caches; sequential external queries; negligible local-network, transmission and processing delays; no TLS, closing or embedded objects.',
        '相关缓存初始为空，外部查询串行；忽略局域网、发送、处理时延；不计 TLS、关闭连接与嵌入对象。')
    body += slide(lang, W5, 16, t('Iterative DNS through a local resolver', '本地解析器的迭代 DNS 查询'), inline=True)
    body += slide(lang, W5, 20, t('DNS resource records', 'DNS 资源记录'))
    body += history(lang, 'recall', 7, 'Q6')
    body += quiz('With no cached answer, which DNS server does the host normally ask first?', '没有缓存答案时，主机通常先问谁？',
        ['Its configured local resolver.', 'Any authoritative server at random.', 'A root server in every implementation.'],
        ['配置的本地解析器。', '随机一个权威服务器。', '所有实现都直接问根服务器。'], 0,
        'The host asks its local resolver; that resolver may query other servers or use its own cache.', '主机先问本地解析器；解析器可查其他服务器或使用自身缓存。')
    sections.append(('dns', '06', t('DNS roles, records and timing', 'DNS 角色、记录与时延'), body))

    body = m(r'''<p>Let \(F\) be file size in bits, \(N\) the number of recipients, \(u_s\) server upload rate and \(d_{\min}=\min_i d_i\) the slowest recipient's download rate. In client-server distribution, the server uploads all \(NF\) bits and every client receives \(F\), so:</p>\[D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}.\]<p>A lower bound must be accompanied by an achievable allocation when the question asks for a minimum. In the ideal P2P model, peers can immediately redistribute received data. The server injects one copy, the slowest peer receives one copy, and aggregate upload delivers all copies. Let \(u_i\) be the upload rate of peer \(i\):</p>\[D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_{i=1}^{N}u_i}\right\}.\]<p>These models assume positive capacities, continuous fluid-rate allocation, peers remaining online, no further core bottleneck and negligible overhead/propagation. P2P sharing does not remove the server-injection or slow-download bound. Assignment 1 Q9 asks about client-server distribution; P2P is retained because the supplied historical practice explicitly asks for it.</p>''',
        r'''<p>设文件大小 \(F\) 比特，接收方数 \(N\)，服务器上传 \(u_s\)，最慢客户端下载 \(d_{\min}=\min_i d_i\)。客户端—服务器分发中，服务器必须上传全部 \(NF\) 比特，每个客户端还要收到一份 \(F\)，所以：</p>\[D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}.\]<p>题目要求最短时间时，给下界之外，还要说明有可达到的分配。理想 P2P 中，节点收到数据即可转发：服务器至少注入一份，最慢节点至少下载一份，服务器与节点的合计上传必须送完全部副本。令 \(u_i\) 为节点 \(i\) 的上传速率：</p>\[D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_{i=1}^{N}u_i}\right\}.\]<p>条件是容量为正、可连续分配速率、节点持续在线，核心无其他瓶颈，忽略开销与传播。P2P 不消除服务器注入和最慢下载这两个限制。作业 Q9 考 C/S，历史整理练习另有 P2P，两个模型都保留。</p>''')
    body += ex('Q9: construct the two optimal schedules', 'Q9：构造两种可达调度',
        r'<p>For client-server distribution, under \(u_s/N\le d_{\min}\) and \(u_s/N\ge d_{\min}\), construct schedules attaining \(NF/u_s\) and \(F/d_{\min}\), respectively. Conclude the general optimum.</p>',
        r'<p>客户端—服务器分发中，分别在 \(u_s/N\le d_{\min}\) 和 \(u_s/N\ge d_{\min}\) 时构造达到 \(NF/u_s\)、\(F/d_{\min}\) 的调度，并得出一般最优值。</p>',
        r'''<p><strong>(a)</strong> Allocate each client \(r_i=u_s/N\). Then \(r_i\le d_{\min}\le d_i\), \(\sum_i r_i=u_s\), and all finish in \(F/(u_s/N)=NF/u_s\).</p><p><strong>(b)</strong> Allocate each client \(r_i=d_{\min}\). Then \(r_i\le d_i\), \(\sum_i r_i=Nd_{\min}\le u_s\), and all finish in \(F/d_{\min}\).</p><p><strong>(c)</strong> These conditions cover all cases, and each schedule attains the larger of the two unavoidable bounds. Hence the maximum is the minimum achievable time.</p>''',
        r'''<p><strong>(a)</strong> 每个客户端分配 \(r_i=u_s/N\)。有 \(r_i\le d_{\min}\le d_i\)，且 \(\sum_i r_i=u_s\)，所有客户端在 \(F/(u_s/N)=NF/u_s\) 后完成。</p><p><strong>(b)</strong> 每个分配 \(r_i=d_{\min}\)。有 \(r_i\le d_i\)，合计 \(\sum_i r_i=Nd_{\min}\le u_s\)，所有客户端在 \(F/d_{\min}\) 后完成。</p><p><strong>(c)</strong> 两种条件覆盖全部情况，构造分别达到两个必要下界中的较大者，因此最大下界就是可达的最短时间。</p>''',
        'Assignment 1 Q9(a)(b)(c), with its ideal fluid allocation model.', '作业 1 Q9(a)(b)(c)，采用原题理想流体分配模型。')
    body += ex('Historical practice: compare C/S and P2P', '历史整理练习：比较 C/S 与 P2P',
        r'<p>Use \(F=30\,\mathrm{Gbit}\), \(N=1000\), \(u_s=30\,\mathrm{Mbit/s}\), each \(d_i=2\,\mathrm{Mbit/s}\) and \(u_i=300\,\mathrm{kbit/s}\). Calculate both ideal distribution times.</p>',
        r'<p>给定 \(F=30\,\mathrm{Gbit}\)、\(N=1000\)、\(u_s=30\,\mathrm{Mbit/s}\)，每个 \(d_i=2\,\mathrm{Mbit/s}\)、\(u_i=300\,\mathrm{kbit/s}\)，计算两种理想分发时间。</p>',
        r'<p>C/S bounds: \(NF/u_s=10^6\,\mathrm{s}\) and \(F/d_{\min}=15000\,\mathrm{s}\), so \(D_{\mathrm{CS}}=10^6\,\mathrm{s}\). P2P bounds are \(1000\,\mathrm{s}\), \(15000\,\mathrm{s}\) and \(30\times10^{12}/(330\times10^6)\approx90909.1\,\mathrm{s}\). Thus \(D_{\mathrm{P2P}}\approx90909.1\,\mathrm{s}\). Upload rates sum to \(30+1000(0.3)=330\,\mathrm{Mbit/s}\).</p>',
        r'<p>C/S 下界：\(NF/u_s=10^6\,\mathrm{s}\)、\(F/d_{\min}=15000\,\mathrm{s}\)，故 \(D_{\mathrm{CS}}=10^6\,\mathrm{s}\)。P2P 三下界为 \(1000\,\mathrm{s}\)、\(15000\,\mathrm{s}\)、\(30\times10^{12}/(330\times10^6)\approx90909.1\,\mathrm{s}\)，故 \(D_{\mathrm{P2P}}\approx90909.1\,\mathrm{s}\)。上传总容量为 \(30+1000(0.3)=330\,\mathrm{Mbit/s}\)。</p>',
        'Recalled practice Q5 (PDF p.6) and 21fall practice Q5 (PDF p.7); shared completed-practice data, not independent evidence of repeated original exams.',
        '回忆整理练习 Q5（PDF 第 6 页）及 21fall 整理练习 Q5（第 7 页）；题目重合，不视为两次独立原卷出现。',
        'Use the ideal fluid assumptions above and decimal units.', '使用上面的理想流体条件与十进制单位。')
    body += assignment_link(lang, 'a1-q9')
    body += slide(lang, W5, 36, t('P2P distribution lower bounds', 'P2P 分发下界'), inline=True)
    body += history(lang, 'recall', 6, 'Q5')
    body += quiz(r'Why does the P2P model contain \(F/u_s\)?', r'P2P 模型为什么包含 \(F/u_s\)？',
        ['The server must inject at least one complete copy.', 'The server must upload every copy alone.', 'Every peer has unlimited download capacity.'],
        ['服务器至少要向系统注入完整的一份。', '服务器必须独自上传所有副本。', '每个节点下载容量无限。'], 0,
        'Peers cannot redistribute information that has not yet entered their system.', '还没从服务器进入系统的数据，节点无法凭空转发。')
    sections.append(('distribution', '07', t('File distribution: bounds and schedules', '文件分发：下界与调度'), body))

    from exam_focus_streaming import build as build_streaming
    sections.extend(build_streaming(lang))
    return sections
