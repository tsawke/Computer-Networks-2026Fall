# CS305 期中核心知识点

**本文术语。** 互联网协议（Internet Protocol，IP）；传输控制协议（Transmission Control Protocol，TCP）；用户数据报协议（User Datagram Protocol，UDP）；超文本传输协议（Hypertext Transfer Protocol，HTTP）；域名系统（Domain Name System，DNS）；往返时间（Round-Trip Time，RTT）；确认（acknowledgment，ACK）；否定确认（negative acknowledgment，NAK）；可靠数据传输（reliable data transfer，rdt）；点对点（peer-to-peer，P2P）；频分复用（Frequency Division Multiplexing，FDM）；时分复用（Time Division Multiplexing，TDM）；内容分发网络（Content Distribution Network，CDN）；便携式文档格式（Portable Document Format，PDF）。

**其他术语。** 回退 N 帧（Go-Back-N，GBN）；选择重传（Selective Repeat，SR）；简单邮件传输协议（Simple Mail Transfer Protocol，SMTP）；邮局协议第三版（Post Office Protocol version 3，POP3）；互联网邮件访问协议（Internet Message Access Protocol，IMAP）；基于 HTTP 的动态自适应流媒体（Dynamic Adaptive Streaming over HTTP，DASH）；开放系统互连（Open Systems Interconnection，OSI）；回车换行（carriage return and line feed，CRLF）；生存时间（time to live，TTL）；传输层安全协议（Transport Layer Security，TLS）。DNS 记录标签包括 A（address，地址）、NS（name server，名称服务器）、CNAME（canonical name，规范名称）和 MX（mail exchange，邮件交换）。GET 和 HEAD 是 HTTP 方法名；A1、A2 指本学期书面作业 1、2。

**QUIC 名称。** Week 4 PDF 第 19 页使用“Quick UDP Internet Connections”（快速 UDP 互联网连接）这一历史展开。现行 [RFC 9000 第 1.2 节](https://www.rfc-editor.org/rfc/rfc9000.html#section-1.2) 将 QUIC 作为协议名称，不再作为缩写；复习课程术语时保留讲义写法。

最新考试通知：第 9 周周一课程时间考试，范围**截至并包括第 3.4 节「可靠数据传输原理」**。Week 7 PDF 物理页 5–49 为可靠传输内容；第 50 页为章节目录，第 51 页开始第 3.5 节 TCP 细节。第 3.5–3.7 节及后续章节在本次截止范围之外。此前应用层和第 3.2 节讲过的 TCP 与 UDP 基础服务比较、TCP 套接字与分用概念仍需复习。作业 2 的 Q1、Q2 中 GBN/SR 部分属于范围内；Q2 的 TCP 专属部分及 Q3–Q6 在范围外。

## 一、网络基础

协议（protocol）规定通信实体交换消息的格式与顺序，以及发送、接收报文或发生其他事件时采取的动作（Week1-Introduction.pdf，PDF 物理第 38 页）。主机经接入网连接，路由器通过链路转发分组。分组交换按需共享链路；电路交换为连接预留资源。频分复用（Frequency Division Multiplexing，FDM）分配频带，时分复用（Time Division Multiplexing，TDM）分配周期性时隙（Week 1 pp.59–69；A1 Q2）。

**分组交换的开销。** 每包首部（header）占用链路容量，设备还要逐包处理（per-packet processing）；这是分组交换开销的一种直接答法。该归纳结合封装与节点处理内容（Week2-Introduction 3.pdf，PDF 物理第 21、41 页），对应所给回忆整理卷 Q2(1) 与 21fall 整理卷 Q2(2)。

**互联网与端系统。** 互联网是网络的网络（network of networks）；端系统（end system）包括请求服务的客户端和运行应用的服务器，因此 Web 服务器也属于端系统（Week1-Introduction.pdf，PDF 物理第 33、43 页）。

L 比特以 R 比特/秒发送，传输时延为 L/R 秒；距离 d、传播速度 s 的传播时延为 d/s。节点时延为处理、排队、传输和传播时延之和。一个分组经过 N 条同速存储转发链路且忽略其他时延时，总时延为 NL/R；P 个等长分组流水线完成时间为 (N+P−1)L/R。排队时延随负载变化，缓冲区满可丢包。若平均到达率为 a 个分组/秒，利用率为 La/R；接近 1 时排队时延增大，理想模型中持续负载超过容量无法稳定。端到端吞吐量受瓶颈链路限制，具体取决于共享条件（Week 1 pp.64–66；Week 2 pp.19–33；A1 Q4–5）。

**不等速链路的存储转发方法。** 对每个分组和每条出口链路，令 $t_{\mathrm{ready}}$ 为整包收到且必要处理已完成的时刻，$t_{\mathrm{prev\ end}}$ 为前包在同一出口链路上发送完毕的时刻，则 $t_{\mathrm{start}}=\max(t_{\mathrm{ready}},t_{\mathrm{prev\ end}})$。再加本链路发送时延 $L/R$ 和传播时延，得到下一处整包到达时刻。若题设允许收齐后立即处理，且处理可与前包发送重叠，则 $t_{\mathrm{ready}}=t_{\mathrm{arrival}}+d_{\mathrm{proc}}$；具体按原题处理模型。这样保留流水线（pipelining）的并行，适用于不能直接套等速公式的题目（Week2-Introduction 3.pdf，PDF 物理第 21–28 页；所给[回忆整理卷 Q4](interactive/midterm-recalled.zh-CN.html#recall-q4-1-question)及[21fall 整理卷 Q4](interactive/midterm-21fall.zh-CN.html#21fall-q4-1-question)）。

从物理层向上编号，五层依次为**物理层 1、链路层 2、网络层 3、运输层 4、应用层 5**。网络层（network layer）提供主机到主机（host-to-host）的逻辑通信；运输层（transport layer）提供进程到进程（process-to-process）的逻辑通信；链路层（link layer）在相邻节点间传递数据（Week2-Introduction 3.pdf，PDF 物理第 40 页；Week6-Transport.pdf，PDF 物理第 26–32 页）。封装逐层添加首部，消息、报文段、数据报和帧是不同层的数据单位；每层使用下层服务（Week 2 pp.35–47；A1 Q1）。安全概览包括恶意软件、拒绝服务、嗅探、IP 地址伪造和认证（Week 2 pp.49–55）。

## 二、应用层

客户端发起通信；客户端—服务器架构中的服务器持续提供服务。点对点（peer-to-peer，P2P）节点可同时请求和提供服务。进程通过套接字通信，使用主机地址和端口标识。应用需求包括可靠传输、吞吐量、时延和安全；传输控制协议（Transmission Control Protocol，TCP）提供可靠有序字节流，但自身不保证固定时延、吞吐量或加密；用户数据报协议（User Datagram Protocol，UDP）提供无连接数据报服务且无可靠性保证（Week 3 pp.23–37；A1 Q2–3）。

超文本传输协议（Hypertext Transfer Protocol，HTTP）交换请求和响应，基本交互无状态。请求行和首部以回车换行（carriage return and line feed，CRLF）分隔；Host 指目标主机而非客户端 IP。cookie 帮助服务器将请求与保存的状态关联。非持久 HTTP 每个对象使用独立 TCP 连接；简单单对象获取为 2 RTT 加对象传输时间，RTT 是往返时间（Round-Trip Time），DNS 查询另计。持久连接复用 TCP。流水线、并行、缓存及对象传输时间都会改变结果，须写清模型（Week 3 pp.45–73；A1 Q6、Q8）。

**HTTP 响应可以没有正文。** HEAD 响应只返回相应 GET 会返回的首部；`304 Not Modified` 响应让客户端复用已缓存对象，也不带对象正文。因此“每条 HTTP 响应都有正文（message body）”错误（Week3-Application(1).pdf，PDF 物理第 57 页；Week4-Application(1).pdf，PDF 物理第 9–10 页）。

命中率为 h 时，在题目假设独立请求的模型下，发往源站的请求率为原来的 1−h。令 Δ=对象比特数/接入链路比特率、β 为请求率，A1 Q7 给定的时延模型为 Δ/(1−Δβ)，要求 Δβ<1。条件 GET 重新验证缓存，304 表示使用已有副本。HTTP/2 可交错发送帧，但 TCP 丢包仍可能阻塞多个流；HTTP/3 使用 UDP 上的 QUIC（Week 4 pp.3–23；A1 Q7）。

简单邮件传输协议（Simple Mail Transfer Protocol，SMTP）负责发送；邮局协议第三版（Post Office Protocol version 3，POP3）和互联网邮件访问协议（Internet Message Access Protocol，IMAP）用于获取邮件，网页邮箱使用 HTTP（Week 4 pp.27–47）。域名系统（Domain Name System，DNS）有根、顶级域和权威服务器，本地解析器与缓存。A 记录将名称映射到 IPv4；NS 指定权威名称服务器；CNAME 表示别名对应的规范名称；MX 指向邮件交换服务器。计算时遵循题目给定查询路径和生存时间（time to live，TTL）（Week 4 pp.49–74；Week 5 pp.3–29；A1 Q8）。

**邮件方向与传输协议。** 传统客户端提交邮件和邮件服务器之间转送均用 SMTP，通过 TCP 推送（push）；收件人通过 POP3 或 IMAP 访问邮箱。网页邮箱中，浏览器提交和访问邮件均通过 HTTP，邮件服务器之间仍用 SMTP。普通小型 DNS 查询通常用 UDP；DNS 也支持 TCP，填写时要保留“小型普通查询、通常”的条件。主机通常先问配置的本地 DNS 解析器（local resolver），由解析器使用缓存或继续查询层次体系。递归查询（recursive query）要求被询问服务器代为取得结果；迭代查询（iterative query）允许返回下一步服务器的线索，由请求方继续查询（Week4-Application(1).pdf，PDF 物理第 28、31、43–44、47、52、61–63 页）。

文件大小 F、接收者数 N、服务器上传速率 u_s、最小客户端下载速率 d_min 时，客户端—服务器分发时间下界为 max(NF/u_s,F/d_min)，理想流体模型可达到。P2P 还需考虑总上传能力，理想时间为 max(F/u_s,F/d_min,NF/(u_s+Σu_i))。统一单位（Week 5 pp.33–36；A1 Q9 仅考客户端—服务器）。基于 HTTP 的动态自适应流媒体（Dynamic Adaptive Streaming over HTTP，DASH）由客户端选择视频分块码率；内容分发网络（Content Distribution Network，CDN）部署副本并选择合适节点（Week 5 pp.44–62）。

**CDN 部署：直接考查名称的知识点。** 内容分发网络（Content Distribution Network，CDN）在多个地理位置存储并提供内容副本，以服务大量用户。**Enter deep（深入接入网络）**：把较多服务器部署到互联网服务提供商（Internet Service Provider，ISP）的接入网络内部，靠近用户。**Bring home（集中于交换点）**：在互联网交换点（Internet Exchange Point，IXP）部署较少、规模较大的集群，课件将其与 ISP 内部部署作对照。题目只问两种名称时，答 **enter deep 和 bring home**；问区别时补上“接入网内多节点”与“交换点少量大集群”。来源：`Week5-Application.pdf`，PDF 物理第 57 页；`Week6-Transport.pdf`，PDF 物理第 4 页重复此内容，属于本次范围内的应用层知识。所给[回忆整理卷 Q3(4)，中文 PDF 物理第 13 页](interactive/midterm-recalled.zh-CN.html#recall-q3-4-question)与[21fall 整理卷 Q3(7)，中文 PDF 物理第 16 页](interactive/midterm-21fall.zh-CN.html#21fall-q3-7-question)直接考查此项；两份均为补全／改编练习版。

## 三、运输层至可靠数据传输

运输层为进程提供端到端交付；复用收集应用数据，分用根据地址和端口交付给套接字。讲义模型中 UDP 用目标 IP 和端口，TCP 连接使用源和目标 IP 地址与端口组成四元组（Week 6 pp.26–53）。UDP 无连接，其 8 字节首部包含源端口、目标端口、长度和校验和（pp.55–61）。应用层已讲过的 TCP 可靠有序字节流与 UDP 数据报服务比较仍需复习。

**课件模型中的套接字计数。** 在同一本地 IP 地址和端口绑定的一个 UDP 套接字（socket）可接收来自 $n$ 个客户端的数据报。TCP 服务器有 $n$ 个已接受连接的套接字，以及一个欢迎／监听套接字（welcoming/listening socket），总数为 $n+1$。计数时分别计算连接套接字和监听套接字；UDP 结论限定同一本地端点（Week6-Transport.pdf，PDF 物理第 20、46、50 页；所给[21fall Q3(8)](interactive/midterm-21fall.zh-CN.html#21fall-q3-8-question)）。

**控制服务概览与截止范围。** TCP 面向连接（connection-oriented），提供流量控制与拥塞控制；UDP 无连接（connectionless），本身不提供这两类控制。拥塞控制（congestion control）在网络过载时限制发送方（sender）的发送速率；流量控制（flow control）限制发送方以保护接收方（receiver）的接收缓冲区（receive buffer）。前者关注网络，后者关注接收端。Week3-Application(1).pdf 物理第 35 页明确写出拥塞控制的服务目标；Week6-Transport.pdf 物理第 32 页列出这两类服务。混合范围的历史填空保留这一简短概览；接收方通告窗口的详细机制、TCP 窗口计算和 Reno 算法仍在第 3.4 节截止范围之外。

反码校验和按固定位宽求和、回卷进位、再取反；接收端将数据与校验和相加，期望全 1。某些多比特错误可能抵消。Week 6 pp.62–67 用 16 位字；A2 Q1 指定 8 位字，结果为 `11010001`。

可靠传输使用校验和、序列号、ACK/NAK、计时器与重传。rdt1.0 假设信道可靠；rdt2.0 处理差错；rdt2.1 使用序列号处理反馈损坏；rdt2.2 使用 ACK 而无 NAK；rdt3.0 用超时处理丢失（Week 7 pp.11–32）。按讲义模型忽略 ACK 发送及处理时延，停等发送方利用率为 U=(L/R)/(RTT+L/R)（pp.33–34）。

**停等模型的条件与逆求。** 假设无丢失、发送方始终有数据且收到 ACK 立即发送下一包，接收方立即确认，并忽略 ACK 发送、处理及排队时延。此时 $U=(L/R)/(\mathrm{RTT}+L/R)$，其中 RTT 不含已单独计算的数据发送时延；若只有单程传播时延 $d$，则 $\mathrm{RTT}=2d$。由目标利用率反求长度得 $L=\frac{U}{1-U}R\,\mathrm{RTT}$，要求 $0<U<1$；当 $R$ 用 bit/s、RTT 用 s 时，结果 $L$ 是 bit，除以 8 得 byte（字节）。例如原补全练习 $R=800000\,\mathrm{bit/s}$、$d=3\,\mathrm{ms}$、$U=0.4$，得到 3200 bit，即 400 byte（Week7-Transport(1).pdf，PDF 物理第 33–36 页；回忆整理卷 Q2(3)／21fall 整理卷 Q2(6)）。

GBN 接收下一个期望分组，使用累计 ACK 和最早未确认分组的计时器，并在超时重传未确认窗口。SR 单独确认并缓存可接收的乱序分组，仅重传超时分组；序列号空间大小 K、收发窗口同为 W 时，W≤K/2（Week 7 pp.35–49；A2 Q2 的 GBN/SR 部分）。统计发送次数前须说明窗口大小、确认约定、丢失情况与时序。


**完整历史时序题。** [回忆整理卷完整 Q8 及解答](interactive/midterm-recalled.zh-CN.html#recall-q8-question)与[21fall 整理卷完整 Q8 及解答](interactive/midterm-21fall.zh-CN.html#21fall-q8-question)保留七分组的全部窗口、计时、确认丢失与同刻事件规则，分别给出 GBN／SR 全时序；按各题明示模型练习。