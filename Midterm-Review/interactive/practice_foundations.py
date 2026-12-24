"""Complete in-scope Assignment 1 Q1–Q5, checked against original question images.

Question text is a faithful restatement; solutions are review explanations rather
than an authenticated instructor answer key. References use physical PDF pages.
"""
from math_markup import mathify, tex


def build(lang):
    if lang not in ('en', 'zh-CN'):
        raise ValueError("lang must be 'en' or 'zh-CN'")

    def tr(en, zh):
        return en if lang == 'en' else zh

    def html(en, zh):
        return mathify(tr(en, zh))

    def item(number, title, topics, question, solution, assumptions, refs):
        return dict(id=f'a1-q{number}', title=title, topics=topics,
                    question=question, solution=solution, assumptions=assumptions,
                    assignment=1, number=number, pdf_page=1, refs=refs)

    q1 = item(
        1,
        tr('The five Internet layers', '互联网五层协议栈'),
        tr('Layer responsibilities; services and encapsulation', '各层职责、服务与封装'),
        html(r'''<p>Name the five layers of the Internet protocol stack and state the principal responsibility of each layer.</p>''',
             r'''<p>写出互联网协议栈的五层，并说明每层的主要职责。</p>'''),
        html(r'''<p>List the layers from the application down to the physical medium:</p>
<table><thead><tr><th>Layer</th><th>Principal responsibility</th></tr></thead><tbody>
<tr><td>Application</td><td>Support network applications and their application-level messages and protocols.</td></tr>
<tr><td>Transport</td><td>Provide communication between application processes. The selected transport protocol determines which additional services are supplied.</td></tr>
<tr><td>Network</td><td>Deliver datagrams from a source host to a destination host, using addressing, routing and forwarding.</td></tr>
<tr><td>Link</td><td>Transfer frames between adjacent nodes over an individual link.</td></tr>
<tr><td>Physical</td><td>Carry bits as signals over the physical medium.</td></tr>
</tbody></table><p><strong>Explanation.</strong> Distinguish process-to-process transport, host-to-host network delivery and one-hop link delivery. Naming the introductory responsibilities of the network and link layers does not add their later detailed chapters to the midterm scope.</p>''',
             r'''<p>按从应用到物理介质的顺序列出：</p>
<table><thead><tr><th>层</th><th>主要职责</th></tr></thead><tbody>
<tr><td>应用层</td><td>支持网络应用，以及应用层报文和协议。</td></tr>
<tr><td>传输层</td><td>提供应用进程之间的通信；所选传输协议决定还提供哪些附加服务。</td></tr>
<tr><td>网络层</td><td>借助寻址、路由选择和转发，将数据报从源主机交付至目的主机。</td></tr>
<tr><td>链路层</td><td>在一条链路上，将帧从一个节点传送至相邻节点。</td></tr>
<tr><td>物理层</td><td>以信号形式在物理介质上传输比特。</td></tr>
</tbody></table><p><strong>解释。</strong> 区分传输层的进程到进程、网络层的主机到主机，以及链路层的逐跳交付。了解网络层与链路层的入门职责，并不意味着后续详细章节也纳入期中范围。</p>'''),
        html(r'''<p>Use the course's five-layer Internet model. The seven-layer reference model is a different model.</p>''',
             r'''<p>采用本课程的互联网五层模型；七层参考模型是另一种模型。</p>'''),
        [(tr('Week 2 · Internet protocol stack', '第 2 周 · 互联网协议栈'), 'Week2-Introduction 3.pdf', 40),
         (tr('Week 2 · encapsulation', '第 2 周 · 封装'), 'Week2-Introduction 3.pdf', 41)])

    q2 = item(
        2,
        tr('Switching, multiplexing and peer roles', '交换、复用与对等方角色'),
        tr('Circuit versus packet switching; TDM/FDM; peer-to-peer architecture', '电路与分组交换、时分/频分复用、点对点体系结构'),
        html(r'''<p><strong>(i)</strong> What advantage does a circuit-switched network have over a packet-switched network? What advantages does Time Division Multiplexing (TDM) have over Frequency Division Multiplexing (FDM) in a circuit-switched network?</p><p><strong>(ii)</strong> For a peer-to-peer (P2P) file-sharing application, do you agree that there is no notion of client and server sides in a communication session? Explain.</p>''',
             r'''<p><strong>（i）</strong> 电路交换网络相比分组交换网络有何优势？在电路交换网络中，Time Division Multiplexing（TDM，时分复用）相比 Frequency Division Multiplexing（FDM，频分复用）有何优势？</p><p><strong>（ii）</strong> 对于 peer-to-peer（P2P，点对点）文件共享应用，你是否同意“一次通信会话中不存在客户端和服务器角色”的说法？解释原因。</p>'''),
        html(r'''<ol><li><strong>Reserved resources:</strong> after a circuit is established, the connection has a reserved share of resources along its path, giving a predictable transmission rate. In the ideal course model, competing packet traffic does not queue for that reserved share. Packet switching instead allocates capacity on demand, so queueing delay can vary with load. Circuit establishment itself has a setup cost, and idle reserved capacity can be wasted.</li><li><strong>Time versus frequency:</strong> FDM allocates distinct frequency bands; TDM allocates repeating time slots. During its own slot a circuit can use the full link rate, while its long-run average rate is only its time share. TDM can avoid frequency guard bands between circuits and is convenient for digital multiplexing. This is an engineering explanation of the comparison; actual efficiency also depends on synchronization, framing and implementation overhead.</li><li><strong>Roles still exist:</strong> disagree with the statement in (ii). In a particular exchange, the peer requesting a file or chunk is the client, and the peer supplying it is the server. One peer can play both roles in different simultaneous exchanges. A P2P architecture removes the requirement that every exchange use a single dedicated central server; it does not remove request and response roles.</li></ol><p><strong>Explanation of the rate distinction.</strong> If a link has rate \(R\) and each circuit gets one of \(m\) equal slots, ignoring overhead, the long-run rate per circuit is \(R/m\), while the instantaneous rate during its assigned slot is \(R\).</p>''',
             r'''<ol><li><strong>预留资源：</strong>电路建立后，连接在路径上拥有预留的资源份额，因此发送速率可预测。在课程的理想模型中，其他分组流量不会竞争该预留份额而使其排队。分组交换则按需分配容量，排队时延可能随负载变化。电路建立本身需要时间，未使用的预留容量也可能闲置。</li><li><strong>分时与分频：</strong>FDM 分配不同频带，TDM 分配周期性重复的时隙。电路在自己的时隙内可使用链路全速，但长期平均速率只是其时间份额。TDM 可避免各电路频带间的频率保护带，并便于数字复用。这是对比较题的工程解释；实际效率还取决于同步、成帧和实现开销。</li><li><strong>角色仍然存在：</strong>不同意第（ii）问的说法。在一次具体交互中，请求文件或文件块的对等方是客户端，提供数据的对等方是服务器。同一节点可以在不同的并发交互中同时承担两种角色。P2P 体系结构无需所有交互都经过一台专用中央服务器，但仍然存在请求与响应角色。</li></ol><p><strong>速率区别的解释。</strong> 若链路速率为 \(R\)，每条电路占用 \(m\) 个等长时隙中的 1 个，忽略开销，则每电路长期平均速率为 \(R/m\)，在自己的时隙内瞬时发送速率为 \(R\)。</p>'''),
        html(r'''<p>The circuit comparison uses the ideal reserved-resource model. No modulation, guard-band widths or slot overhead are specified, so no numerical efficiency comparison can be derived.</p>''',
             r'''<p>电路比较采用理想的预留资源模型。原题未给出调制方式、保护带宽度或时隙开销，因此无法据此计算数值效率。</p>'''),
        [(tr('Week 1 · circuit switching', '第 1 周 · 电路交换'), 'Week1-Introduction.pdf', 68),
         (tr('Week 2 · FDM and TDM', '第 2 周 · 频分与时分复用'), 'Week2-Introduction 3.pdf', 5),
         (tr('Week 3 · client–server architecture', '第 3 周 · 客户端—服务器体系结构'), 'Week3-Application(1).pdf', 24),
         (tr('Week 3 · peer-to-peer architecture', '第 3 周 · 点对点体系结构'), 'Week3-Application(1).pdf', 25)])

    q3 = item(
        3,
        tr('Four classes of transport service', '四类传输服务'),
        tr('Reliability; throughput; timing; security', '可靠性、吞吐量、时间与安全性'),
        html(r'''<p>List the four broad classes of service a transport protocol can provide. For each class, state whether User Datagram Protocol (UDP), Transmission Control Protocol (TCP), or both provide that service.</p>''',
             r'''<p>列出传输协议可能提供的四大类服务。对每一类，说明 User Datagram Protocol（UDP，用户数据报协议）、Transmission Control Protocol（TCP，传输控制协议），或两者是否提供该服务。</p>'''),
        html(r'''<table><thead><tr><th>Service class</th><th>TCP</th><th>UDP</th></tr></thead><tbody>
<tr><td>Reliable data transfer</td><td>Reliable, ordered byte delivery while the connection succeeds; connection failure may be reported to the application.</td><td>No built-in guarantee of delivery, ordering or duplicate suppression.</td></tr>
<tr><td>Throughput guarantee</td><td>No minimum throughput guarantee.</td><td>No minimum throughput guarantee.</td></tr>
<tr><td>Timing guarantee</td><td>No delivery deadline or maximum delay guarantee.</td><td>No delivery deadline or maximum delay guarantee.</td></tr>
<tr><td>Security</td><td>TCP alone supplies no encryption or endpoint authentication.</td><td>UDP alone supplies no encryption or endpoint authentication.</td></tr>
</tbody></table><p><strong>Explanation.</strong> These are the lecture's four application requirements: reliable transfer, throughput, timing and security. A reliable byte stream does not imply a minimum rate, a bounded delay or encrypted contents. A secure protocol used above the transport layer supplies its own security service; that does not make encryption a property of ordinary TCP or UDP.</p>''',
             r'''<table><thead><tr><th>服务类别</th><th>TCP</th><th>UDP</th></tr></thead><tbody>
<tr><td>可靠数据传输</td><td>在连接成功工作时提供可靠、有序的字节交付；连接失败时可能向应用报告错误。</td><td>没有内建的交付、顺序或重复抑制保证。</td></tr>
<tr><td>吞吐量保证</td><td>不保证最低吞吐量。</td><td>不保证最低吞吐量。</td></tr>
<tr><td>时间保证</td><td>不保证交付截止时间或最大时延。</td><td>不保证交付截止时间或最大时延。</td></tr>
<tr><td>安全性</td><td>TCP 本身不提供加密或端点身份认证。</td><td>UDP 本身不提供加密或端点身份认证。</td></tr>
</tbody></table><p><strong>解释。</strong> 这对应讲义中的四类应用需求：可靠传输、吞吐量、时间和安全性。可靠字节流并不意味着最低速率、有界时延或内容加密。传输层之上的安全协议可以提供自己的安全服务，但普通 TCP、UDP 并不会因此自带加密。</p>'''),
        html(r'''<p>Interpret “provides” as a service supplied by TCP or UDP itself in the lecture model. Congestion control and flow control do not create a throughput or timing guarantee.</p>''',
             r'''<p>“提供”指课程模型中由 TCP 或 UDP 本身提供的服务。拥塞控制和流量控制并不构成吞吐量或时间保证。</p>'''),
        [(tr('Week 3 · transport-service requirements', '第 3 周 · 传输服务需求'), 'Week3-Application(1).pdf', 32),
         (tr('Week 3 · timing and security requirements', '第 3 周 · 时间与安全需求'), 'Week3-Application(1).pdf', 33),
         (tr('Week 3 · Internet transport services', '第 3 周 · 互联网传输服务'), 'Week3-Application(1).pdf', 35)])

    q4 = item(
        4,
        tr('End-to-end delay and packet pipelining', '端到端时延与分组流水线'),
        tr('Transmission, propagation and processing; unit conversion; pipelining', '发送、传播与处理时延，单位换算，流水线'),
        html(r'''<p><strong>(i)</strong> A packet of length \(L\) starts at host A and travels over three links, connected by two packet switches, to a destination host. For link \(i\in\{1,2,3\}\), let \(d_i\), \(s_i\) and \(R_i\) be its length, propagation speed and transmission rate. Each switch adds processing delay \(d_{\mathrm{proc}}\). With no queueing, give the end-to-end delay in these variables.</p><p>Then calculate it for a \(1500\)-byte packet, \(s_i=2.5\times10^8\,\mathrm{m/s}\), \(R_i=2\,\mathrm{Mbit/s}\), switch processing delay \(3\,\mathrm{ms}\) each, and link lengths \(5000\), \(4000\) and \(1000\,\mathrm{km}\), respectively.</p><p><strong>(ii)</strong> Generalize the referenced one-packet transmission-delay formula to \(P\) packets of \(L\) bits sent back-to-back over \(N\) links, each of rate \(R\).</p>''',
             r'''<p><strong>（i）</strong> 一个长度为 \(L\) 的分组从主机 A 出发，经三条链路和两个分组交换机到达目的主机。对链路 \(i\in\{1,2,3\}\)，令 \(d_i\)、\(s_i\)、\(R_i\) 分别表示长度、传播速度与发送速率。每个交换机增加处理时延 \(d_{\mathrm{proc}}\)。忽略排队时延，用这些变量写出端到端时延。</p><p>再代入：分组长 \(1500\) 字节，各链路 \(s_i=2.5\times10^8\,\mathrm{m/s}\)、\(R_i=2\,\mathrm{Mbit/s}\)，每个交换机处理 \(3\,\mathrm{ms}\)，三条链路长度依次为 \(5000\)、\(4000\)、\(1000\,\mathrm{km}\)，计算数值。</p><p><strong>（ii）</strong> 将题目引用的单分组发送时延公式，推广到 \(P\) 个长度为 \(L\) 比特的分组，连续经过 \(N\) 条速率均为 \(R\) 的链路。</p>'''),
        html(r'''<ol><li><strong>Count each physical contribution.</strong> Under store-and-forward, the complete packet is transmitted on each of the three links. Add propagation on those three links and processing at the two switches:</li></ol>''',
             r'''<ol><li><strong>逐项计数。</strong>采用存储转发，每条链路都要完整发送一次分组。再加上三条链路的传播时延和两个交换机的处理时延：</li></ol>''')
        + tex(r'd_{\mathrm{end-end}}=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\mathrm{proc}}', display=True)
        + html(r'''<ol start="2"><li><strong>Convert the units first.</strong> Use decimal megabits per second and metres:</li></ol>''',
               r'''<ol start="2"><li><strong>先统一单位。</strong>兆比特每秒采用十进制，距离转换为米：</li></ol>''')
        + tex(r'L=1500\times8=12{,}000\,\mathrm{bit},\qquad R_i=2\times10^6\,\mathrm{bit/s}', display=True)
        + tex(r'(d_1,d_2,d_3)=(5\times10^6,\ 4\times10^6,\ 1\times10^6)\,\mathrm{m}', display=True)
        + html(r'''<ol start="3"><li><strong>Calculate transmission and propagation separately.</strong></li></ol>''',
               r'''<ol start="3"><li><strong>分别计算发送与传播时延。</strong></li></ol>''')
        + tex(r'\frac{L}{R_i}=\frac{12{,}000}{2\times10^6}\,\mathrm{s}=0.006\,\mathrm{s}=6\,\mathrm{ms}', display=True)
        + tex(r'\begin{aligned}\frac{d_1}{s_1}&=\frac{5\times10^6}{2.5\times10^8}\,\mathrm{s}=20\,\mathrm{ms},\\\frac{d_2}{s_2}&=\frac{4\times10^6}{2.5\times10^8}\,\mathrm{s}=16\,\mathrm{ms},\\\frac{d_3}{s_3}&=\frac{1\times10^6}{2.5\times10^8}\,\mathrm{s}=4\,\mathrm{ms}.\end{aligned}', display=True)
        + html(r'''<ol start="4"><li><strong>Sum the three transmissions, three propagation terms and two processing terms.</strong></li></ol>''',
               r'''<ol start="4"><li><strong>合计三次发送、三段传播和两次处理。</strong></li></ol>''')
        + tex(r'd_{\mathrm{end-end}}=\bigl[3(6)+(20+16+4)+2(3)\bigr]\,\mathrm{ms}=64\,\mathrm{ms}', display=True)
        + html(r'''<p><strong>(ii) Explanation of the pipeline.</strong> In the transmission-only model, the first packet finishes after \(NL/R\). Once the pipeline is filled, each of the remaining \(P-1\) packets completes one transmission interval \(L/R\) after the preceding packet:</p>''',
               r'''<p><strong>（ii）流水线推导。</strong>在仅计发送时延的模型中，第一个分组在 \(NL/R\) 后完成。流水线建立后，余下 \(P-1\) 个分组中，每个分组都比前一个晚一个发送时间间隔 \(L/R\) 完成：</p>''')
        + tex(r'T=\frac{NL}{R}+\frac{(P-1)L}{R}=\frac{(N+P-1)L}{R}', display=True)
        + html(r'''<p><strong>Checks and pitfalls.</strong> With \(P=1\), this becomes \(NL/R\); with \(N=1\), it becomes \(PL/R\). Do not charge three processing delays when there are only two switches, or add a separate complete end-to-end delay for every packet in the pipeline. Unequal link rates or additional delays require the corresponding schedule and terms.</p>''',
               r'''<p><strong>检查与易错点。</strong>令 \(P=1\)，结果为 \(NL/R\)；令 \(N=1\)，结果为 \(PL/R\)。只有两个交换机时，应计两次处理时延；流水线也不应对每个分组重复累加完整端到端时延。链路速率不等或存在额外时延时，需要相应重建时序并补入各项。</p>'''),
        html(r'''<p>The solution explicitly adopts the course's store-and-forward model. Part (i) ignores queueing as stated. Part (ii) is the transmission-only generalization of the referenced formula: equal-length packets, equal positive link rates, back-to-back sending, no competing traffic, and no propagation, processing or queueing terms; \(N,P\) are positive integers.</p>''',
             r'''<p>解答明确采用课程的存储转发模型。第（i）问按题意忽略排队。第（ii）问是所引用公式的仅计发送时延推广：分组等长、链路速率相同且为正、连续发送、无竞争流量，并且不计传播、处理或排队项；\(N,P\) 为正整数。</p>'''),
        [(tr('Week 1 · store-and-forward', '第 1 周 · 存储转发'), 'Week1-Introduction.pdf', 64),
         (tr('Week 2 · four delay sources', '第 2 周 · 四种时延来源'), 'Week2-Introduction 3.pdf', 21),
         (tr('Week 2 · transmission and propagation', '第 2 周 · 发送与传播'), 'Week2-Introduction 3.pdf', 22),
         (tr('Week 2 · end-to-end delay', '第 2 周 · 端到端时延'), 'Week2-Introduction 3.pdf', 28)])

    q5 = item(
        5,
        tr('Mean queueing delay for a batch', '一批分组的平均排队时延'),
        tr('Waiting time; arithmetic series; periodic batches', '等待时间、等差求和与周期批次'),
        html(r'''<p><strong>(a)</strong> Suppose \(N\) packets arrive simultaneously at a link where no packet is being transmitted or queued. Each packet has length \(L\), and the link rate is \(R\). What is the average queueing delay for these packets?</p><p><strong>(b)</strong> Now suppose \(N\) such packets arrive at the link every \(LN/R\) seconds. What is the average queueing delay of a packet?</p>''',
             r'''<p><strong>（a）</strong> \(N\) 个分组同时到达一条当前既没有分组正在发送、也没有分组排队的链路。每个分组长 \(L\)，链路速率为 \(R\)。这些分组的平均排队时延是多少？</p><p><strong>（b）</strong> 现在假设每批 \(N\) 个这样的分组，按 \(LN/R\) 秒的固定间隔到达该链路。一个分组的平均排队时延是多少？</p>'''),
        html(r'''<ol><li><strong>One packet's service time.</strong> Sending one \(L\)-bit packet at \(R\) bits/s takes \(L/R\) seconds. Queueing delay excludes this packet's own transmission.</li><li><strong>Order the batch.</strong> The first packet can start immediately. The second waits for one packet, the third for two, and packet \(k\) for \(k-1\) packet transmissions:</li></ol>''',
             r'''<ol><li><strong>单分组服务时间。</strong>发送一个 \(L\) 比特分组，若链路速率为每秒 \(R\) 比特，需要 \(L/R\) 秒。排队时延不包含该分组自身的发送时间。</li><li><strong>按服务顺序编号。</strong>第一个分组可以立即开始发送；第二个等一个分组，第三个等两个，第 \(k\) 个等待前面 \(k-1\) 个分组发送完毕：</li></ol>''')
        + tex(r'w_k=(k-1)\frac{L}{R},\qquad k=1,\ldots,N', display=True)
        + html(r'''<ol start="3"><li><strong>Take the arithmetic mean.</strong> The waits are \(0,L/R,2L/R,\ldots,(N-1)L/R\). Sum these integer multiples:</li></ol>''',
               r'''<ol start="3"><li><strong>求算术平均。</strong>等待时间依次为 \(0,L/R,2L/R,\ldots,(N-1)L/R\)，对这些整数倍求和：</li></ol>''')
        + tex(r'\overline{w}=\frac{1}{N}\sum_{k=1}^{N}(k-1)\frac{L}{R}=\frac{L}{NR}\frac{N(N-1)}{2}=\frac{(N-1)L}{2R}', display=True)
        + html(r'''<ol start="4"><li><strong>For (b), check residual work at the next batch.</strong> A full batch requires \(NL/R\) seconds of link service. This equals the stated arrival interval, so each batch finishes exactly when the next batch arrives. Starting empty, no unfinished work carries from one batch into the next. Each batch therefore has the same waits as in (a).</li></ol>''',
               r'''<ol start="4"><li><strong>第（b）问：检查下一批到达时是否有积压。</strong>完整发送一批需要 \(NL/R\) 秒，恰好等于题给的到达间隔。系统从空开始时，每批恰在下一批到达时完成，不会把未完成工作留给下一批。因此，每批的等待时间都与第（a）问相同。</li></ol>''')
        + tex(r'\overline{w}_{(a)}=\overline{w}_{(b)}=\frac{(N-1)L}{2R}', display=True)
        + html(r'''<p><strong>Explanation and boundary check.</strong> Since \(L\) is in bits and \(R\) in bits/s, \(L/R\) and the final answer are in seconds. For \(N=1\), the queueing delay is zero. If the question asked for time through completion of a packet's own transmission, its mean would instead be \((N+1)L/(2R)\). The exactly synchronized batches in (b) explain the finite waiting time even though mean offered load equals capacity; that conclusion is not a general guarantee for arbitrary traffic at the same mean load.</p>''',
               r'''<p><strong>解释与边界检查。</strong>\(L\) 的单位为比特，\(R\) 为比特/秒，因此 \(L/R\) 和最终答案的单位均为秒。令 \(N=1\)，排队时延为零。若题目改问直到自身发送完成为止的时间，其平均值则为 \((N+1)L/(2R)\)。第（b）问批次严格同步，因此平均输入负载虽等于容量，等待时间仍有限；这个结论不能推广为同平均负载下任意流量的保证。</p>'''),
        html(r'''<p>Assume all packets are accepted and sent in a fixed service order, with no other traffic or additional service overhead. The link starts empty; in (b) batches repeat at exactly the specified interval. \(L,R>0\) and \(N\) is a positive integer.</p>''',
             r'''<p>假设所有分组都被接收并按固定顺序发送，没有其他流量或额外服务开销。链路初始为空；第（b）问批次严格按题给间隔重复到达。\(L,R>0\)，\(N\) 为正整数。</p>'''),
        [(tr('Week 2 · queueing and traffic intensity', '第 2 周 · 排队与流量强度'), 'Week2-Introduction 3.pdf', 25),
         (tr('Week 2 · queueing delay', '第 2 周 · 排队时延'), 'Week2-Introduction 3.pdf', 26)])
    return [q1, q2, q3, q4, q5]
