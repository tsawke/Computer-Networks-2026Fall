"""Independently checked numerical questions from the supplied midterm practice PDFs.

These are completed/adapted practice editions, not authenticated original exams.
Formula strings are raw strings so LaTeX commands survive Python parsing.
"""
from html import escape


def pair(en, zh):
    return {'en-US': en, 'zh-CN': zh}


def record(exam, number, page, chapter, title, question, solution,
           conditions=None, relation=None, scope='in', source_keys=None, lecture=None):
    return dict(id=f'{exam}-q{number.replace("(", "-").replace(")", "")}',
                exam=exam, number=number, page=page, chapter=chapter, title=title,
                question=question, solution=solution, conditions=conditions or pair('', ''),
                relation=relation or pair('Faithful restatement of the supplied practice question; no additional numerical assumptions.',
                                         '忠实重述所给练习题；未另增数值条件。'),
                scope=scope, source_keys=source_keys or [number], lecture=lecture or pair('', ''))


def stop_wait(exam, number, page):
    return record(exam, number, page, 'transport',
        pair('Stop-and-wait: find packet length from utilization', '停等：由利用率反求分组长度'),
        pair(r'<p>A loss-free stop-and-wait sender has rate \(R=800\,\mathrm{kbit/s}\) and one-way propagation delay \(d=3\,\mathrm{ms}\). Which packet length gives sender utilization \(U=40\%\)?</p><p>A. 240 bytes; B. 400 bytes; C. 480 bytes; D. 800 bytes.</p>',
             r'<p>无丢失的停等（stop-and-wait）发送方速率为 \(R=800\,\mathrm{kbit/s}\)，单程传播时延 \(d=3\,\mathrm{ms}\)。哪一分组长度使发送方利用率（sender utilization）为 \(U=40\%\)？</p><p>A. 240 字节；B. 400 字节；C. 480 字节；D. 800 字节。</p>'),
        pair(r'<p><strong>B: 400 bytes.</strong> Let \(x=L/R\) be the packet transmission time. The sender transmits for \(x\) in a cycle lasting \(x+2d\):</p>\[U=\frac{L/R}{L/R+2d},\qquad L=\frac{U}{1-U}(2d)R.\]\[L=\frac{0.4}{0.6}\times0.006\,\mathrm{s}\times800000\,\mathrm{bit/s}=3200\,\mathrm{bit}=400\,\mathrm{bytes}.\]<p>Check: transmission takes 4 ms, round-trip propagation takes 6 ms, and \(4/(4+6)=0.4\). Round-trip time (RTT) here excludes the data serialization already counted separately. Convert bits to bytes by dividing by 8.</p>',
             r'<p><strong>B：400 字节。</strong> 设每包发送时延（transmission delay）为 \(x=L/R\)。一个循环中发送方工作 \(x\)，其余时间等待数据和确认往返传播，共 \(x+2d\)：</p>\[U=\frac{L/R}{L/R+2d},\qquad L=\frac{U}{1-U}(2d)R.\]\[L=\frac{0.4}{0.6}\times0.006\,\mathrm{s}\times800000\,\mathrm{bit/s}=3200\,\mathrm{bit}=400\,\mathrm{bytes}.\]<p>复核：每包发送 4 ms，往返传播 6 ms，因此 \(4/(4+6)=0.4\)。这里往返时间（Round-Trip Time，RTT）指往返传播，数据发送时延已单独计算；比特（bit）换成字节（byte）要除以 8。</p>'),
        conditions=pair('The receiver immediately sends an acknowledgment (ACK); the sender always has data and sends the next packet immediately upon ACK arrival. Ignore ACK transmission time, processing and queueing. Use decimal kbit/s.',
                        '接收方立即发送确认（Acknowledgment，ACK）；发送方始终有数据，收到确认立即发下一包。忽略 ACK 发送、处理与排队时延；速率采用十进制。'),
        relation=pair('Starred completed/adapted item. The supplied editorial record says these stop-and-wait parameters were newly assigned; they are not recovered original-exam values.',
                      '原资料星号补全／改编题。配套编辑记录明确说明这些停等参数为新拟，不能当作找回的历史原题数值。'),
        lecture=pair('Week7-Transport(1).pdf, physical PDF pp. 33–36: stop-and-wait performance.', 'Week7-Transport(1).pdf，PDF 物理第 33–36 页：停等性能。'))


def sr_window():
    return record('21fall', '2(4)', 3, 'transport',
        pair('Selective Repeat: safe sequence-number window', '选择重传：安全窗口大小'),
        pair(r'<p>Selective Repeat (SR) uses 5-bit sequence numbers and equal-sized sender and receiver windows. What is the largest safe window?</p><p>A. 15; B. 16; C. 31; D. 32.</p>',
             r'<p>选择重传（Selective Repeat，SR）使用 5 位序号，发送窗口与接收窗口等大。最大安全窗口是多少？</p><p>A. 15；B. 16；C. 31；D. 32。</p>'),
        pair(r'<p><strong>B: 16 packets.</strong> Five bits provide \(M=2^5=32\) sequence numbers. With equal sender and receiver windows \(W\), SR requires enough sequence space for both a current window and the preceding window of possible duplicates:</p>\[2W\le M,\qquad W_{\max}=\frac{32}{2}=16.\]<p>A larger window lets an old retransmission after sequence-number wraparound appear to be new data. The limit is half the sequence space, not the largest representable sequence number.</p>',
             r'<p><strong>B：16 个分组。</strong> 5 位共有 \(M=2^5=32\) 个序号。两端窗口均为 \(W\) 时，SR 的序号空间必须能区分当前接收窗口与可能重传的上一窗口：</p>\[2W\le M,\qquad W_{\max}=\frac{32}{2}=16.\]<p>窗口过大会使序号回绕（sequence-number wraparound）后的旧重传被误认成新数据。限制是序号空间的一半，不能直接取最大序号值 31。</p>'),
        conditions=pair('The sender and receiver windows have the same size; sequence numbers are reused modulo 32.', '发送窗口与接收窗口等大，序号按模 32 循环使用。'),
        lecture=pair('Week7-Transport(1).pdf, physical PDF pp. 44–48: SR and sequence-number ambiguity.', 'Week7-Transport(1).pdf，PDF 物理第 44–48 页：SR 与序号歧义。'))


def delay_schedule(prop, slow):
    """Store-and-forward schedule in milliseconds, including each link's busy time."""
    tx = [24, 48 if slow else 12, 6]
    proc = 3 if slow else 0
    available = [0, 0, 0]
    rows = []
    for packet in range(1, 5):
        arrival = 0
        intervals = []
        for link, duration in enumerate(tx):
            ready = arrival + (proc if link else 0)
            start = max(ready, available[link])
            end = start + duration
            available[link] = end
            arrival = end + prop
            intervals.append((start, end))
        rows.append((packet, intervals, arrival))
    return rows


def delay_table(prop, slow, zh):
    labels = ['分组', '链路 1 发送', '链路 2 发送', '链路 3 发送', 'B 收全'] if zh else ['Packet', 'Link 1 sends', 'Link 2 sends', 'Link 3 sends', 'B receives all bits']
    heads = ''.join(f'<th>{escape(x)}</th>' for x in labels)
    rows = ''
    for packet, intervals, arrival in delay_schedule(prop, slow):
        cells = [str(packet)] + [f'{a}–{b}' for a, b in intervals] + [str(arrival)]
        rows += '<tr>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>'
    return f'<table><thead><tr>{heads}</tr></thead><tbody>{rows}</tbody></table>'


def store_forward(exam, sub):
    prop = 3 if exam == 'recall' else 2
    page = 5 if exam == 'recall' else 6
    slow = sub == 2
    first = 93 if slow else 51
    if exam == '21fall':
        first -= 3
    stride = 48 if slow else 24
    total = first + 3 * stride
    return record(exam, f'4({sub})', page, 'introduction',
        pair(f'Store-and-forward with unequal links: part {sub}', f'不等速链路存储转发：第 {sub} 问'),
        pair(fr'<p>A sends a 6 kB file as four equal 1500-byte packets to B over three store-and-forward links. Every link has propagation delay \({prop}\,\mathrm{{ms}}\). The original rates are \(R_1=500\,\mathrm{{kbit/s}},R_2=1\,\mathrm{{Mbit/s}},R_3=2\,\mathrm{{Mbit/s}}\).</p>' +
             (r'<p>Ignore processing delay. Find the total file delivery time.</p>' if not slow else r'<p>Now set \(R_2=250\,\mathrm{kbit/s}\). Each of the two switches processes every packet for 3 ms before forwarding. Find the new total delivery time.</p>'),
             fr'<p>A 将 6 kB 文件分成四个等长的 1500 字节分组，经三条存储转发（store-and-forward）链路发给 B。每条链路传播时延均为 \({prop}\,\mathrm{{ms}}\)，原速率为 \(R_1=500\,\mathrm{{kbit/s}},R_2=1\,\mathrm{{Mbit/s}},R_3=2\,\mathrm{{Mbit/s}}\)。</p>' +
             (r'<p>忽略处理时延，求整个文件的到达时间。</p>' if not slow else r'<p>现设 \(R_2=250\,\mathrm{kbit/s}\)，两台交换机每次均先收齐分组，再处理 3 ms，之后向下一链路发送。求新的总时间。</p>')),
        pair(fr'<p><strong>{total} ms.</strong> Use decimal units: \(L=1500\times8=12000\,\mathrm{{bit}}\), and \(6000/1500=4\) packets. The link transmission times are ' + ('24, 48 and 6 ms.' if slow else '24, 12 and 6 ms.') +
             r' At each switch, the next transmission starts only after both packet preparation and link availability:</p>\[t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).\]<p>Add that link’s transmission time, then its propagation time to obtain the next full-packet arrival. All entries below are in milliseconds; intervals show transmission, excluding propagation.</p>' + delay_table(prop, slow, False) +
             fr'\[T_{{\mathrm{{first}}}}=24+{48 if slow else 12}+6+3\times{prop}' + (r'+2\times3' if slow else '') + fr'={first}\,\mathrm{{ms}}.\]\[T={first}+(4-1)\times{stride}={total}\,\mathrm{{ms}}.\]' +
             ('<p>The middle link is the bottleneck. In this particular model its 48 ms transmission time exceeds the other link and processing times, and preparation overlaps earlier transmissions; the schedule confirms a 48 ms completion interval.</p>' if slow else '<p>The first link is the bottleneck. The schedule confirms a 24 ms interval between later completions.</p>') +
             '<p>The equal-rate formula cannot be substituted directly. Multiplying one packet’s full path time by four would discard the pipeline overlap. The recalled version uses 3 ms propagation per link; the 2021 Fall-based version uses 2 ms, so their answers differ by 3 ms.</p>',
             fr'<p><strong>{total} ms。</strong> 十进制单位下，\(L=1500\times8=12000\,\mathrm{{bit}}\)，文件共有 \(6000/1500=4\) 包。三条链路每包发送时延依次为' + ('24、48、6 ms。' if slow else '24、12、6 ms。') +
             r'每次向下一链路发送，必须同时满足“整包已收到且处理完”和“链路已空闲”：</p>\[t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).\]<p>再加本链路发送时延与传播时延，得到下一处整包到达时刻。下表全部以 ms 为单位，区间只表示发送，不包含传播。</p>' + delay_table(prop, slow, True) +
             fr'\[T_{{\mathrm{{first}}}}=24+{48 if slow else 12}+6+3\times{prop}' + (r'+2\times3' if slow else '') + fr'={first}\,\mathrm{{ms}}.\]\[T={first}+(4-1)\times{stride}={total}\,\mathrm{{ms}}.\]' +
             ('<p>中间链路成为瓶颈（bottleneck）。本模型中它每包需 48 ms，比其他发送和处理时间都长；准备过程允许与前包发送重叠，上表核实了后续到达间隔为 48 ms。</p>' if slow else '<p>第一条链路为瓶颈（bottleneck），上表核实后续分组每隔 24 ms 到达。</p>') +
             '<p>不能直接套等速链路公式，也不能把单包全程时间乘以四，否则会漏掉流水线（pipelining）的并行。回忆版每段传播是 3 ms，21fall 练习版是 2 ms；两版最终答案因此相差 3 ms。</p>'),
        conditions=pair('Each switch receives the whole packet before processing and forwarding. Ignore headers and other traffic. Different links operate simultaneously; processing a packet may overlap transmission of an earlier packet. Measure from A’s first transmitted bit to B’s last received bit. Decimal kB = 1000 bytes.',
                        '收全整包后才处理并转发；忽略首部和其他流量。不同链路可同时发送，处理当前包可与发送更早的包重叠。从 A 发出首比特计时，至 B 收到末比特结束；1 kB = 1000 字节。'),
        relation=pair('The supplied practice edition normalizes file/packet units and explicitly completes the processing model. The recalled propagation value is retained in that edition. This solution adds no numerical assumptions.',
                      '所给整理版已规范文件／分组单位并补齐处理模型；回忆版保留其每段 3 ms 的传播值。本解答未另加数值假设。'),
        lecture=pair('Week1-Introduction.pdf physical PDF p. 64; Week2-Introduction 3.pdf physical PDF pp. 21–28: store-and-forward and delay.', 'Week1-Introduction.pdf，PDF 物理第 64 页；Week2-Introduction 3.pdf，PDF 物理第 21–28 页：存储转发与时延。'))


def distribution(exam, sub):
    page = 6 if exam == 'recall' else 7
    return record(exam, f'5({sub})', page, 'application',
        pair('Client-server file distribution' if sub == 1 else 'Peer-to-peer file distribution', '客户端—服务器文件分发' if sub == 1 else '对等网络文件分发'),
        pair(r'<p>Distribute a file \(F=30\,\mathrm{Gbit}\) to \(N=1000\) peers. The server upload rate is \(u_s=30\,\mathrm{Mbit/s}\). Each peer has download rate \(d_i=2\,\mathrm{Mbit/s}\) and upload rate \(u_i=300\,\mathrm{kbit/s}\).</p>' +
             ('<p>Find the minimum client-server distribution time.</p>' if sub == 1 else '<p>Find the minimum peer-to-peer (P2P) distribution time. Show all lower bounds before taking their maximum.</p>'),
             r'<p>将 \(F=30\,\mathrm{Gbit}\) 文件分发给 \(N=1000\) 个节点。服务器上传速率 \(u_s=30\,\mathrm{Mbit/s}\)；每个节点下载速率 \(d_i=2\,\mathrm{Mbit/s}\)，上传速率 \(u_i=300\,\mathrm{kbit/s}\)。</p>' +
             ('<p>求客户端—服务器（client-server，C/S）模式的最小分发时间。</p>' if sub == 1 else '<p>求对等网络（Peer-to-Peer，P2P）模式的最小分发时间，先列全部下界，再取最大值。</p>')),
        (pair(r'<p>The server must upload \(N\) copies, and every client must download one full copy. These give independent lower bounds:</p>\[\frac{NF}{u_s}=\frac{1000\times30\times10^9}{30\times10^6}=1000000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=\frac{30\times10^9}{2\times10^6}=15000\,\mathrm{s}.\]\[D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}=1000000\,\mathrm{s}\approx277.78\,\mathrm{h}.\]<p>The server upload is limiting. Under the ideal model, give each of the 1000 clients 0.03 Mbit/s, well below its 2 Mbit/s download limit; all finish in 1,000,000 s. Peer upload is unused in this model. The file is already measured in bits, so no multiplication by 8 is needed.</p>',
              r'<p>服务器必须上传 \(N\) 份完整文件，每个客户端还必须下载一份，因此有两个独立下界：</p>\[\frac{NF}{u_s}=\frac{1000\times30\times10^9}{30\times10^6}=1000000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=\frac{30\times10^9}{2\times10^6}=15000\,\mathrm{s}.\]\[D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}=1000000\,\mathrm{s}\approx277.78\,\mathrm{h}.\]<p>瓶颈为服务器上传。理想模型下，可给 1000 个客户端各分配 0.03 Mbit/s，低于各自 2 Mbit/s 下载限制，全部在 1,000,000 s 完成，说明该下界可达到。此模式不使用节点上传能力。文件单位已是比特，不需要乘 8。</p>') if sub == 1 else
         pair(r'<p>Three independent requirements give three lower bounds: the server uploads at least one complete copy; every peer downloads a copy; and server plus peers upload \(NF\) bits in total.</p>\[\frac{F}{u_s}=1000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=15000\,\mathrm{s}.\]\[u_s+\sum_{i=1}^{N}u_i=30+1000\times0.3=330\,\mathrm{Mbit/s}.\]\[\frac{NF}{u_s+\sum_i u_i}=\frac{1000\times30\times10^9}{330\times10^6}\approx90909.09\,\mathrm{s}.\]\[D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_i u_i}\right\}\approx90909.1\,\mathrm{s}\approx25.25\,\mathrm{h}.\]<p>The aggregate upload bound dominates. These bounds are attainable in the stated ideal fluid model; real packet scheduling, protocol overhead and peers leaving can increase the time. Add upload capacities in the denominator; each peer’s download rate gives a separate bound.</p>',
              r'<p>三个下界分别来自：服务器至少上传一份完整文件；每个节点至少下载一份；服务器与节点合计上传 \(NF\) 比特。</p>\[\frac{F}{u_s}=1000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=15000\,\mathrm{s}.\]\[u_s+\sum_{i=1}^{N}u_i=30+1000\times0.3=330\,\mathrm{Mbit/s}.\]\[\frac{NF}{u_s+\sum_i u_i}=\frac{1000\times30\times10^9}{330\times10^6}\approx90909.09\,\mathrm{s}.\]\[D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_i u_i}\right\}\approx90909.1\,\mathrm{s}\approx25.25\,\mathrm{h}.\]<p>限制来自总上传能力。题设理想流体模型（ideal fluid model）允许达到这些下界；实际分组调度、协议开销和节点离线可能使耗时增加。分母相加的是上传速率；每个节点的下载速率形成另一独立下界。</p>')),
        conditions=pair('Use the ideal fluid model. All peers stay online and may redistribute data immediately upon receipt. The network core is not a bottleneck. Ignore overhead and propagation. Decimal bit-rate units.',
                        '采用理想流体模型；全部节点持续在线，数据收到即可转发。网络核心不是瓶颈，忽略协议开销与传播；单位采用十进制。'),
        relation=pair('The supplied edition normalizes the file unit and upload/download directions. Both supplied papers use the same parameters and model; this is not independent evidence of exam frequency.',
                      '所给整理版已规范文件单位和上传／下载方向。两份资料参数与模型相同，不能据此当作两次独立真实考试的出现频率。'),
        lecture=pair('Week5-Application.pdf, physical PDF pp. 33–37: file-distribution bounds.', 'Week5-Application.pdf，PDF 物理第 33–37 页：文件分发下界。'))


def dns_http(exam):
    return record(exam, '6', 7 if exam == 'recall' else 8, 'application',
        pair('Empty-cache DNS followed by one HTTP object', '空缓存 DNS 与单对象 HTTP'),
        pair(r'<p>H requests <code>http://www.abc.com/index.html</code>. H asks its local resolver recursively; that resolver then makes three sequential iterative queries to the root, <code>.com</code> top-level domain (TLD) and <code>abc.com</code> authoritative servers. Each external Domain Name System (DNS) query has round-trip time (RTT) 10 ms. The H-to-web-server RTT is also 10 ms.</p><p>Starting at the click, find the time until the one HTML object is received. Show the DNS and Hypertext Transfer Protocol (HTTP) components separately.</p>',
             r'<p>H 请求 <code>http://www.abc.com/index.html</code>。H 向本地解析器递归查询（recursive query）；本地解析器再依次向根、<code>.com</code> 顶级域（Top-Level Domain，TLD）和 <code>abc.com</code> 权威服务器进行三次串行迭代查询（iterative query）。每次外部域名系统（Domain Name System，DNS）查询往返时间（Round-Trip Time，RTT）均为 10 ms；H 到网页服务器的 RTT 也为 10 ms。</p><p>从点击到收到唯一的 HTML 对象需多久？分别列 DNS 与超文本传输协议（Hypertext Transfer Protocol，HTTP）部分。</p>'),
        pair(r'<p><strong>50 ms.</strong> The three external DNS exchanges are sequential, costing \(3\times10=30\,\mathrm{ms}\). A new Transmission Control Protocol (TCP) connection costs one web RTT; the HTTP request and object response cost one more web RTT under the stated negligible-transmission model.</p><table><thead><tr><th>Stage</th><th>Duration</th><th>Completion from click</th></tr></thead><tbody><tr><td>Root query</td><td>10 ms</td><td>10 ms</td></tr><tr><td>.com TLD query</td><td>10 ms</td><td>20 ms</td></tr><tr><td>Authoritative query</td><td>10 ms</td><td>30 ms</td></tr><tr><td>TCP connection setup</td><td>10 ms</td><td>40 ms</td></tr><tr><td>HTTP request and object response</td><td>10 ms</td><td>50 ms</td></tr></tbody></table>\[T=T_{\mathrm{DNS}}+T_{\mathrm{HTTP}}=3(10)+2(10)=50\,\mathrm{ms}.\]<p>The local recursive request does not add another RTT here because local-LAN delay is explicitly ignored. “Recursive from H” and “iterative from the resolver” describe different legs. No embedded objects require extra exchanges. A DNS cache hit or an already open connection would change the initial conditions.</p>',
             r'<p><strong>50 ms。</strong> 三次外部 DNS 交互串行进行，耗时 \(3\times10=30\,\mathrm{ms}\)。新建传输控制协议（Transmission Control Protocol，TCP）连接耗费一个网页 RTT；按忽略对象发送时延的模型，随后 HTTP 请求到对象响应再用一个网页 RTT。</p><table><thead><tr><th>阶段</th><th>耗时</th><th>从点击起完成时刻</th></tr></thead><tbody><tr><td>根查询</td><td>10 ms</td><td>10 ms</td></tr><tr><td>.com 顶级域查询</td><td>10 ms</td><td>20 ms</td></tr><tr><td>权威查询</td><td>10 ms</td><td>30 ms</td></tr><tr><td>TCP 建连</td><td>10 ms</td><td>40 ms</td></tr><tr><td>HTTP 请求与对象响应</td><td>10 ms</td><td>50 ms</td></tr></tbody></table>\[T=T_{\mathrm{DNS}}+T_{\mathrm{HTTP}}=3(10)+2(10)=50\,\mathrm{ms}.\]<p>本地递归请求无需再加一个 RTT，因为题目明确忽略局域网（Local Area Network，LAN）时延。“H 递归查询”与“本地解析器迭代查询”说的是不同两段。此题没有嵌入对象；DNS 命中缓存或已建立连接都会改变题设。</p>'),
        conditions=pair('All relevant caches start empty. Use a new TCP connection and HTTP/1.1 to fetch one HTML object without embedded objects. Ignore local-LAN, processing and transmission delay. Exclude Transport Layer Security (TLS) and TCP closing.',
                        '所有相关缓存初始为空；新建 TCP 连接并用 HTTP/1.1 获取一个无嵌入对象的 HTML 文件。忽略局域网、处理和发送时延，不计传输层安全（Transport Layer Security，TLS）与 TCP 关闭。'),
        relation=pair('The supplied completed edition explicitly defines the DNS hierarchy, initial caches and ignored delays. Both papers use the same model and values.',
                      '所给补全版明确了 DNS 层次、初始缓存和忽略时延；两份题目的模型与数值相同。'),
        lecture=pair('Week3-Application(1).pdf, physical PDF pp. 50–53: HTTP timing; Week4-Application(1).pdf, physical PDF pp. 57, 61–64: DNS hierarchy and queries.',
                     'Week3-Application(1).pdf，PDF 物理第 50–53 页：HTTP 计时；Week4-Application(1).pdf，PDF 物理第 57、61–64 页：DNS 层次与查询。'))


def reno(exam):
    return record(exam, '7', 8 if exam == 'recall' else 9, 'transport',
        pair('Historical extension: simplified TCP Reno growth', '历史拓展：简化 TCP Reno 增长模型'),
        pair(r'<p><strong>Beyond this midterm’s Section 3.4 cutoff.</strong> Use the original plot and its supplied simplified round-based model. The congestion window \(cwnd\) is shown at the start of each round in maximum segment size (MSS) units; each round lasts one round-trip time (RTT). Initially the slow-start threshold is \(ssthresh=32\). Below the threshold, slow start doubles the window up to the threshold; at or above it, congestion avoidance adds 1 MSS per round. Three duplicate ACKs halve both the window and threshold. A timeout sets the threshold to half the pre-loss window and resets the window to 1. Assume a full flight and ignore fast-recovery transients.</p><ol><li>Identify slow-start growth intervals, including their endpoint rounds.</li><li>Identify congestion-avoidance growth intervals.</li><li>What loss signal occurs at the end of round 16?</li><li>What is the threshold during round 18?</li></ol>',
             r'<p><strong>超出本次截至 3.4 的范围。</strong> 按原页曲线及其简化逐轮模型作答。拥塞窗口（congestion window，\(cwnd\)）是每轮开始时的值，以最大报文段长度（Maximum Segment Size，MSS）为单位，每轮持续一个往返时间（Round-Trip Time，RTT）。初始慢启动阈值（slow-start threshold）\(ssthresh=32\)。低于阈值时慢启动（slow start）每轮倍增至阈值；达到或超过阈值时拥塞避免（congestion avoidance）每轮加 1 MSS。三个重复确认使窗口和阈值减半；超时则阈值取丢包前窗口一半、窗口重置为 1。发送窗口已用满，忽略快速恢复瞬态。</p><ol><li>列出慢启动增长区间，包含端点轮次。</li><li>列出拥塞避免增长区间。</li><li>第 16 轮末出现何种丢包信号？</li><li>第 18 轮阈值是多少？</li></ol>'),
        pair(r'<p><strong>Optional reference only.</strong> (1) Slow-start growth is rounds 1–6 and 23–26: the plotted values are \(1,2,4,8,16,32\) and \(1,2,4,8\). (2) Congestion-avoidance growth is rounds 6–16 and 17–22, adding 1 per round. Round 6 is a shared endpoint of growth intervals, not two rules applied simultaneously. (3) Three duplicate ACKs follow round 16, because the window drops from 42 to 21 rather than to 1. (4) \(ssthresh=42/2=21\,\mathrm{MSS}\) during round 18.</p><p>The later drop from 26 to 1 follows a timeout after round 22; its new threshold is \(26/2=13\). These statements use the normalized curve in this completed practice edition. Keep the detailed Reno model in the backup material.</p>',
             r'<p><strong>仅作可选参考。</strong>(1) 慢启动增长区间是第 1–6 与 23–26 轮，对应 \(1,2,4,8,16,32\) 和 \(1,2,4,8\)。(2) 拥塞避免增长区间是第 6–16 与 17–22 轮，每轮加 1；第 6 轮是两段增长的共同端点，不表示同时执行两种规则。(3) 第 16 轮后是三个重复 ACK，因为窗口从 42 减为 21，而非重置为 1。(4) 第 18 轮 \(ssthresh=42/2=21\,\mathrm{MSS}\)。</p><p>第 22 轮后的 26 到 1 是超时，新阈值为 \(26/2=13\)。以上只针对本补全练习版的规范化曲线；详细 Reno 模型保留在备份范围。</p>'),
        relation=pair('Starred historical-topic extension. The supplied editorial record says the Reno curve was reconstructed to be consistent with this explicit model. It is not an authenticated historical curve or a reason to expand the current cutoff.',
                      '原资料星号历史拓展题。配套编辑记录说明 Reno 曲线为配合明示模型而重建；既不是已核实历史曲线，也不据此扩大当前考试范围。'),
        scope='out', source_keys=[f'7({i})' for i in range(1, 5)])


GBN_ROWS = [
    (0, '—', 'D0', '—'), (1, '—', 'D1', 'ACK0'),
    (2, 'ACK0', 'D2', 'ACK1'), (3, 'ACK1', 'D3', 'ACK2*'),
    (4, '—', 'D4', 'ACK3'), (5, 'ACK3', 'D5', 'ACK4'),
    (6, 'ACK4', 'D6', 'ACK5*'), (7, '—', '—', 'ACK6'),
    (8, 'ACK6', '—', '—')]
SR_ROWS = [
    (0, '—', 'D0', '—'), (1, '—', 'D1', 'ACK0'),
    (2, 'ACK0', 'D2', 'ACK1'), (3, 'ACK1', 'D3', 'ACK2*'),
    (4, '—', 'D4', 'ACK3'), (5, 'ACK3', 'D5', 'ACK4'),
    (6, 'ACK4', '—', 'ACK5*'), (7, '—', 'D2R', '—'),
    (8, '—', '—', 'ACK2'), (9, 'ACK2', 'D6', '—'),
    (10, '—', 'D5R', 'ACK6'), (11, 'ACK6', '—', 'ACK5'),
    (12, 'ACK5', '—', '—')]


def trace_table(rows, zh):
    labels = ['时刻', 'A 收到 ACK', 'A 发送数据', 'B 发出 ACK'] if zh else ['Time', 'ACK arrives at A', 'A sends data', 'B sends ACK']
    head = ''.join(f'<th>{x}</th>' for x in labels)
    body = ''.join('<tr>' + ''.join(f'<td>{escape(str(x))}</td>' for x in row) + '</tr>' for row in rows)
    return f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def traces(exam):
    question = pair(r'<p>A sends exactly packets 0–6 to B. Compare Go-Back-N (GBN) and Selective Repeat (SR). Draw both timelines, label data, acknowledgments (ACKs), losses and retransmissions, and stop only once A has confirmation of every packet.</p><ol><li>Both sender windows have size \(N=4\); the SR receiver window is also 4. Sequence numbers have 4 bits. A sends packet 0 at \(t=0\).</li><li>Every data transmission succeeds. Successful data and ACK transmissions each take one time unit; B immediately ACKs every received packet.</li><li>ACKs sent by B at \(t=0,3,6,9,\ldots\) are lost; all others succeed. Loss depends on ACK <em>sending</em> time, not arrival time.</li><li>A timer expires 5 units after its latest start: starting at 2 means expiry at 7.</li><li>At each integer time A handles timeouts before arriving ACKs. If it retransmits then, it sends no new data; otherwise it sends at most one new packet if allowed by its window. Simultaneous arrivals are processed in sequence-number order.</li><li>GBN starts one timer when the first outstanding packet is sent. An advancing ACK restarts the timer if outstanding packets remain, otherwise stops it. Timeout retransmits all outstanding packets and restarts the timer. SR starts or restarts an independent timer whenever a packet is sent or retransmitted.</li><li>GBN ACK \(k\) confirms all packets through \(k\); SR ACK \(k\) confirms only \(k\). Duplicate SR data must be ACKed again without duplicate application delivery.</li></ol>',
                    r'<p>A 只向 B 发送分组 0–6。比较回退 N 帧（Go-Back-N，GBN）与选择重传（Selective Repeat，SR）：画两种时序，标注数据、确认（Acknowledgment，ACK）、丢失与重传；直到 A 确认全部分组成功才结束。</p><ol><li>两者发送窗口 \(N=4\)，SR 接收窗口也为 4；序号为 4 位。A 在 \(t=0\) 发送分组 0。</li><li>所有数据发送成功；成功的数据与 ACK 单程均耗时一个单位，B 收到分组立即 ACK。</li><li>B 在 \(t=0,3,6,9,\ldots\) 发出的 ACK 丢失，其余成功。按 ACK 的<strong>发送时刻</strong>判丢失，不按到达时刻。</li><li>定时器自最近启动起 5 个单位后到期；2 启动则 7 到期。</li><li>每个整数时刻 A 先处理超时、后处理到达 ACK。若本时刻重传，就不发新数据；否则窗口允许时至多发一包新数据。同时到达按序号升序处理。</li><li>GBN 发出首个未确认包时启动单个计时器；推进窗口的 ACK 到达后，仍有未确认包则重启，否则停止。超时重传全部未确认包并重启计时器。SR 对每个包独立计时，每次发送或重传都启动或重启该包计时器。</li><li>GBN 的 ACK \(k\) 累计确认至 \(k\)；SR 的 ACK \(k\) 只确认 \(k\)。SR 收到重复数据仍须再确认，且不向应用重复交付。</li></ol>')
    solution = pair(r'<h4>GBN: cumulative ACKs cover lost ACKs</h4><p>In the following tables, Dk means data packet k; R marks a retransmission; * marks a lost ACK. Times are the abstract units in the question.</p>' + trace_table(GBN_ROWS, False) +
                    r'<p>ACK2 sent at 3 is lost, but ACK3 arriving at 5 cumulatively confirms packets 0–3. ACK5 sent at 6 is lost, but ACK6 arriving at 8 covers it. Advancing ACKs keep restarting the timer before expiry. B receives all data at 7; A confirms completion at \(t=8\). There are <strong>7 data transmissions, 7 ACK transmissions and 0 retransmissions</strong>, counting lost ACKs as transmissions.</p><h4>SR: individually lost ACKs require individually timed retries</h4>' + trace_table(SR_ROWS, False) +
                    r'<p>At 6, A has individual ACKs for 0, 1, 3 and 4, but not 2. Its base remains 2 and its sender window is [2,5], so packet 6 cannot be sent. Packet 2, first sent at 2, times out at \(2+5=7\). B receives the duplicate at 8 and re-ACKs it without another delivery. ACK2 reaches A at 9, allowing its base to advance past already ACKed 3 and 4, and A sends packet 6.</p><p>Packet 5, first sent at 5, times out at \(5+5=10\). A retransmits 5 at 10. ACK6 arrives at 11 but does not acknowledge 5; A waits until ACK5 arrives at 12. B receives all original data by 10; A confirms completion at \(t=12\). There are <strong>9 data transmissions, 9 ACK transmissions and 2 retransmissions (2 and 5)</strong>.</p><p>SR receiver windows accept the original packets in order. The later duplicates 2 and 5 fall in the preceding receive window and are re-ACKed. Never replace SR’s missing ACK2 with ACK3, and never treat the time B receives all data as the time A knows completion. Loss time and event priority follow this question’s explicit conventions.</p>',
                    r'<h4>GBN：后续累计确认覆盖丢失的确认</h4><p>下表 Dk 表示数据分组 k，R 表示重传，* 表示 ACK 丢失。时间单位为题设的抽象单位。</p>' + trace_table(GBN_ROWS, True) +
                    r'<p>3 时发出的 ACK2 丢失，但 5 时到达的 ACK3 累计确认 0–3；6 时发出的 ACK5 丢失，但 8 时的 ACK6 覆盖了它。有效推进的 ACK 不断在到期前重启计时器。B 在 7 收齐数据，A 在 \(t=8\) 确认完成。共<strong>发送数据 7 次、ACK 7 次、重传 0 次</strong>，丢失 ACK 也计入发送次数。</p><h4>SR：丢失的逐包确认需要对应包超时重传</h4>' + trace_table(SR_ROWS, True) +
                    r'<p>6 时 A 已分别收到 0、1、3、4 的 ACK，却没收到 ACK2；基序号（base）仍为 2，发送窗为 [2,5]，暂时不能发送 6。分组 2 初次在 2 发送，因此在 \(2+5=7\) 超时重传。B 在 8 收到重复 2，只重发 ACK、不重复交付；9 时 ACK2 到 A，基序号越过已确认的 3、4，A 才能发送 6。</p><p>分组 5 初次在 5 发送，在 \(5+5=10\) 超时重传。11 时到达的 ACK6 只确认 6，不能替代 ACK5；直到 12 收到 ACK5，A 才确认全部完成。B 在 10 收齐全部原始数据，A 在 \(t=12\) 确认完成。共<strong>数据 9 次、ACK 9 次、重传 2 次（分组 2 和 5）</strong>。</p><p>SR 的原始数据均按序到达；之后重复的 2、5 落在接收方上一窗口内，仍应重发 ACK。不要用 ACK3 替代丢失的 SR ACK2，也要分清“B 收齐”和“A 知道全部成功”。判丢失与同刻事件优先级以本题明示规则为准。</p>')
    return record(exam, '8', 9 if exam == 'recall' else 10, 'transport',
        pair('Full GBN and SR timelines with periodic ACK loss', '周期性确认丢失的完整 GBN／SR 时序'),
        question, solution,
        conditions=pair('All seven original timing, loss, window and timer rules are retained in the question above. The following original PDF page is the timeline workspace. The two supplied practice editions use exactly the same model.',
                        '上方完整保留原题七条时序、丢失、窗口和计时规则；原 PDF 下一物理页为画图答题区。两份补全练习版的本题模型完全相同。'),
        relation=pair('Starred completed item. The supplied editorial record says these timing and ACK conventions were added to make the exercise determinate. This is the full supplied Q8, rather than the shorter stop-and-wait adaptation previously used in the chapter explanation.',
                      '原资料星号补全题。配套编辑记录说明这些计时和确认规则为使问题可确定而补齐。本处整理的是所给完整 Q8，区别于此前章节中据其思路改编的简短停等题。'),
        lecture=pair('Week7-Transport(1).pdf, physical PDF pp. 38–41 (GBN) and 44–49 (SR and comparison).', 'Week7-Transport(1).pdf，PDF 物理第 38–41 页（GBN）、44–49 页（SR 与对照）。'))


def records():
    result = [stop_wait('recall', '2(3)', 2), sr_window(), stop_wait('21fall', '2(6)', 3)]
    for exam in ('recall', '21fall'):
        result += [store_forward(exam, sub) for sub in (1, 2)]
        result += [distribution(exam, sub) for sub in (1, 2)]
        result += [dns_http(exam), reno(exam), traces(exam)]
    return result
