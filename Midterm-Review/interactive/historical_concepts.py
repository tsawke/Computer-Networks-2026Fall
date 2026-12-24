"""Item-by-item concept questions from the two supplied completed midterm editions.

The supplied PDFs are study editions, not verified original examinations. Keep
their numbering and options, and preserve out-of-scope items as labelled records.
Numerical stop-and-wait and SR-window questions are in historical calculations.
"""

from copy import deepcopy


def _bi(en, zh):
    return {'en-US': en, 'zh-CN': zh}


def _choices(en, zh):
    def wrap(items):
        return '<ol type="A">' + ''.join('<li>' + s + '</li>' for s in items) + '</ol>'
    return _bi(wrap(en), wrap(zh))


def records():
    out = []

    def add(exam, number, page, chapter, title, question, solution, *, star=False,
            scope='in', conditions=None, lecture=None):
        ident = exam + '-q' + number.replace('(', '-').replace(')', '')
        relation = _bi(
            'Faithful restatement of this supplied study-edition item. The source marks it with a star as completed or adapted content. No new numerical conditions are added here.' if star else
            'Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.',
            '忠实重述所提供整理练习版的本小题。原题带星号，表示内容经过补全或改编；此处未另加数值条件。' if star else
            '忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。')
        item = dict(id=ident, exam=exam, number=number, source_keys=[number], page=page, scope=scope,
                    chapter=chapter, title=title, question=question, solution=solution,
                    conditions=conditions or _bi('', ''), relation=relation,
                    lecture=lecture or _bi('', ''))
        out.append(item)
        return item

    def copy_item(source, exam, number, page, *, star=False):
        return add(exam, number, page, source['chapter'], deepcopy(source['title']),
                   deepcopy(source['question']), deepcopy(source['solution']),
                   scope=source['scope'], conditions=deepcopy(source['conditions']),
                   lecture=deepcopy(source['lecture']), star=star)

    udp = add('recall', '1(1)', 1, 'application',
        _bi('UDP timing guarantees', 'UDP 的时延保证'),
        _bi('<p>True or false: UDP provides timing guarantees to applications.</p>',
            '<p>判断正误：UDP 向应用提供时延保证。</p>'),
        _bi('<p><strong>False.</strong> User Datagram Protocol (UDP) does not guarantee a delivery deadline, delivery itself, or a minimum throughput. Small protocol overhead can help some applications, but it does not guarantee when a packet arrives.</p>',
            '<p><strong>错误。</strong>User Datagram Protocol（UDP，用户数据报协议）不保证交付截止时间、成功交付或最低吞吐量。协议开销小可能有利于某些应用，但不能据此保证分组何时到达。</p>'),
        lecture=_bi('Week3-Application(1).pdf, physical PDF page 35.',
                    'Week3-Application(1).pdf，PDF 物理第 35 页。'))

    smtp = add('recall', '1(2)', 1, 'application',
        _bi('SMTP direction', 'SMTP 的传输方向'),
        _bi('<p>True or false: SMTP is a pull protocol.</p>',
            '<p>判断正误：SMTP 是拉取式协议。</p>'),
        _bi('<p><strong>False.</strong> Simple Mail Transfer Protocol (SMTP) pushes mail toward the receiving mail server. Post Office Protocol Version 3 (POP3) and Internet Message Access Protocol (IMAP) let a traditional recipient client access mail at its server. A webmail browser uses Hypertext Transfer Protocol (HTTP) to communicate with the webmail service.</p>',
            '<p><strong>错误。</strong>Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）以推送（push）方式传递邮件。传统收件客户端通过 Post Office Protocol Version 3（POP3，邮局协议第 3 版）或 Internet Message Access Protocol（IMAP，互联网邮件访问协议）访问邮件；网页邮箱的浏览器通过 Hypertext Transfer Protocol（HTTP，超文本传输协议）与网页邮件服务通信。</p>'),
        lecture=_bi('Week4-Application(1).pdf, physical PDF pages 43 and 47.',
                    'Week4-Application(1).pdf，PDF 物理第 43、47 页。'))

    internet = add('recall', '1(3)', 1, 'introduction',
        _bi('A network of networks', '网络的网络'),
        _bi('<p>True or false: The Internet is a network of networks.</p>',
            '<p>判断正误：互联网是由多个网络互联构成的网络。</p>'),
        _bi('<p><strong>True.</strong> The Internet interconnects separately managed networks, including access networks and Internet service provider (ISP) networks. An end-to-end path can cross several of them.</p>',
            '<p><strong>正确。</strong>互联网把分别管理的网络互联起来，其中包括接入网络和 Internet Service Provider（ISP，互联网服务提供商）的网络。一条端到端路径可以经过多个这样的网络。</p>'))

    overhead_options = _choices([
        'It always has very low link utilization.',
        'Packet headers and per-packet processing consume resources.',
        'Its propagation delay is determined by the packet length.',
        'It cannot connect heterogeneous end systems.'
    ], [
        '链路利用率总是很低。', '分组首部和逐包处理消耗资源。',
        '传播时延由分组长度决定。', '无法连接异构端系统。'
    ])
    overhead = add('recall', '2(1)', 2, 'introduction',
        _bi('Packet-switching overhead', '分组交换的开销'),
        _bi('<p>Which of the following is an overhead associated with packet switching? Choose one.</p>' + overhead_options['en-US'],
            '<p>以下哪一项属于分组交换（packet switching）本身会引入的开销？单选。</p>' + overhead_options['zh-CN']),
        _bi(r'<p><strong>B: packet headers and per-packet processing consume resources.</strong> Headers use link capacity, and a switch must process packets. Link utilization depends on offered traffic; it is not always low. Propagation delay is \(d/s\), determined by distance \(d\) and propagation speed \(s\). Packet length instead affects transmission time \(L/R\). Packet switching can interconnect heterogeneous end systems.</p>',
            r'<p><strong>B：分组首部和逐包处理消耗资源。</strong>首部（header）占用链路容量，交换设备还要处理每个分组。链路利用率取决于流量，并非总是很低。传播时延（propagation delay）为 \(d/s\)，由距离 \(d\) 和传播速度 \(s\) 决定；分组长度影响的是发送时延（transmission delay）\(L/R\)。分组交换可以连接异构端系统。</p>'), star=True)

    layers_options = _choices([
        'The transport layer is the fourth layer.',
        'The transport layer provides host-to-host, rather than process-to-process, logical communication.',
        'TCP is connection-oriented; UDP is connectionless.',
        'TCP implements flow and congestion control; UDP itself implements neither.'
    ], [
        '传输层是第 4 层。',
        '传输层提供主机到主机、而非进程到进程的逻辑通信。',
        'TCP 面向连接，UDP 无连接。',
        'TCP 实现流量控制和拥塞控制；UDP 本身都不实现。'
    ])
    layers = add('recall', '2(2)', 2, 'transport',
        _bi('Layer numbering and communication endpoints', '层号与通信端点'),
        _bi('<p>Which statement is incorrect? Count the five Internet layers upward from the physical layer.</p>' + layers_options['en-US'],
            '<p>下列哪一项错误？五层模型从物理层向上计数。</p>' + layers_options['zh-CN']),
        _bi('<p><strong>B is incorrect.</strong> The network layer provides logical host-to-host communication; the transport layer extends it to process-to-process communication using ports and multiplexing/demultiplexing. From bottom to top, the layers are physical (1), link (2), network (3), transport (4), and application (5).</p><p>Transmission Control Protocol (TCP) is connection-oriented and includes flow and congestion control. UDP is connectionless and does not itself implement those controls. These service-level properties appear before the Section 3.4 cutoff; detailed TCP control algorithms are outside this midterm scope.</p>',
            '<p><strong>B 错误。</strong>网络层（network layer）提供主机到主机（host-to-host）的逻辑通信；传输层（transport layer）利用端口和多路复用／分解，将服务扩展到进程到进程（process-to-process）。五层自下而上为物理层 1、链路层 2、网络层 3、传输层 4、应用层 5。</p><p>Transmission Control Protocol（TCP，传输控制协议）面向连接，并提供流量控制与拥塞控制；UDP 无连接，本身不实现这两类控制。这些服务概览在第 3.4 节截止前已出现；TCP 控制算法的具体机制在本次范围外。</p>'), star=True)

    protocol = add('recall', '3(1)', 3, 'introduction',
        _bi('Definition of a protocol', '协议的定义'),
        _bi('<p>State the two main parts of the definition of a protocol given in the lectures.</p>',
            '<p>写出课件中协议（protocol）定义的两个主要部分。</p>'),
        _bi('<p><strong>(1) The format and order of messages exchanged between network entities. (2) The actions taken when messages are sent or received, or when other events occur.</strong> A complete answer specifies both the messages and what participants do in response; listing message formats alone is incomplete.</p>',
            '<p><strong>第一，网络实体之间交换报文的格式和顺序；第二，发送或接收报文、或发生其他事件时采取的动作。</strong>答题要同时包含“交换什么报文、按什么顺序”和“相应采取什么动作”，只写报文格式不完整。</p>'),
        lecture=_bi('Week1-Introduction.pdf, physical PDF page 38.',
                    'Week1-Introduction.pdf，PDF 物理第 38 页。'))

    email = add('recall', '3(2)', 3, 'application',
        _bi('Mail submission and access', '邮件提交与访问'),
        _bi('<p>Which application-layer protocols are used for (a) submitting a message from the sender\'s user agent to the sender\'s mail service and (b) accessing messages at the recipient\'s mail service? Include both traditional email clients and webmail, as shown in the lectures.</p>',
            '<p>哪些应用层协议用于：(a) 发件用户代理向发件邮件服务提交邮件；(b) 收件用户代理访问收件邮件服务中的邮件？按课件同时考虑传统邮件客户端与网页邮件。</p>'),
        _bi('<table><thead><tr><th>Operation</th><th>Traditional client</th><th>Webmail browser</th></tr></thead><tbody><tr><td>(a) Submit mail</td><td>SMTP</td><td>HTTP</td></tr><tr><td>(b) Access received mail</td><td>POP3 or IMAP</td><td>HTTP</td></tr></tbody></table><p>Simple Mail Transfer Protocol (SMTP) transfers mail; Post Office Protocol Version 3 (POP3) and Internet Message Access Protocol (IMAP) provide mail access; Hypertext Transfer Protocol (HTTP) connects a browser to webmail. Mail-server-to-mail-server transfer uses SMTP in both models. Identify which two entities communicate before choosing the protocol.</p>',
            '<table><thead><tr><th>操作</th><th>传统邮件客户端</th><th>网页邮箱浏览器</th></tr></thead><tbody><tr><td>(a) 提交邮件</td><td>SMTP</td><td>HTTP</td></tr><tr><td>(b) 访问收件</td><td>POP3 或 IMAP</td><td>HTTP</td></tr></tbody></table><p>Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）负责邮件传递；Post Office Protocol Version 3（POP3，邮局协议第 3 版）和 Internet Message Access Protocol（IMAP，互联网邮件访问协议）负责邮件访问；Hypertext Transfer Protocol（HTTP，超文本传输协议）用于浏览器与网页邮箱交互。两种模型的邮件服务器之间都使用 SMTP。先分清通信的两端，再选协议。</p>'),
        lecture=_bi('Week4-Application(1).pdf, physical PDF pages 43 and 47.',
                    'Week4-Application(1).pdf，PDF 物理第 43、47 页。'))

    dns_transport = add('recall', '3(3)', 3, 'application',
        _bi('Transports used by DNS and SMTP', 'DNS 与 SMTP 使用的传输协议'),
        _bi('<p>Name the usual transport for a small conventional DNS query and the transport for SMTP, in that order.</p>',
            '<p>依次写出普通小型 DNS 查询通常使用的传输协议，以及 SMTP 使用的传输协议。</p>'),
        _bi('<p><strong>UDP; TCP.</strong> A small conventional Domain Name System (DNS) query usually uses User Datagram Protocol (UDP). Simple Mail Transfer Protocol (SMTP) uses Transmission Control Protocol (TCP). DNS also supports TCP, so preserve the question\'s restriction to a small conventional query.</p>',
            '<p><strong>UDP；TCP。</strong>普通小型 Domain Name System（DNS，域名系统）查询通常使用 User Datagram Protocol（UDP，用户数据报协议）；Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）使用 Transmission Control Protocol（TCP，传输控制协议）。DNS 也支持 TCP，答题要保留“普通小型查询、通常使用”的条件。</p>'),
        conditions=_bi('The first blank concerns a small conventional DNS query.',
                       '第一空限定普通小型 DNS 查询。'))

    cdn = add('recall', '3(4)', 3, 'application',
        _bi('CDN placement strategies', 'CDN 的部署策略'),
        _bi('<p>Name the two CDN server-placement strategies taught in the lectures.</p>',
            '<p>写出课件中的两种 CDN 服务器部署策略。</p>'),
        _bi('<p><strong>Enter deep; bring home.</strong> A content distribution network (CDN) stores and serves copies at distributed sites. Enter deep places servers inside many access networks, close to users. Bring home places fewer, larger clusters at Internet exchange points (IXPs). Compare where servers are placed and how many sites are used.</p>',
            '<p><strong>Enter deep（深入接入网络）；bring home（集中部署于交换点）。</strong>Content Distribution Network（CDN，内容分发网络）在不同地点存储并提供内容副本。Enter deep 把服务器放到许多接入网络内部，靠近用户；bring home 在 Internet Exchange Point（IXP，互联网交换点）部署较少的大型集群。重点区别是部署位置与分散程度。</p>'),
        lecture=_bi('Week5-Application.pdf, physical PDF page 57.',
                    'Week5-Application.pdf，PDF 物理第 57 页。'))

    control = add('recall', '3(5)', 3, 'transport',
        _bi('Congestion control and flow control: scope boundary', '拥塞控制与流量控制：范围边界'),
        _bi('<p>Whose sending rate does congestion control reduce when the network is overloaded? For flow control, whose transmission is limited, and whose receive buffer is protected?</p>',
            '<p>网络过载时，拥塞控制降低谁的发送速率？对于流量控制，谁的发送受到限制，保护的是谁的接收缓冲区？</p>'),
        _bi('<p><strong>Congestion control reduces the sender\'s rate when the network is overloaded. Flow control limits the sender to protect the receiver\'s receive buffer.</strong> They address different constraints: the network and the receiving endpoint.</p><p><strong>Scope:</strong> the pre-cutoff slides explicitly include the congestion-control service description and name flow control. Keep that overview. Detailed receive-window operation and TCP window calculations belong to the later TCP section and are not added to this midterm. The supplied key discusses the receiver-advertised window; that detail is outside the required review here.</p>',
            '<p><strong>拥塞控制（congestion control）在网络过载时降低发送方的速率；流量控制（flow control）限制发送方的发送，保护接收方的接收缓冲区（receive buffer）。</strong>两者关注的约束分别来自网络和接收端。</p><p><strong>范围：</strong>截止前课件明确介绍了拥塞控制的服务含义，并列出流量控制名称，保留这一概览。接收窗口的详细运行及 TCP 窗口计算属于后续 TCP 章节，本次不增加为必学要求。配套整理答案提到接收方通告窗口，该细节在此仅标为范围外参考。</p>'), scope='mixed',
        lecture=_bi('Week3-Application(1).pdf, physical PDF page 35; Week6-Transport.pdf, physical PDF page 32 (service overview only).',
                    'Week3-Application(1).pdf，PDF 物理第 35 页；Week6-Transport.pdf，PDF 物理第 32 页（仅服务概览）。'))

    pdu = add('recall', '3(6)', 4, 'introduction',
        _bi('Encapsulation data units', '封装的数据单位'),
        _bi('<p>Using the generic terms in the lecture\'s encapsulation diagram, name the protocol data units at the application, transport, network and link layers, in that order.</p>',
            '<p>使用课件封装图中的通用术语，依次写出应用层、传输层、网络层、链路层的协议数据单元名称。</p>'),
        _bi('<p><strong>Message; segment; datagram; frame.</strong> These are the generic protocol data unit (PDU) names in the lecture diagram, in the requested top-to-bottom order. In a more specific discussion, UDP data is also called a UDP datagram; preserve the generic terminology requested by this question.</p>',
            '<p><strong>Message（报文）；segment（报文段）；datagram（数据报）；frame（帧）。</strong>这是课件封装图中的 Protocol Data Unit（PDU，协议数据单元）通用名称，按题目要求自上而下排列。具体讨论 UDP 时也会使用“UDP datagram”，本题按课件通用图填写。</p>'),
        lecture=_bi('Week2-Introduction 3.pdf, physical PDF page 41.',
                    'Week2-Introduction 3.pdf，PDF 物理第 41 页。'))

    rdt = add('recall', '3(7)', 4, 'transport',
        _bi('Reliable-transfer mechanisms', '可靠传输机制'),
        _bi('<p>In the lecture\'s reliable-data-transfer protocols, which mechanisms (a) detect bit errors, (b) tell the sender that a packet was received correctly, and (c) recover from a lost data packet or ACK in rdt3.0?</p>',
            '<p>在课件的可靠数据传输协议中，哪些机制用于：(a) 检测比特错误；(b) 告诉发送方分组已正确接收；(c) 在 rdt3.0 中从数据包或 ACK 丢失中恢复？</p>'),
        _bi('<p><strong>(a) Checksum. (b) Acknowledgment (ACK). (c) Timeout and retransmission.</strong> Reliable data transfer (rdt) uses a checksum to detect errors and feedback to report successful reception. If the expected ACK does not arrive, the sender\'s timer expires and it retransmits. A sequence number lets the receiver recognize a retransmitted duplicate and avoid delivering it twice. A checksum alone does not recover lost packets.</p>',
            '<p><strong>(a) Checksum（校验和）；(b) acknowledgment（ACK，确认）；(c) timeout and retransmission（超时与重传）。</strong>Reliable Data Transfer（rdt，可靠数据传输）用校验和检测错误，用确认反馈正确接收；等待的 ACK 未到，发送方计时器超时后重传。Sequence number（序列号）帮助接收方识别重复分组，避免重复交付。只做校验和检测无法恢复已经丢失的分组。</p>'))

    dash = add('recall', '3(8)', 4, 'application',
        _bi('Adaptive HTTP streaming', 'HTTP 自适应流媒体'),
        _bi('<p>Which HTTP-based adaptive streaming technique lets clients select among encoding rates as available bandwidth changes?</p>',
            '<p>哪种基于 HTTP 的自适应流媒体技术，允许客户端随可用带宽变化选择编码码率？</p>'),
        _bi('<p><strong>DASH: Dynamic Adaptive Streaming over HTTP.</strong> The server stores chunks encoded at several rates. The client consults a manifest, measures available bandwidth, and requests an appropriate encoded version for each chunk. It can change the chosen rate as conditions change. HTTP stands for Hypertext Transfer Protocol.</p>',
            '<p><strong>DASH：Dynamic Adaptive Streaming over HTTP（基于 HTTP 的动态自适应流）。</strong>服务器把视频分成块，并保存不同编码码率的版本。客户端查看清单（manifest），根据可用带宽为每个块请求合适版本；网络条件变化时可调整码率。HTTP 的全称为 Hypertext Transfer Protocol（超文本传输协议）。</p>'),
        lecture=_bi('Week5-Application.pdf, physical PDF page 52.',
                    'Week5-Application.pdf，PDF 物理第 52 页。'))

    add('recall', '3(9)', 4, 'transport',
        _bi('TCP connection demultiplexing', 'TCP 连接的分用'),
        _bi('<p>Which four fields does TCP use to demultiplex an incoming segment to the socket for an established connection?</p>',
            '<p>TCP 使用哪四个字段，将收到的报文段分解到已建立连接对应的 socket？</p>'),
        _bi('<p><strong>Source IP address, source port number, destination IP address, destination port number.</strong> Transmission Control Protocol (TCP) uses this four-tuple to identify an established connection. Internet Protocol (IP) addresses identify hosts; ports distinguish transport endpoints within hosts. Using only the destination port cannot distinguish all accepted connections at a server.</p>',
            '<p><strong>源 IP 地址、源端口号、目的 IP 地址、目的端口号。</strong>Transmission Control Protocol（TCP，传输控制协议）通过这四元组（four-tuple）识别已建立连接。Internet Protocol（IP，互联网协议）地址标识主机，端口区分主机内的传输端点；仅凭目的端口无法区分服务器上的所有已接受连接。</p>'), star=True,
        lecture=_bi('Week6-Transport.pdf, physical PDF page 50.',
                    'Week6-Transport.pdf，PDF 物理第 50 页。'))

    add('21fall', '1(1)', 1, 'introduction',
        _bi('A server is an end system', '服务器也是端系统'),
        _bi('<p>True or false: A web server is an end system.</p>',
            '<p>判断正误：Web 服务器是端系统。</p>'),
        _bi('<p><strong>True.</strong> A web server is a host running an application at the network edge. End system includes servers as well as user devices; the term does not mean only the requesting client.</p>',
            '<p><strong>正确。</strong>Web 服务器是在网络边缘运行应用程序的主机。端系统（end system）包括服务器和用户设备，这个词的范围包含通信双方。</p>'))

    add('21fall', '1(2)', 1, 'application',
        _bi('Stateless HTTP', 'HTTP 无状态'),
        _bi('<p>True or false: HTTP is a stateless protocol.</p>',
            '<p>判断正误：HTTP 是无状态协议。</p>'),
        _bi('<p><strong>True.</strong> Hypertext Transfer Protocol (HTTP) does not inherently require the server to retain the history of a client\'s prior requests. Cookies and server-side records can associate requests with application state. A website can therefore remember a shopping cart while using stateless HTTP.</p>',
            '<p><strong>正确。</strong>Hypertext Transfer Protocol（HTTP，超文本传输协议）本身不要求服务器保留客户端先前请求的历史。Cookie 和服务器记录可把多个请求关联到应用状态（application state），所以网站可以在使用无状态 HTTP 的同时记住购物车。</p>'))
    copy_item(smtp, '21fall', '1(3)', 1)
    copy_item(udp, '21fall', '1(4)', 1)

    add('21fall', '1(5)', 1, 'application',
        _bi('HTTP responses without a body', '没有正文的 HTTP 响应'),
        _bi('<p>True or false: Every HTTP response contains a message body.</p>',
            '<p>判断正误：每条 HTTP 响应都包含报文正文。</p>'),
        _bi('<p><strong>False.</strong> A response to a HEAD request has no message body. A <code>304 Not Modified</code> response is another example. Hypertext Transfer Protocol (HTTP) response headers and a response body are distinct parts; the body is not present in every response.</p>',
            '<p><strong>错误。</strong>HEAD 请求的响应没有报文正文（message body）；<code>304 Not Modified</code> 响应也是例子。Hypertext Transfer Protocol（HTTP，超文本传输协议）的响应首部与响应正文是不同部分，并非每种响应都带正文。</p>'))

    add('21fall', '1(6)', 1, 'transport',
        _bi('TCP sequence and ACK fields — outside scope', 'TCP 序号与 ACK 字段——范围外'),
        _bi('<p>True or false: A sends B a TCP segment with sequence number 20 and 8 data bytes. The ACK field in this same A-to-B segment must be 28.</p>',
            '<p>判断正误：A 向 B 发送 TCP 段，序号为 20，含 8 字节数据。同一个 A 到 B 的段中，ACK 字段必为 28。</p>'),
        _bi(r'<p><strong>Outside the Section 3.4 cutoff: detailed TCP byte-sequence and acknowledgment semantics.</strong></p><p>Reference answer: <strong>false.</strong> In Transmission Control Protocol (TCP), the acknowledgment (ACK) field in A\(\to\)B describes the next byte A expects from B, so A&#39;s outgoing sequence number does not determine it. Under a separate assumption that B has received all A&#39;s bytes through 27 and no later bytes, B&#39;s reply would acknowledge byte 28. That is a field in B\(\to\)A, not necessarily the field in the original A\(\to\)B segment.</p>',
            r'<p><strong>范围外：本题考查第 3.4 节之后 TCP 的字节序号与确认语义。</strong></p><p>参考答案：<strong>错误。</strong>Transmission Control Protocol（TCP，传输控制协议）在 A\(\to\)B 报文段中的 acknowledgment（ACK，确认）字段，描述 A 期待从 B 收到的下一字节，因此不能由 A 当前发送的序号推出。如果另外假设 B 已收到 A 截至字节 27 的全部数据，且没有更多后续字节，那么 B 回复 A 的确认号才为 28；那是 B\(\to\)A 的报文段；原 A\(\to\)B 段的确认字段仍须根据反向数据判断。</p>'), scope='out')

    add('21fall', '1(7)', 1, 'application',
        _bi('Local DNS caching', '本地 DNS 缓存'),
        _bi('<p>True or false: Local DNS servers do not use caching.</p>',
            '<p>判断正误：本地 DNS 服务器不使用缓存。</p>'),
        _bi('<p><strong>False.</strong> A local Domain Name System (DNS) resolver caches useful records for their Time To Live (TTL). A valid cached answer can avoid repeating upstream queries and reduce response time. An empty-cache timing question explicitly removes that benefit at the start.</p>',
            '<p><strong>错误。</strong>本地 Domain Name System（DNS，域名系统）解析器会在 Time To Live（TTL，生存时间）有效期内缓存记录。有效缓存可减少上游查询和响应时间。题目明确“缓存初始为空”时，计算首次查询就要按这个条件处理。</p>'))
    copy_item(internet, '21fall', '1(8)', 1)

    local_options = _choices([
        '202.120.66.68 (default DNS)', '11.2.8.6 (TLD DNS)',
        '202.113.16.10 (authoritative DNS)', 'Any one, with no preference.'
    ], [
        '202.120.66.68（默认 DNS）', '11.2.8.6（顶级域 DNS）',
        '202.113.16.10（权威 DNS）', '任意一个，没有先后之分。'
    ])
    add('21fall', '2(1)', 2, 'application',
        _bi('Which DNS server is queried first?', '先查询哪台 DNS 服务器？'),
        _bi('<p>A host needs to resolve <code>www.computernetwork.com</code> and has no cached answer. Its configured local DNS server is <code>202.120.66.68</code>; the TLD server is <code>11.2.8.6</code>; the authoritative server is <code>202.113.16.10</code>. Which server does the host query first?</p>' + local_options['en-US'],
            '<p>主机需要解析 <code>www.computernetwork.com</code>，且没有缓存答案。配置的本地 DNS 为 <code>202.120.66.68</code>，顶级域服务器为 <code>11.2.8.6</code>，权威服务器为 <code>202.113.16.10</code>。主机首先查询哪一个？</p>' + local_options['zh-CN']),
        _bi('<p><strong>A: 202.120.66.68, the configured local DNS resolver.</strong> In this Domain Name System (DNS) model, the host asks its local resolver. The resolver then obtains the answer from its cache or through the hierarchy, including the Top-Level Domain (TLD) and authoritative servers as needed. Distinguish the host\'s first query from the resolver\'s later upstream queries.</p>',
            '<p><strong>A：202.120.66.68，即配置的本地 DNS 解析器。</strong>在题目的 Domain Name System（DNS，域名系统）模型中，主机先问本地解析器，再由解析器根据缓存或层次体系找到答案，按需要查询 Top-Level Domain（TLD，顶级域）和权威服务器。要区分“主机先问谁”和“解析器随后向上游问谁”。</p>'))
    copy_item(overhead, '21fall', '2(2)', 2)
    copy_item(layers, '21fall', '2(3)', 2)

    seq_options = _choices(['100', '120', '140', '160'], ['100', '120', '140', '160'])
    add('21fall', '2(5)', 3, 'transport',
        _bi('TCP cumulative byte acknowledgment — outside scope', 'TCP 字节累计确认——范围外'),
        _bi(r'<p>A sends three TCP data segments: \(\mathrm{SEQ}=92\) with 8 bytes, \(\mathrm{SEQ}=100\) with 20 bytes, and \(\mathrm{SEQ}=120\) with 40 bytes. SYN and FIN are not set. B has received all preceding bytes and receives the segments in order. What cumulative acknowledgment number does B use after receiving the third segment?</p>' + seq_options['en-US'],
            r'<p>A 发送三个 TCP 数据段：\(\mathrm{SEQ}=92\)、8 字节；\(\mathrm{SEQ}=100\)、20 字节；\(\mathrm{SEQ}=120\)、40 字节，SYN 和 FIN 均未置位。B 已收到所有更早字节，并依序收到这三个段。收到第三段后，B 的累计确认号应为多少？</p>' + seq_options['zh-CN']),
        _bi(r'<p><strong>Outside scope: detailed Transmission Control Protocol (TCP) byte numbering is in the later TCP section.</strong> Reference answer: <strong>D, 160.</strong> The segments contain bytes 92–99, 100–119, and 120–159. An acknowledgment (ACK) gives the next expected byte, so \(\mathrm{ACK}=120+40=160\). The stated absence of SYN (synchronize) and FIN (finish) flags avoids an extra sequence-space contribution from those control flags.</p>',
            r'<p><strong>范围外：Transmission Control Protocol（TCP，传输控制协议）的具体字节编号属于后续 TCP 章节。</strong>参考答案：<strong>D，160。</strong>三段依次含字节 92–99、100–119、120–159；acknowledgment（ACK，确认）表示下一个期待字节，所以 \(\mathrm{ACK}=120+40=160\)。题设说明 SYN（synchronize，同步）与 FIN（finish，结束）标志未置位，避免这两个控制标志额外占用序号空间。</p>'),
        star=True, scope='out',
        conditions=_bi('All preceding bytes have arrived; the three segments arrive in order; SYN and FIN are not set.',
                       '所有更早字节已到达；三段依序到达；SYN 和 FIN 均未置位。'))

    copy_item(protocol, '21fall', '3(1)', 4)
    copy_item(pdu, '21fall', '3(2)', 4)
    copy_item(dns_transport, '21fall', '3(3)', 4)
    copy_item(email, '21fall', '3(4)', 4)
    copy_item(rdt, '21fall', '3(5)', 4)
    copy_item(dash, '21fall', '3(6)', 5)
    copy_item(cdn, '21fall', '3(7)', 5)

    add('21fall', '3(8)', 5, 'transport',
        _bi('Count UDP and TCP server sockets', '计算 UDP 与 TCP 服务器的 socket 数量'),
        _bi(r'<p>Use the server models in the lectures. A UDP server receives datagrams from \(n\) clients at one local IP address and port. What is the minimum number of server sockets needed? A TCP server maintains \(n\) accepted connections and one welcoming (listening) socket. How many server sockets does it have?</p>',
            r'<p>采用课件中的服务器模型。UDP 服务器在同一本地 IP 地址和端口接收 \(n\) 个客户端的数据报，最少需要多少个服务器 socket？TCP 服务器维护 \(n\) 个已接受连接及一个 welcoming（监听）socket，共有多少个服务器 socket？</p>'),
        _bi(r'<p><strong>UDP: \(1\). TCP: \(n+1\).</strong> In the stated User Datagram Protocol (UDP) model, one socket bound to the same local Internet Protocol (IP) address and port can receive datagrams from all clients. The Transmission Control Protocol (TCP) server has one listening socket plus a separate accepted connection socket for each of its \(n\) established connections. Count the listener as well as the accepted sockets.</p>',
            r'<p><strong>UDP：\(1\) 个；TCP：\(n+1\) 个。</strong>按题设 User Datagram Protocol（UDP，用户数据报协议）模型，一个绑定于同一本地 Internet Protocol（IP，互联网协议）地址和端口的 socket（套接字）可接收全部客户端的数据报。Transmission Control Protocol（TCP，传输控制协议）服务器有一个监听 socket，另有 \(n\) 个已接受连接各自的连接 socket。计数时要把监听 socket 算进去。</p>'),
        conditions=_bi('The count follows the specified lecture server model and a single local UDP address/port.',
                       '按题设课件服务器模型计数；UDP 限定同一本地地址和端口。'))
    copy_item(control, '21fall', '3(9)', 5)

    assert len(out) == 35
    assert len({q['id'] for q in out}) == len(out)
    return out
