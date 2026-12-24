# 历年期中题库

本次期中截止并包含 3.4 可靠数据传输原理（Principles of Reliable Data Transfer）。此前讲过的 TCP/UDP 服务概览和套接字概念仍在范围内。详细 TCP 字节序号／ACK 题与 Reno 拥塞窗口题保留题号并标记为范围外；混合题在解答中区分范围，按本次通知复习。

这里整理的是你提供的两份双语补全／改编练习版，排版日期为 2026-10-26；尚未核实为逐字还原的原始试卷。原卷星号表示补全或改编，两份内容高度重合，不能作为两次独立考试的频率统计。下方按原题号重述题意，准确原文保留在可展开的原页中；解答是按题设核算的复习讲解，未认定为官方标准答案。

## 期中回忆整理卷

### 题目

#### Q1(1) — UDP 的时延保证

范围内

来源：[期中回忆整理卷, PDF 11](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=11).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：UDP 向应用提供时延保证。

#### Q1(2) — SMTP 的传输方向

范围内

来源：[期中回忆整理卷, PDF 11](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=11).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：SMTP 是拉取式协议。

#### Q1(3) — 网络的网络

范围内

来源：[期中回忆整理卷, PDF 11](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=11).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：互联网是由多个网络互联构成的网络。

#### Q2(1) — 分组交换的开销

范围内

来源：[期中回忆整理卷, PDF 12](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。原题带星号，表示内容经过补全或改编；此处未另加数值条件。

以下哪一项属于分组交换（packet switching）本身会引入的开销？单选。

A. 链路利用率总是很低。
B. 分组首部和逐包处理消耗资源。
C. 传播时延由分组长度决定。
D. 无法连接异构端系统。

#### Q2(2) — 层号与通信端点

范围内

来源：[期中回忆整理卷, PDF 12](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。原题带星号，表示内容经过补全或改编；此处未另加数值条件。

下列哪一项错误？五层模型从物理层向上计数。

A. 传输层是第 4 层。
B. 传输层提供主机到主机、而非进程到进程的逻辑通信。
C. TCP 面向连接，UDP 无连接。
D. TCP 实现流量控制和拥塞控制；UDP 本身都不实现。

#### Q2(3) — 停等：由利用率反求分组长度

范围内

来源：[期中回忆整理卷, PDF 12](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

原资料星号补全／改编题。配套编辑记录明确说明这些停等参数为新拟，不能当作找回的历史原题数值。

接收方立即发送确认（Acknowledgment，ACK）；发送方始终有数据，收到确认立即发下一包。忽略 ACK 发送、处理与排队时延；速率采用十进制。

无丢失的停等（stop-and-wait）发送方速率为 $R=800\,\mathrm{kbit/s}$，单程传播时延 $d=3\,\mathrm{ms}$。哪一分组长度使发送方利用率（sender utilization）为 $U=40\%$？

A. 240 字节；B. 400 字节；C. 480 字节；D. 800 字节。

#### Q3(1) — 协议的定义

范围内

来源：[期中回忆整理卷, PDF 13](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

写出课件中协议（protocol）定义的两个主要部分。

#### Q3(2) — 邮件提交与访问

范围内

来源：[期中回忆整理卷, PDF 13](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

哪些应用层协议用于：(a) 发件用户代理向发件邮件服务提交邮件；(b) 收件用户代理访问收件邮件服务中的邮件？按课件同时考虑传统邮件客户端与网页邮件。

#### Q3(3) — DNS 与 SMTP 使用的传输协议

范围内

来源：[期中回忆整理卷, PDF 13](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

第一空限定普通小型 DNS 查询。

依次写出普通小型 DNS 查询通常使用的传输协议，以及 SMTP 使用的传输协议。

#### Q3(4) — CDN 的部署策略

范围内

来源：[期中回忆整理卷, PDF 13](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

写出课件中的两种 CDN 服务器部署策略。

#### Q3(5) — 拥塞控制与流量控制：范围边界

部分在范围内

来源：[期中回忆整理卷, PDF 13](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

网络过载时，拥塞控制降低谁的发送速率？对于流量控制，谁的发送受到限制，保护的是谁的接收缓冲区？

#### Q3(6) — 封装的数据单位

范围内

来源：[期中回忆整理卷, PDF 14](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

使用课件封装图中的通用术语，依次写出应用层、传输层、网络层、链路层的协议数据单元名称。

#### Q3(7) — 可靠传输机制

范围内

来源：[期中回忆整理卷, PDF 14](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

在课件的可靠数据传输协议中，哪些机制用于：(a) 检测比特错误；(b) 告诉发送方分组已正确接收；(c) 在 rdt3.0 中从数据包或 ACK 丢失中恢复？

#### Q3(8) — HTTP 自适应流媒体

范围内

来源：[期中回忆整理卷, PDF 14](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

哪种基于 HTTP 的自适应流媒体技术，允许客户端随可用带宽变化选择编码码率？

#### Q3(9) — TCP 连接的分用

范围内

来源：[期中回忆整理卷, PDF 14](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

忠实重述所提供整理练习版的本小题。原题带星号，表示内容经过补全或改编；此处未另加数值条件。

TCP 使用哪四个字段，将收到的报文段分解到已建立连接对应的 socket？

#### Q4(1) — 不等速链路存储转发：第 1 问

范围内

来源：[期中回忆整理卷, PDF 15](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

所给整理版已规范文件／分组单位并补齐处理模型；回忆版保留其每段 3 ms 的传播值。本解答未另加数值假设。

收全整包后才处理并转发；忽略首部和其他流量。不同链路可同时发送，处理当前包可与发送更早的包重叠。从 A 发出首比特计时，至 B 收到末比特结束；1 kB = 1000 字节。

A 将 6 kB 文件分成四个等长的 1500 字节分组，经三条存储转发（store-and-forward）链路发给 B。每条链路传播时延均为 $3\,\mathrm{ms}$，原速率为 $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$。

忽略处理时延，求整个文件的到达时间。

#### Q4(2) — 不等速链路存储转发：第 2 问

范围内

来源：[期中回忆整理卷, PDF 15](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

所给整理版已规范文件／分组单位并补齐处理模型；回忆版保留其每段 3 ms 的传播值。本解答未另加数值假设。

收全整包后才处理并转发；忽略首部和其他流量。不同链路可同时发送，处理当前包可与发送更早的包重叠。从 A 发出首比特计时，至 B 收到末比特结束；1 kB = 1000 字节。

A 将 6 kB 文件分成四个等长的 1500 字节分组，经三条存储转发（store-and-forward）链路发给 B。每条链路传播时延均为 $3\,\mathrm{ms}$，原速率为 $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$。

现设 $R_2=250\,\mathrm{kbit/s}$，两台交换机每次均先收齐分组，再处理 3 ms，之后向下一链路发送。求新的总时间。

#### Q5(1) — 客户端—服务器文件分发

范围内

来源：[期中回忆整理卷, PDF 16](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=16).

所给整理版已规范文件单位和上传／下载方向。两份资料参数与模型相同，不能据此当作两次独立真实考试的出现频率。

采用理想流体模型；全部节点持续在线，数据收到即可转发。网络核心不是瓶颈，忽略协议开销与传播；单位采用十进制。

将 $F=30\,\mathrm{Gbit}$ 文件分发给 $N=1000$ 个节点。服务器上传速率 $u_s=30\,\mathrm{Mbit/s}$；每个节点下载速率 $d_i=2\,\mathrm{Mbit/s}$，上传速率 $u_i=300\,\mathrm{kbit/s}$。

求客户端—服务器（client-server，C/S）模式的最小分发时间。

#### Q5(2) — 对等网络文件分发

范围内

来源：[期中回忆整理卷, PDF 16](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=16).

所给整理版已规范文件单位和上传／下载方向。两份资料参数与模型相同，不能据此当作两次独立真实考试的出现频率。

采用理想流体模型；全部节点持续在线，数据收到即可转发。网络核心不是瓶颈，忽略协议开销与传播；单位采用十进制。

将 $F=30\,\mathrm{Gbit}$ 文件分发给 $N=1000$ 个节点。服务器上传速率 $u_s=30\,\mathrm{Mbit/s}$；每个节点下载速率 $d_i=2\,\mathrm{Mbit/s}$，上传速率 $u_i=300\,\mathrm{kbit/s}$。

求对等网络（Peer-to-Peer，P2P）模式的最小分发时间，先列全部下界，再取最大值。

#### Q6 — 空缓存 DNS 与单对象 HTTP

范围内

来源：[期中回忆整理卷, PDF 17](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=17).

所给补全版明确了 DNS 层次、初始缓存和忽略时延；两份题目的模型与数值相同。

所有相关缓存初始为空；新建 TCP 连接并用 HTTP/1.1 获取一个无嵌入对象的 HTML 文件。忽略局域网、处理和发送时延，不计传输层安全（Transport Layer Security，TLS）与 TCP 关闭。

H 请求 `http://www.abc.com/index.html`。H 向本地解析器递归查询（recursive query）；本地解析器再依次向根、`.com` 顶级域（Top-Level Domain，TLD）和 `abc.com` 权威服务器进行三次串行迭代查询（iterative query）。每次外部域名系统（Domain Name System，DNS）查询往返时间（Round-Trip Time，RTT）均为 10 ms；H 到网页服务器的 RTT 也为 10 ms。

从点击到收到唯一的 HTML 对象需多久？分别列 DNS 与超文本传输协议（Hypertext Transfer Protocol，HTTP）部分。

#### Q7 — 历史拓展：简化 TCP Reno 增长模型

超出 3.4 范围

来源：[期中回忆整理卷, PDF 18](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=18).

原资料星号历史拓展题。配套编辑记录说明 Reno 曲线为配合明示模型而重建；既不是已核实历史曲线，也不据此扩大当前考试范围。

**超出本次截至 3.4 的范围。** 按原页曲线及其简化逐轮模型作答。拥塞窗口（congestion window，$cwnd$）是每轮开始时的值，以最大报文段长度（Maximum Segment Size，MSS）为单位，每轮持续一个往返时间（Round-Trip Time，RTT）。初始慢启动阈值（slow-start threshold）$ssthresh=32$。低于阈值时慢启动（slow start）每轮倍增至阈值；达到或超过阈值时拥塞避免（congestion avoidance）每轮加 1 MSS。三个重复确认使窗口和阈值减半；超时则阈值取丢包前窗口一半、窗口重置为 1。发送窗口已用满，忽略快速恢复瞬态。

1. 列出慢启动增长区间，包含端点轮次。
2. 列出拥塞避免增长区间。
3. 第 16 轮末出现何种丢包信号？
4. 第 18 轮阈值是多少？

#### Q8 — 周期性确认丢失的完整 GBN／SR 时序

范围内

来源：[期中回忆整理卷, PDF 19](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=19).

原资料星号补全题。配套编辑记录说明这些计时和确认规则为使问题可确定而补齐。本处整理的是所给完整 Q8，区别于此前章节中据其思路改编的简短停等题。

上方完整保留原题七条时序、丢失、窗口和计时规则；原 PDF 下一物理页为画图答题区。两份补全练习版的本题模型完全相同。

A 只向 B 发送分组 0–6。比较回退 N 帧（Go-Back-N，GBN）与选择重传（Selective Repeat，SR）：画两种时序，标注数据、确认（Acknowledgment，ACK）、丢失与重传；直到 A 确认全部分组成功才结束。

1. 两者发送窗口 $N=4$，SR 接收窗口也为 4；序号为 4 位。A 在 $t=0$ 发送分组 0。
2. 所有数据发送成功；成功的数据与 ACK 单程均耗时一个单位，B 收到分组立即 ACK。
3. B 在 $t=0,3,6,9,\ldots$ 发出的 ACK 丢失，其余成功。按 ACK 的**发送时刻**判丢失，不按到达时刻。
4. 定时器自最近启动起 5 个单位后到期；2 启动则 7 到期。
5. 每个整数时刻 A 先处理超时、后处理到达 ACK。若本时刻重传，就不发新数据；否则窗口允许时至多发一包新数据。同时到达按序号升序处理。
6. GBN 发出首个未确认包时启动单个计时器；推进窗口的 ACK 到达后，仍有未确认包则重启，否则停止。超时重传全部未确认包并重启计时器。SR 对每个包独立计时，每次发送或重传都启动或重启该包计时器。
7. GBN 的 ACK $k$ 累计确认至 $k$；SR 的 ACK $k$ 只确认 $k$。SR 收到重复数据仍须再确认，且不向应用重复交付。

### 解答

#### Q1(1) — UDP 的时延保证

范围内

**错误。**User Datagram Protocol（UDP，用户数据报协议）不保证交付截止时间、成功交付或最低吞吐量。协议开销小可能有利于某些应用，但不能据此保证分组何时到达。

Week3-Application(1).pdf，PDF 物理第 35 页。

#### Q1(2) — SMTP 的传输方向

范围内

**错误。**Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）以推送（push）方式传递邮件。传统收件客户端通过 Post Office Protocol Version 3（POP3，邮局协议第 3 版）或 Internet Message Access Protocol（IMAP，互联网邮件访问协议）访问邮件；网页邮箱的浏览器通过 Hypertext Transfer Protocol（HTTP，超文本传输协议）与网页邮件服务通信。

Week4-Application(1).pdf，PDF 物理第 43、47 页。

#### Q1(3) — 网络的网络

范围内

**正确。**互联网把分别管理的网络互联起来，其中包括接入网络和 Internet Service Provider（ISP，互联网服务提供商）的网络。一条端到端路径可以经过多个这样的网络。

#### Q2(1) — 分组交换的开销

范围内

**B：分组首部和逐包处理消耗资源。**首部（header）占用链路容量，交换设备还要处理每个分组。链路利用率取决于流量，并非总是很低。传播时延（propagation delay）为 $d/s$，由距离 $d$ 和传播速度 $s$ 决定；分组长度影响的是发送时延（transmission delay）$L/R$。分组交换可以连接异构端系统。

#### Q2(2) — 层号与通信端点

范围内

**B 错误。**网络层（network layer）提供主机到主机（host-to-host）的逻辑通信；传输层（transport layer）利用端口和多路复用／分解，将服务扩展到进程到进程（process-to-process）。五层自下而上为物理层 1、链路层 2、网络层 3、传输层 4、应用层 5。

Transmission Control Protocol（TCP，传输控制协议）面向连接，并提供流量控制与拥塞控制；UDP 无连接，本身不实现这两类控制。这些服务概览在第 3.4 节截止前已出现；TCP 控制算法的具体机制在本次范围外。

#### Q2(3) — 停等：由利用率反求分组长度

范围内

**B：400 字节。** 设每包发送时延（transmission delay）为 $x=L/R$。一个循环中发送方工作 $x$，其余时间等待数据和确认往返传播，共 $x+2d$：

$$
U=\frac{L/R}{L/R+2d},\qquad L=\frac{U}{1-U}(2d)R.
$$

$$
L=\frac{0.4}{0.6}\times0.006\,\mathrm{s}\times800000\,\mathrm{bit/s}=3200\,\mathrm{bit}=400\,\mathrm{bytes}.
$$

复核：每包发送 4 ms，往返传播 6 ms，因此 $4/(4+6)=0.4$。这里往返时间（Round-Trip Time，RTT）指往返传播，数据发送时延已单独计算；比特（bit）换成字节（byte）要除以 8。

Week7-Transport(1).pdf，PDF 物理第 33–36 页：停等性能。

#### Q3(1) — 协议的定义

范围内

**第一，网络实体之间交换报文的格式和顺序；第二，发送或接收报文、或发生其他事件时采取的动作。**答题要同时包含“交换什么报文、按什么顺序”和“相应采取什么动作”，只写报文格式不完整。

Week1-Introduction.pdf，PDF 物理第 38 页。

#### Q3(2) — 邮件提交与访问

范围内

| 操作 | 传统邮件客户端 | 网页邮箱浏览器 |
| --- | --- | --- |
| (a) 提交邮件 | SMTP | HTTP |
| (b) 访问收件 | POP3 或 IMAP | HTTP |

Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）负责邮件传递；Post Office Protocol Version 3（POP3，邮局协议第 3 版）和 Internet Message Access Protocol（IMAP，互联网邮件访问协议）负责邮件访问；Hypertext Transfer Protocol（HTTP，超文本传输协议）用于浏览器与网页邮箱交互。两种模型的邮件服务器之间都使用 SMTP。先分清通信的两端，再选协议。

Week4-Application(1).pdf，PDF 物理第 43、47 页。

#### Q3(3) — DNS 与 SMTP 使用的传输协议

范围内

**UDP；TCP。**普通小型 Domain Name System（DNS，域名系统）查询通常使用 User Datagram Protocol（UDP，用户数据报协议）；Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）使用 Transmission Control Protocol（TCP，传输控制协议）。DNS 也支持 TCP，答题要保留“普通小型查询、通常使用”的条件。

#### Q3(4) — CDN 的部署策略

范围内

**Enter deep（深入接入网络）；bring home（集中部署于交换点）。**Content Distribution Network（CDN，内容分发网络）在不同地点存储并提供内容副本。Enter deep 把服务器放到许多接入网络内部，靠近用户；bring home 在 Internet Exchange Point（IXP，互联网交换点）部署较少的大型集群。重点区别是部署位置与分散程度。

Week5-Application.pdf，PDF 物理第 57 页。

#### Q3(5) — 拥塞控制与流量控制：范围边界

部分在范围内

**拥塞控制（congestion control）在网络过载时降低发送方的速率；流量控制（flow control）限制发送方的发送，保护接收方的接收缓冲区（receive buffer）。**两者关注的约束分别来自网络和接收端。

**范围：**截止前课件明确介绍了拥塞控制的服务含义，并列出流量控制名称，保留这一概览。接收窗口的详细运行及 TCP 窗口计算属于后续 TCP 章节，本次不增加为必学要求。配套整理答案提到接收方通告窗口，该细节在此仅标为范围外参考。

Week3-Application(1).pdf，PDF 物理第 35 页；Week6-Transport.pdf，PDF 物理第 32 页（仅服务概览）。

#### Q3(6) — 封装的数据单位

范围内

**Message（报文）；segment（报文段）；datagram（数据报）；frame（帧）。**这是课件封装图中的 Protocol Data Unit（PDU，协议数据单元）通用名称，按题目要求自上而下排列。具体讨论 UDP 时也会使用“UDP datagram”，本题按课件通用图填写。

Week2-Introduction 3.pdf，PDF 物理第 41 页。

#### Q3(7) — 可靠传输机制

范围内

**(a) Checksum（校验和）；(b) acknowledgment（ACK，确认）；(c) timeout and retransmission（超时与重传）。**Reliable Data Transfer（rdt，可靠数据传输）用校验和检测错误，用确认反馈正确接收；等待的 ACK 未到，发送方计时器超时后重传。Sequence number（序列号）帮助接收方识别重复分组，避免重复交付。只做校验和检测无法恢复已经丢失的分组。

#### Q3(8) — HTTP 自适应流媒体

范围内

**DASH：Dynamic Adaptive Streaming over HTTP（基于 HTTP 的动态自适应流）。**服务器把视频分成块，并保存不同编码码率的版本。客户端查看清单（manifest），根据可用带宽为每个块请求合适版本；网络条件变化时可调整码率。HTTP 的全称为 Hypertext Transfer Protocol（超文本传输协议）。

Week5-Application.pdf，PDF 物理第 52 页。

#### Q3(9) — TCP 连接的分用

范围内

**源 IP 地址、源端口号、目的 IP 地址、目的端口号。**Transmission Control Protocol（TCP，传输控制协议）通过这四元组（four-tuple）识别已建立连接。Internet Protocol（IP，互联网协议）地址标识主机，端口区分主机内的传输端点；仅凭目的端口无法区分服务器上的所有已接受连接。

Week6-Transport.pdf，PDF 物理第 50 页。

#### Q4(1) — 不等速链路存储转发：第 1 问

范围内

**123 ms。** 十进制单位下，$L=1500\times8=12000\,\mathrm{bit}$，文件共有 $6000/1500=4$ 包。三条链路每包发送时延依次为24、12、6 ms。每次向下一链路发送，必须同时满足“整包已收到且处理完”和“链路已空闲”：

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

再加本链路发送时延与传播时延，得到下一处整包到达时刻。下表全部以 ms 为单位，区间只表示发送，不包含传播。

| 分组 | 链路 1 发送 | 链路 2 发送 | 链路 3 发送 | B 收全 |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 27–39 | 42–48 | 51 |
| 2 | 24–48 | 51–63 | 66–72 | 75 |
| 3 | 48–72 | 75–87 | 90–96 | 99 |
| 4 | 72–96 | 99–111 | 114–120 | 123 |

$$
T_{\mathrm{first}}=24+12+6+3\times3=51\,\mathrm{ms}.
$$

$$
T=51+(4-1)\times24=123\,\mathrm{ms}.
$$

第一条链路为瓶颈（bottleneck），上表核实后续分组每隔 24 ms 到达。

不能直接套等速链路公式，也不能把单包全程时间乘以四，否则会漏掉流水线（pipelining）的并行。回忆版每段传播是 3 ms，21fall 练习版是 2 ms；两版最终答案因此相差 3 ms。

Week1-Introduction.pdf，PDF 物理第 64 页；Week2-Introduction 3.pdf，PDF 物理第 21–28 页：存储转发与时延。

#### Q4(2) — 不等速链路存储转发：第 2 问

范围内

**237 ms。** 十进制单位下，$L=1500\times8=12000\,\mathrm{bit}$，文件共有 $6000/1500=4$ 包。三条链路每包发送时延依次为24、48、6 ms。每次向下一链路发送，必须同时满足“整包已收到且处理完”和“链路已空闲”：

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

再加本链路发送时延与传播时延，得到下一处整包到达时刻。下表全部以 ms 为单位，区间只表示发送，不包含传播。

| 分组 | 链路 1 发送 | 链路 2 发送 | 链路 3 发送 | B 收全 |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 30–78 | 84–90 | 93 |
| 2 | 24–48 | 78–126 | 132–138 | 141 |
| 3 | 48–72 | 126–174 | 180–186 | 189 |
| 4 | 72–96 | 174–222 | 228–234 | 237 |

$$
T_{\mathrm{first}}=24+48+6+3\times3+2\times3=93\,\mathrm{ms}.
$$

$$
T=93+(4-1)\times48=237\,\mathrm{ms}.
$$

中间链路成为瓶颈（bottleneck）。本模型中它每包需 48 ms，比其他发送和处理时间都长；准备过程允许与前包发送重叠，上表核实了后续到达间隔为 48 ms。

不能直接套等速链路公式，也不能把单包全程时间乘以四，否则会漏掉流水线（pipelining）的并行。回忆版每段传播是 3 ms，21fall 练习版是 2 ms；两版最终答案因此相差 3 ms。

Week1-Introduction.pdf，PDF 物理第 64 页；Week2-Introduction 3.pdf，PDF 物理第 21–28 页：存储转发与时延。

#### Q5(1) — 客户端—服务器文件分发

范围内

服务器必须上传 $N$ 份完整文件，每个客户端还必须下载一份，因此有两个独立下界：

$$
\frac{NF}{u_s}=\frac{1000\times30\times10^9}{30\times10^6}=1000000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=\frac{30\times10^9}{2\times10^6}=15000\,\mathrm{s}.
$$

$$
D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}=1000000\,\mathrm{s}\approx277.78\,\mathrm{h}.
$$

瓶颈为服务器上传。理想模型下，可给 1000 个客户端各分配 0.03 Mbit/s，低于各自 2 Mbit/s 下载限制，全部在 1,000,000 s 完成，说明该下界可达到。此模式不使用节点上传能力。文件单位已是比特，不需要乘 8。

Week5-Application.pdf，PDF 物理第 33–37 页：文件分发下界。

#### Q5(2) — 对等网络文件分发

范围内

三个下界分别来自：服务器至少上传一份完整文件；每个节点至少下载一份；服务器与节点合计上传 $NF$ 比特。

$$
\frac{F}{u_s}=1000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=15000\,\mathrm{s}.
$$

$$
u_s+\sum_{i=1}^{N}u_i=30+1000\times0.3=330\,\mathrm{Mbit/s}.
$$

$$
\frac{NF}{u_s+\sum_i u_i}=\frac{1000\times30\times10^9}{330\times10^6}\approx90909.09\,\mathrm{s}.
$$

$$
D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_i u_i}\right\}\approx90909.1\,\mathrm{s}\approx25.25\,\mathrm{h}.
$$

限制来自总上传能力。题设理想流体模型（ideal fluid model）允许达到这些下界；实际分组调度、协议开销和节点离线可能使耗时增加。分母相加的是上传速率；每个节点的下载速率形成另一独立下界。

Week5-Application.pdf，PDF 物理第 33–37 页：文件分发下界。

#### Q6 — 空缓存 DNS 与单对象 HTTP

范围内

**50 ms。** 三次外部 DNS 交互串行进行，耗时 $3\times10=30\,\mathrm{ms}$。新建传输控制协议（Transmission Control Protocol，TCP）连接耗费一个网页 RTT；按忽略对象发送时延的模型，随后 HTTP 请求到对象响应再用一个网页 RTT。

| 阶段 | 耗时 | 从点击起完成时刻 |
| --- | --- | --- |
| 根查询 | 10 ms | 10 ms |
| .com 顶级域查询 | 10 ms | 20 ms |
| 权威查询 | 10 ms | 30 ms |
| TCP 建连 | 10 ms | 40 ms |
| HTTP 请求与对象响应 | 10 ms | 50 ms |

$$
T=T_{\mathrm{DNS}}+T_{\mathrm{HTTP}}=3(10)+2(10)=50\,\mathrm{ms}.
$$

本地递归请求无需再加一个 RTT，因为题目明确忽略局域网（Local Area Network，LAN）时延。“H 递归查询”与“本地解析器迭代查询”说的是不同两段。此题没有嵌入对象；DNS 命中缓存或已建立连接都会改变题设。

Week3-Application(1).pdf，PDF 物理第 50–53 页：HTTP 计时；Week4-Application(1).pdf，PDF 物理第 57、61–64 页：DNS 层次与查询。

#### Q7 — 历史拓展：简化 TCP Reno 增长模型

超出 3.4 范围

**仅作可选参考。**(1) 慢启动增长区间是第 1–6 与 23–26 轮，对应 $1,2,4,8,16,32$ 和 $1,2,4,8$。(2) 拥塞避免增长区间是第 6–16 与 17–22 轮，每轮加 1；第 6 轮是两段增长的共同端点，不表示同时执行两种规则。(3) 第 16 轮后是三个重复 ACK，因为窗口从 42 减为 21，而非重置为 1。(4) 第 18 轮 $ssthresh=42/2=21\,\mathrm{MSS}$。

第 22 轮后的 26 到 1 是超时，新阈值为 $26/2=13$。以上只针对本补全练习版的规范化曲线；详细 Reno 模型保留在备份范围。

#### Q8 — 周期性确认丢失的完整 GBN／SR 时序

范围内

#### GBN：后续累计确认覆盖丢失的确认

下表 Dk 表示数据分组 k，R 表示重传，* 表示 ACK 丢失。时间单位为题设的抽象单位。

| 时刻 | A 收到 ACK | A 发送数据 | B 发出 ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | D6 | ACK5* |
| 7 | — | — | ACK6 |
| 8 | ACK6 | — | — |

3 时发出的 ACK2 丢失，但 5 时到达的 ACK3 累计确认 0–3；6 时发出的 ACK5 丢失，但 8 时的 ACK6 覆盖了它。有效推进的 ACK 不断在到期前重启计时器。B 在 7 收齐数据，A 在 $t=8$ 确认完成。共**发送数据 7 次、ACK 7 次、重传 0 次**，丢失 ACK 也计入发送次数。

#### SR：丢失的逐包确认需要对应包超时重传

| 时刻 | A 收到 ACK | A 发送数据 | B 发出 ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | — | ACK5* |
| 7 | — | D2R | — |
| 8 | — | — | ACK2 |
| 9 | ACK2 | D6 | — |
| 10 | — | D5R | ACK6 |
| 11 | ACK6 | — | ACK5 |
| 12 | ACK5 | — | — |

6 时 A 已分别收到 0、1、3、4 的 ACK，却没收到 ACK2；基序号（base）仍为 2，发送窗为 [2,5]，暂时不能发送 6。分组 2 初次在 2 发送，因此在 $2+5=7$ 超时重传。B 在 8 收到重复 2，只重发 ACK、不重复交付；9 时 ACK2 到 A，基序号越过已确认的 3、4，A 才能发送 6。

分组 5 初次在 5 发送，在 $5+5=10$ 超时重传。11 时到达的 ACK6 只确认 6，不能替代 ACK5；直到 12 收到 ACK5，A 才确认全部完成。B 在 10 收齐全部原始数据，A 在 $t=12$ 确认完成。共**数据 9 次、ACK 9 次、重传 2 次（分组 2 和 5）**。

SR 的原始数据均按序到达；之后重复的 2、5 落在接收方上一窗口内，仍应重发 ACK。不要用 ACK3 替代丢失的 SR ACK2，也要分清“B 收齐”和“A 知道全部成功”。判丢失与同刻事件优先级以本题明示规则为准。

Week7-Transport(1).pdf，PDF 物理第 38–41 页（GBN）、44–49 页（SR 与对照）。

## 21fall 期中整理卷

### 题目

#### Q1(1) — 服务器也是端系统

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：Web 服务器是端系统。

#### Q1(2) — HTTP 无状态

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：HTTP 是无状态协议。

#### Q1(3) — SMTP 的传输方向

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：SMTP 是拉取式协议。

#### Q1(4) — UDP 的时延保证

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：UDP 向应用提供时延保证。

#### Q1(5) — 没有正文的 HTTP 响应

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：每条 HTTP 响应都包含报文正文。

#### Q1(6) — TCP 序号与 ACK 字段——范围外

超出 3.4 范围

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：A 向 B 发送 TCP 段，序号为 20，含 8 字节数据。同一个 A 到 B 的段中，ACK 字段必为 28。

#### Q1(7) — 本地 DNS 缓存

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：本地 DNS 服务器不使用缓存。

#### Q1(8) — 网络的网络

范围内

来源：[21fall 期中整理卷, PDF 12](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=12).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

判断正误：互联网是由多个网络互联构成的网络。

#### Q2(1) — 先查询哪台 DNS 服务器？

范围内

来源：[21fall 期中整理卷, PDF 13](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

主机需要解析 `www.computernetwork.com`，且没有缓存答案。配置的本地 DNS 为 `202.120.66.68`，顶级域服务器为 `11.2.8.6`，权威服务器为 `202.113.16.10`。主机首先查询哪一个？

A. 202.120.66.68（默认 DNS）
B. 11.2.8.6（顶级域 DNS）
C. 202.113.16.10（权威 DNS）
D. 任意一个，没有先后之分。

#### Q2(2) — 分组交换的开销

范围内

来源：[21fall 期中整理卷, PDF 13](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

以下哪一项属于分组交换（packet switching）本身会引入的开销？单选。

A. 链路利用率总是很低。
B. 分组首部和逐包处理消耗资源。
C. 传播时延由分组长度决定。
D. 无法连接异构端系统。

#### Q2(3) — 层号与通信端点

范围内

来源：[21fall 期中整理卷, PDF 13](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=13).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

下列哪一项错误？五层模型从物理层向上计数。

A. 传输层是第 4 层。
B. 传输层提供主机到主机、而非进程到进程的逻辑通信。
C. TCP 面向连接，UDP 无连接。
D. TCP 实现流量控制和拥塞控制；UDP 本身都不实现。

#### Q2(4) — 选择重传：安全窗口大小

范围内

来源：[21fall 期中整理卷, PDF 14](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

忠实重述所给练习题；未另增数值条件。

发送窗口与接收窗口等大，序号按模 32 循环使用。

选择重传（Selective Repeat，SR）使用 5 位序号，发送窗口与接收窗口等大。最大安全窗口是多少？

A. 15；B. 16；C. 31；D. 32。

#### Q2(5) — TCP 字节累计确认——范围外

超出 3.4 范围

来源：[21fall 期中整理卷, PDF 14](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

忠实重述所提供整理练习版的本小题。原题带星号，表示内容经过补全或改编；此处未另加数值条件。

所有更早字节已到达；三段依序到达；SYN 和 FIN 均未置位。

A 发送三个 TCP 数据段：$\mathrm{SEQ}=92$、8 字节；$\mathrm{SEQ}=100$、20 字节；$\mathrm{SEQ}=120$、40 字节，SYN 和 FIN 均未置位。B 已收到所有更早字节，并依序收到这三个段。收到第三段后，B 的累计确认号应为多少？

A. 100
B. 120
C. 140
D. 160

#### Q2(6) — 停等：由利用率反求分组长度

范围内

来源：[21fall 期中整理卷, PDF 14](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=14).

原资料星号补全／改编题。配套编辑记录明确说明这些停等参数为新拟，不能当作找回的历史原题数值。

接收方立即发送确认（Acknowledgment，ACK）；发送方始终有数据，收到确认立即发下一包。忽略 ACK 发送、处理与排队时延；速率采用十进制。

无丢失的停等（stop-and-wait）发送方速率为 $R=800\,\mathrm{kbit/s}$，单程传播时延 $d=3\,\mathrm{ms}$。哪一分组长度使发送方利用率（sender utilization）为 $U=40\%$？

A. 240 字节；B. 400 字节；C. 480 字节；D. 800 字节。

#### Q3(1) — 协议的定义

范围内

来源：[21fall 期中整理卷, PDF 15](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

写出课件中协议（protocol）定义的两个主要部分。

#### Q3(2) — 封装的数据单位

范围内

来源：[21fall 期中整理卷, PDF 15](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

使用课件封装图中的通用术语，依次写出应用层、传输层、网络层、链路层的协议数据单元名称。

#### Q3(3) — DNS 与 SMTP 使用的传输协议

范围内

来源：[21fall 期中整理卷, PDF 15](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

第一空限定普通小型 DNS 查询。

依次写出普通小型 DNS 查询通常使用的传输协议，以及 SMTP 使用的传输协议。

#### Q3(4) — 邮件提交与访问

范围内

来源：[21fall 期中整理卷, PDF 15](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

哪些应用层协议用于：(a) 发件用户代理向发件邮件服务提交邮件；(b) 收件用户代理访问收件邮件服务中的邮件？按课件同时考虑传统邮件客户端与网页邮件。

#### Q3(5) — 可靠传输机制

范围内

来源：[21fall 期中整理卷, PDF 15](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=15).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

在课件的可靠数据传输协议中，哪些机制用于：(a) 检测比特错误；(b) 告诉发送方分组已正确接收；(c) 在 rdt3.0 中从数据包或 ACK 丢失中恢复？

#### Q3(6) — HTTP 自适应流媒体

范围内

来源：[21fall 期中整理卷, PDF 16](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=16).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

哪种基于 HTTP 的自适应流媒体技术，允许客户端随可用带宽变化选择编码码率？

#### Q3(7) — CDN 的部署策略

范围内

来源：[21fall 期中整理卷, PDF 16](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=16).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

写出课件中的两种 CDN 服务器部署策略。

#### Q3(8) — 计算 UDP 与 TCP 服务器的 socket 数量

范围内

来源：[21fall 期中整理卷, PDF 16](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=16).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

按题设课件服务器模型计数；UDP 限定同一本地地址和端口。

采用课件中的服务器模型。UDP 服务器在同一本地 IP 地址和端口接收 $n$ 个客户端的数据报，最少需要多少个服务器 socket？TCP 服务器维护 $n$ 个已接受连接及一个 welcoming（监听）socket，共有多少个服务器 socket？

#### Q3(9) — 拥塞控制与流量控制：范围边界

部分在范围内

来源：[21fall 期中整理卷, PDF 16](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=16).

忠实重述所提供整理练习版的本小题。尚未独立证实其与历史原卷逐字一致；没有星号也不代表已核实原卷。

网络过载时，拥塞控制降低谁的发送速率？对于流量控制，谁的发送受到限制，保护的是谁的接收缓冲区？

#### Q4(1) — 不等速链路存储转发：第 1 问

范围内

来源：[21fall 期中整理卷, PDF 17](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=17).

所给整理版已规范文件／分组单位并补齐处理模型；回忆版保留其每段 3 ms 的传播值。本解答未另加数值假设。

收全整包后才处理并转发；忽略首部和其他流量。不同链路可同时发送，处理当前包可与发送更早的包重叠。从 A 发出首比特计时，至 B 收到末比特结束；1 kB = 1000 字节。

A 将 6 kB 文件分成四个等长的 1500 字节分组，经三条存储转发（store-and-forward）链路发给 B。每条链路传播时延均为 $2\,\mathrm{ms}$，原速率为 $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$。

忽略处理时延，求整个文件的到达时间。

#### Q4(2) — 不等速链路存储转发：第 2 问

范围内

来源：[21fall 期中整理卷, PDF 17](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=17).

所给整理版已规范文件／分组单位并补齐处理模型；回忆版保留其每段 3 ms 的传播值。本解答未另加数值假设。

收全整包后才处理并转发；忽略首部和其他流量。不同链路可同时发送，处理当前包可与发送更早的包重叠。从 A 发出首比特计时，至 B 收到末比特结束；1 kB = 1000 字节。

A 将 6 kB 文件分成四个等长的 1500 字节分组，经三条存储转发（store-and-forward）链路发给 B。每条链路传播时延均为 $2\,\mathrm{ms}$，原速率为 $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$。

现设 $R_2=250\,\mathrm{kbit/s}$，两台交换机每次均先收齐分组，再处理 3 ms，之后向下一链路发送。求新的总时间。

#### Q5(1) — 客户端—服务器文件分发

范围内

来源：[21fall 期中整理卷, PDF 18](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=18).

所给整理版已规范文件单位和上传／下载方向。两份资料参数与模型相同，不能据此当作两次独立真实考试的出现频率。

采用理想流体模型；全部节点持续在线，数据收到即可转发。网络核心不是瓶颈，忽略协议开销与传播；单位采用十进制。

将 $F=30\,\mathrm{Gbit}$ 文件分发给 $N=1000$ 个节点。服务器上传速率 $u_s=30\,\mathrm{Mbit/s}$；每个节点下载速率 $d_i=2\,\mathrm{Mbit/s}$，上传速率 $u_i=300\,\mathrm{kbit/s}$。

求客户端—服务器（client-server，C/S）模式的最小分发时间。

#### Q5(2) — 对等网络文件分发

范围内

来源：[21fall 期中整理卷, PDF 18](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=18).

所给整理版已规范文件单位和上传／下载方向。两份资料参数与模型相同，不能据此当作两次独立真实考试的出现频率。

采用理想流体模型；全部节点持续在线，数据收到即可转发。网络核心不是瓶颈，忽略协议开销与传播；单位采用十进制。

将 $F=30\,\mathrm{Gbit}$ 文件分发给 $N=1000$ 个节点。服务器上传速率 $u_s=30\,\mathrm{Mbit/s}$；每个节点下载速率 $d_i=2\,\mathrm{Mbit/s}$，上传速率 $u_i=300\,\mathrm{kbit/s}$。

求对等网络（Peer-to-Peer，P2P）模式的最小分发时间，先列全部下界，再取最大值。

#### Q6 — 空缓存 DNS 与单对象 HTTP

范围内

来源：[21fall 期中整理卷, PDF 19](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=19).

所给补全版明确了 DNS 层次、初始缓存和忽略时延；两份题目的模型与数值相同。

所有相关缓存初始为空；新建 TCP 连接并用 HTTP/1.1 获取一个无嵌入对象的 HTML 文件。忽略局域网、处理和发送时延，不计传输层安全（Transport Layer Security，TLS）与 TCP 关闭。

H 请求 `http://www.abc.com/index.html`。H 向本地解析器递归查询（recursive query）；本地解析器再依次向根、`.com` 顶级域（Top-Level Domain，TLD）和 `abc.com` 权威服务器进行三次串行迭代查询（iterative query）。每次外部域名系统（Domain Name System，DNS）查询往返时间（Round-Trip Time，RTT）均为 10 ms；H 到网页服务器的 RTT 也为 10 ms。

从点击到收到唯一的 HTML 对象需多久？分别列 DNS 与超文本传输协议（Hypertext Transfer Protocol，HTTP）部分。

#### Q7 — 历史拓展：简化 TCP Reno 增长模型

超出 3.4 范围

来源：[21fall 期中整理卷, PDF 20](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=20).

原资料星号历史拓展题。配套编辑记录说明 Reno 曲线为配合明示模型而重建；既不是已核实历史曲线，也不据此扩大当前考试范围。

**超出本次截至 3.4 的范围。** 按原页曲线及其简化逐轮模型作答。拥塞窗口（congestion window，$cwnd$）是每轮开始时的值，以最大报文段长度（Maximum Segment Size，MSS）为单位，每轮持续一个往返时间（Round-Trip Time，RTT）。初始慢启动阈值（slow-start threshold）$ssthresh=32$。低于阈值时慢启动（slow start）每轮倍增至阈值；达到或超过阈值时拥塞避免（congestion avoidance）每轮加 1 MSS。三个重复确认使窗口和阈值减半；超时则阈值取丢包前窗口一半、窗口重置为 1。发送窗口已用满，忽略快速恢复瞬态。

1. 列出慢启动增长区间，包含端点轮次。
2. 列出拥塞避免增长区间。
3. 第 16 轮末出现何种丢包信号？
4. 第 18 轮阈值是多少？

#### Q8 — 周期性确认丢失的完整 GBN／SR 时序

范围内

来源：[21fall 期中整理卷, PDF 21](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=21).

原资料星号补全题。配套编辑记录说明这些计时和确认规则为使问题可确定而补齐。本处整理的是所给完整 Q8，区别于此前章节中据其思路改编的简短停等题。

上方完整保留原题七条时序、丢失、窗口和计时规则；原 PDF 下一物理页为画图答题区。两份补全练习版的本题模型完全相同。

A 只向 B 发送分组 0–6。比较回退 N 帧（Go-Back-N，GBN）与选择重传（Selective Repeat，SR）：画两种时序，标注数据、确认（Acknowledgment，ACK）、丢失与重传；直到 A 确认全部分组成功才结束。

1. 两者发送窗口 $N=4$，SR 接收窗口也为 4；序号为 4 位。A 在 $t=0$ 发送分组 0。
2. 所有数据发送成功；成功的数据与 ACK 单程均耗时一个单位，B 收到分组立即 ACK。
3. B 在 $t=0,3,6,9,\ldots$ 发出的 ACK 丢失，其余成功。按 ACK 的**发送时刻**判丢失，不按到达时刻。
4. 定时器自最近启动起 5 个单位后到期；2 启动则 7 到期。
5. 每个整数时刻 A 先处理超时、后处理到达 ACK。若本时刻重传，就不发新数据；否则窗口允许时至多发一包新数据。同时到达按序号升序处理。
6. GBN 发出首个未确认包时启动单个计时器；推进窗口的 ACK 到达后，仍有未确认包则重启，否则停止。超时重传全部未确认包并重启计时器。SR 对每个包独立计时，每次发送或重传都启动或重启该包计时器。
7. GBN 的 ACK $k$ 累计确认至 $k$；SR 的 ACK $k$ 只确认 $k$。SR 收到重复数据仍须再确认，且不向应用重复交付。

### 解答

#### Q1(1) — 服务器也是端系统

范围内

**正确。**Web 服务器是在网络边缘运行应用程序的主机。端系统（end system）包括服务器和用户设备，这个词的范围包含通信双方。

#### Q1(2) — HTTP 无状态

范围内

**正确。**Hypertext Transfer Protocol（HTTP，超文本传输协议）本身不要求服务器保留客户端先前请求的历史。Cookie 和服务器记录可把多个请求关联到应用状态（application state），所以网站可以在使用无状态 HTTP 的同时记住购物车。

#### Q1(3) — SMTP 的传输方向

范围内

**错误。**Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）以推送（push）方式传递邮件。传统收件客户端通过 Post Office Protocol Version 3（POP3，邮局协议第 3 版）或 Internet Message Access Protocol（IMAP，互联网邮件访问协议）访问邮件；网页邮箱的浏览器通过 Hypertext Transfer Protocol（HTTP，超文本传输协议）与网页邮件服务通信。

Week4-Application(1).pdf，PDF 物理第 43、47 页。

#### Q1(4) — UDP 的时延保证

范围内

**错误。**User Datagram Protocol（UDP，用户数据报协议）不保证交付截止时间、成功交付或最低吞吐量。协议开销小可能有利于某些应用，但不能据此保证分组何时到达。

Week3-Application(1).pdf，PDF 物理第 35 页。

#### Q1(5) — 没有正文的 HTTP 响应

范围内

**错误。**HEAD 请求的响应没有报文正文（message body）；`304 Not Modified` 响应也是例子。Hypertext Transfer Protocol（HTTP，超文本传输协议）的响应首部与响应正文是不同部分，并非每种响应都带正文。

#### Q1(6) — TCP 序号与 ACK 字段——范围外

超出 3.4 范围

**范围外：本题考查第 3.4 节之后 TCP 的字节序号与确认语义。**

参考答案：**错误。**Transmission Control Protocol（TCP，传输控制协议）在 A$\to$B 报文段中的 acknowledgment（ACK，确认）字段，描述 A 期待从 B 收到的下一字节，因此不能由 A 当前发送的序号推出。如果另外假设 B 已收到 A 截至字节 27 的全部数据，且没有更多后续字节，那么 B 回复 A 的确认号才为 28；那是 B$\to$A 的报文段；原 A$\to$B 段的确认字段仍须根据反向数据判断。

#### Q1(7) — 本地 DNS 缓存

范围内

**错误。**本地 Domain Name System（DNS，域名系统）解析器会在 Time To Live（TTL，生存时间）有效期内缓存记录。有效缓存可减少上游查询和响应时间。题目明确“缓存初始为空”时，计算首次查询就要按这个条件处理。

#### Q1(8) — 网络的网络

范围内

**正确。**互联网把分别管理的网络互联起来，其中包括接入网络和 Internet Service Provider（ISP，互联网服务提供商）的网络。一条端到端路径可以经过多个这样的网络。

#### Q2(1) — 先查询哪台 DNS 服务器？

范围内

**A：202.120.66.68，即配置的本地 DNS 解析器。**在题目的 Domain Name System（DNS，域名系统）模型中，主机先问本地解析器，再由解析器根据缓存或层次体系找到答案，按需要查询 Top-Level Domain（TLD，顶级域）和权威服务器。要区分“主机先问谁”和“解析器随后向上游问谁”。

#### Q2(2) — 分组交换的开销

范围内

**B：分组首部和逐包处理消耗资源。**首部（header）占用链路容量，交换设备还要处理每个分组。链路利用率取决于流量，并非总是很低。传播时延（propagation delay）为 $d/s$，由距离 $d$ 和传播速度 $s$ 决定；分组长度影响的是发送时延（transmission delay）$L/R$。分组交换可以连接异构端系统。

#### Q2(3) — 层号与通信端点

范围内

**B 错误。**网络层（network layer）提供主机到主机（host-to-host）的逻辑通信；传输层（transport layer）利用端口和多路复用／分解，将服务扩展到进程到进程（process-to-process）。五层自下而上为物理层 1、链路层 2、网络层 3、传输层 4、应用层 5。

Transmission Control Protocol（TCP，传输控制协议）面向连接，并提供流量控制与拥塞控制；UDP 无连接，本身不实现这两类控制。这些服务概览在第 3.4 节截止前已出现；TCP 控制算法的具体机制在本次范围外。

#### Q2(4) — 选择重传：安全窗口大小

范围内

**B：16 个分组。** 5 位共有 $M=2^5=32$ 个序号。两端窗口均为 $W$ 时，SR 的序号空间必须能区分当前接收窗口与可能重传的上一窗口：

$$
2W\le M,\qquad W_{\max}=\frac{32}{2}=16.
$$

窗口过大会使序号回绕（sequence-number wraparound）后的旧重传被误认成新数据。限制是序号空间的一半，不能直接取最大序号值 31。

Week7-Transport(1).pdf，PDF 物理第 44–48 页：SR 与序号歧义。

#### Q2(5) — TCP 字节累计确认——范围外

超出 3.4 范围

**范围外：Transmission Control Protocol（TCP，传输控制协议）的具体字节编号属于后续 TCP 章节。**参考答案：**D，160。**三段依次含字节 92–99、100–119、120–159；acknowledgment（ACK，确认）表示下一个期待字节，所以 $\mathrm{ACK}=120+40=160$。题设说明 SYN（synchronize，同步）与 FIN（finish，结束）标志未置位，避免这两个控制标志额外占用序号空间。

#### Q2(6) — 停等：由利用率反求分组长度

范围内

**B：400 字节。** 设每包发送时延（transmission delay）为 $x=L/R$。一个循环中发送方工作 $x$，其余时间等待数据和确认往返传播，共 $x+2d$：

$$
U=\frac{L/R}{L/R+2d},\qquad L=\frac{U}{1-U}(2d)R.
$$

$$
L=\frac{0.4}{0.6}\times0.006\,\mathrm{s}\times800000\,\mathrm{bit/s}=3200\,\mathrm{bit}=400\,\mathrm{bytes}.
$$

复核：每包发送 4 ms，往返传播 6 ms，因此 $4/(4+6)=0.4$。这里往返时间（Round-Trip Time，RTT）指往返传播，数据发送时延已单独计算；比特（bit）换成字节（byte）要除以 8。

Week7-Transport(1).pdf，PDF 物理第 33–36 页：停等性能。

#### Q3(1) — 协议的定义

范围内

**第一，网络实体之间交换报文的格式和顺序；第二，发送或接收报文、或发生其他事件时采取的动作。**答题要同时包含“交换什么报文、按什么顺序”和“相应采取什么动作”，只写报文格式不完整。

Week1-Introduction.pdf，PDF 物理第 38 页。

#### Q3(2) — 封装的数据单位

范围内

**Message（报文）；segment（报文段）；datagram（数据报）；frame（帧）。**这是课件封装图中的 Protocol Data Unit（PDU，协议数据单元）通用名称，按题目要求自上而下排列。具体讨论 UDP 时也会使用“UDP datagram”，本题按课件通用图填写。

Week2-Introduction 3.pdf，PDF 物理第 41 页。

#### Q3(3) — DNS 与 SMTP 使用的传输协议

范围内

**UDP；TCP。**普通小型 Domain Name System（DNS，域名系统）查询通常使用 User Datagram Protocol（UDP，用户数据报协议）；Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）使用 Transmission Control Protocol（TCP，传输控制协议）。DNS 也支持 TCP，答题要保留“普通小型查询、通常使用”的条件。

#### Q3(4) — 邮件提交与访问

范围内

| 操作 | 传统邮件客户端 | 网页邮箱浏览器 |
| --- | --- | --- |
| (a) 提交邮件 | SMTP | HTTP |
| (b) 访问收件 | POP3 或 IMAP | HTTP |

Simple Mail Transfer Protocol（SMTP，简单邮件传输协议）负责邮件传递；Post Office Protocol Version 3（POP3，邮局协议第 3 版）和 Internet Message Access Protocol（IMAP，互联网邮件访问协议）负责邮件访问；Hypertext Transfer Protocol（HTTP，超文本传输协议）用于浏览器与网页邮箱交互。两种模型的邮件服务器之间都使用 SMTP。先分清通信的两端，再选协议。

Week4-Application(1).pdf，PDF 物理第 43、47 页。

#### Q3(5) — 可靠传输机制

范围内

**(a) Checksum（校验和）；(b) acknowledgment（ACK，确认）；(c) timeout and retransmission（超时与重传）。**Reliable Data Transfer（rdt，可靠数据传输）用校验和检测错误，用确认反馈正确接收；等待的 ACK 未到，发送方计时器超时后重传。Sequence number（序列号）帮助接收方识别重复分组，避免重复交付。只做校验和检测无法恢复已经丢失的分组。

#### Q3(6) — HTTP 自适应流媒体

范围内

**DASH：Dynamic Adaptive Streaming over HTTP（基于 HTTP 的动态自适应流）。**服务器把视频分成块，并保存不同编码码率的版本。客户端查看清单（manifest），根据可用带宽为每个块请求合适版本；网络条件变化时可调整码率。HTTP 的全称为 Hypertext Transfer Protocol（超文本传输协议）。

Week5-Application.pdf，PDF 物理第 52 页。

#### Q3(7) — CDN 的部署策略

范围内

**Enter deep（深入接入网络）；bring home（集中部署于交换点）。**Content Distribution Network（CDN，内容分发网络）在不同地点存储并提供内容副本。Enter deep 把服务器放到许多接入网络内部，靠近用户；bring home 在 Internet Exchange Point（IXP，互联网交换点）部署较少的大型集群。重点区别是部署位置与分散程度。

Week5-Application.pdf，PDF 物理第 57 页。

#### Q3(8) — 计算 UDP 与 TCP 服务器的 socket 数量

范围内

**UDP：$1$ 个；TCP：$n+1$ 个。**按题设 User Datagram Protocol（UDP，用户数据报协议）模型，一个绑定于同一本地 Internet Protocol（IP，互联网协议）地址和端口的 socket（套接字）可接收全部客户端的数据报。Transmission Control Protocol（TCP，传输控制协议）服务器有一个监听 socket，另有 $n$ 个已接受连接各自的连接 socket。计数时要把监听 socket 算进去。

#### Q3(9) — 拥塞控制与流量控制：范围边界

部分在范围内

**拥塞控制（congestion control）在网络过载时降低发送方的速率；流量控制（flow control）限制发送方的发送，保护接收方的接收缓冲区（receive buffer）。**两者关注的约束分别来自网络和接收端。

**范围：**截止前课件明确介绍了拥塞控制的服务含义，并列出流量控制名称，保留这一概览。接收窗口的详细运行及 TCP 窗口计算属于后续 TCP 章节，本次不增加为必学要求。配套整理答案提到接收方通告窗口，该细节在此仅标为范围外参考。

Week3-Application(1).pdf，PDF 物理第 35 页；Week6-Transport.pdf，PDF 物理第 32 页（仅服务概览）。

#### Q4(1) — 不等速链路存储转发：第 1 问

范围内

**120 ms。** 十进制单位下，$L=1500\times8=12000\,\mathrm{bit}$，文件共有 $6000/1500=4$ 包。三条链路每包发送时延依次为24、12、6 ms。每次向下一链路发送，必须同时满足“整包已收到且处理完”和“链路已空闲”：

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

再加本链路发送时延与传播时延，得到下一处整包到达时刻。下表全部以 ms 为单位，区间只表示发送，不包含传播。

| 分组 | 链路 1 发送 | 链路 2 发送 | 链路 3 发送 | B 收全 |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 26–38 | 40–46 | 48 |
| 2 | 24–48 | 50–62 | 64–70 | 72 |
| 3 | 48–72 | 74–86 | 88–94 | 96 |
| 4 | 72–96 | 98–110 | 112–118 | 120 |

$$
T_{\mathrm{first}}=24+12+6+3\times2=48\,\mathrm{ms}.
$$

$$
T=48+(4-1)\times24=120\,\mathrm{ms}.
$$

第一条链路为瓶颈（bottleneck），上表核实后续分组每隔 24 ms 到达。

不能直接套等速链路公式，也不能把单包全程时间乘以四，否则会漏掉流水线（pipelining）的并行。回忆版每段传播是 3 ms，21fall 练习版是 2 ms；两版最终答案因此相差 3 ms。

Week1-Introduction.pdf，PDF 物理第 64 页；Week2-Introduction 3.pdf，PDF 物理第 21–28 页：存储转发与时延。

#### Q4(2) — 不等速链路存储转发：第 2 问

范围内

**234 ms。** 十进制单位下，$L=1500\times8=12000\,\mathrm{bit}$，文件共有 $6000/1500=4$ 包。三条链路每包发送时延依次为24、48、6 ms。每次向下一链路发送，必须同时满足“整包已收到且处理完”和“链路已空闲”：

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

再加本链路发送时延与传播时延，得到下一处整包到达时刻。下表全部以 ms 为单位，区间只表示发送，不包含传播。

| 分组 | 链路 1 发送 | 链路 2 发送 | 链路 3 发送 | B 收全 |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 29–77 | 82–88 | 90 |
| 2 | 24–48 | 77–125 | 130–136 | 138 |
| 3 | 48–72 | 125–173 | 178–184 | 186 |
| 4 | 72–96 | 173–221 | 226–232 | 234 |

$$
T_{\mathrm{first}}=24+48+6+3\times2+2\times3=90\,\mathrm{ms}.
$$

$$
T=90+(4-1)\times48=234\,\mathrm{ms}.
$$

中间链路成为瓶颈（bottleneck）。本模型中它每包需 48 ms，比其他发送和处理时间都长；准备过程允许与前包发送重叠，上表核实了后续到达间隔为 48 ms。

不能直接套等速链路公式，也不能把单包全程时间乘以四，否则会漏掉流水线（pipelining）的并行。回忆版每段传播是 3 ms，21fall 练习版是 2 ms；两版最终答案因此相差 3 ms。

Week1-Introduction.pdf，PDF 物理第 64 页；Week2-Introduction 3.pdf，PDF 物理第 21–28 页：存储转发与时延。

#### Q5(1) — 客户端—服务器文件分发

范围内

服务器必须上传 $N$ 份完整文件，每个客户端还必须下载一份，因此有两个独立下界：

$$
\frac{NF}{u_s}=\frac{1000\times30\times10^9}{30\times10^6}=1000000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=\frac{30\times10^9}{2\times10^6}=15000\,\mathrm{s}.
$$

$$
D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}=1000000\,\mathrm{s}\approx277.78\,\mathrm{h}.
$$

瓶颈为服务器上传。理想模型下，可给 1000 个客户端各分配 0.03 Mbit/s，低于各自 2 Mbit/s 下载限制，全部在 1,000,000 s 完成，说明该下界可达到。此模式不使用节点上传能力。文件单位已是比特，不需要乘 8。

Week5-Application.pdf，PDF 物理第 33–37 页：文件分发下界。

#### Q5(2) — 对等网络文件分发

范围内

三个下界分别来自：服务器至少上传一份完整文件；每个节点至少下载一份；服务器与节点合计上传 $NF$ 比特。

$$
\frac{F}{u_s}=1000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=15000\,\mathrm{s}.
$$

$$
u_s+\sum_{i=1}^{N}u_i=30+1000\times0.3=330\,\mathrm{Mbit/s}.
$$

$$
\frac{NF}{u_s+\sum_i u_i}=\frac{1000\times30\times10^9}{330\times10^6}\approx90909.09\,\mathrm{s}.
$$

$$
D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_i u_i}\right\}\approx90909.1\,\mathrm{s}\approx25.25\,\mathrm{h}.
$$

限制来自总上传能力。题设理想流体模型（ideal fluid model）允许达到这些下界；实际分组调度、协议开销和节点离线可能使耗时增加。分母相加的是上传速率；每个节点的下载速率形成另一独立下界。

Week5-Application.pdf，PDF 物理第 33–37 页：文件分发下界。

#### Q6 — 空缓存 DNS 与单对象 HTTP

范围内

**50 ms。** 三次外部 DNS 交互串行进行，耗时 $3\times10=30\,\mathrm{ms}$。新建传输控制协议（Transmission Control Protocol，TCP）连接耗费一个网页 RTT；按忽略对象发送时延的模型，随后 HTTP 请求到对象响应再用一个网页 RTT。

| 阶段 | 耗时 | 从点击起完成时刻 |
| --- | --- | --- |
| 根查询 | 10 ms | 10 ms |
| .com 顶级域查询 | 10 ms | 20 ms |
| 权威查询 | 10 ms | 30 ms |
| TCP 建连 | 10 ms | 40 ms |
| HTTP 请求与对象响应 | 10 ms | 50 ms |

$$
T=T_{\mathrm{DNS}}+T_{\mathrm{HTTP}}=3(10)+2(10)=50\,\mathrm{ms}.
$$

本地递归请求无需再加一个 RTT，因为题目明确忽略局域网（Local Area Network，LAN）时延。“H 递归查询”与“本地解析器迭代查询”说的是不同两段。此题没有嵌入对象；DNS 命中缓存或已建立连接都会改变题设。

Week3-Application(1).pdf，PDF 物理第 50–53 页：HTTP 计时；Week4-Application(1).pdf，PDF 物理第 57、61–64 页：DNS 层次与查询。

#### Q7 — 历史拓展：简化 TCP Reno 增长模型

超出 3.4 范围

**仅作可选参考。**(1) 慢启动增长区间是第 1–6 与 23–26 轮，对应 $1,2,4,8,16,32$ 和 $1,2,4,8$。(2) 拥塞避免增长区间是第 6–16 与 17–22 轮，每轮加 1；第 6 轮是两段增长的共同端点，不表示同时执行两种规则。(3) 第 16 轮后是三个重复 ACK，因为窗口从 42 减为 21，而非重置为 1。(4) 第 18 轮 $ssthresh=42/2=21\,\mathrm{MSS}$。

第 22 轮后的 26 到 1 是超时，新阈值为 $26/2=13$。以上只针对本补全练习版的规范化曲线；详细 Reno 模型保留在备份范围。

#### Q8 — 周期性确认丢失的完整 GBN／SR 时序

范围内

#### GBN：后续累计确认覆盖丢失的确认

下表 Dk 表示数据分组 k，R 表示重传，* 表示 ACK 丢失。时间单位为题设的抽象单位。

| 时刻 | A 收到 ACK | A 发送数据 | B 发出 ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | D6 | ACK5* |
| 7 | — | — | ACK6 |
| 8 | ACK6 | — | — |

3 时发出的 ACK2 丢失，但 5 时到达的 ACK3 累计确认 0–3；6 时发出的 ACK5 丢失，但 8 时的 ACK6 覆盖了它。有效推进的 ACK 不断在到期前重启计时器。B 在 7 收齐数据，A 在 $t=8$ 确认完成。共**发送数据 7 次、ACK 7 次、重传 0 次**，丢失 ACK 也计入发送次数。

#### SR：丢失的逐包确认需要对应包超时重传

| 时刻 | A 收到 ACK | A 发送数据 | B 发出 ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | — | ACK5* |
| 7 | — | D2R | — |
| 8 | — | — | ACK2 |
| 9 | ACK2 | D6 | — |
| 10 | — | D5R | ACK6 |
| 11 | ACK6 | — | ACK5 |
| 12 | ACK5 | — | — |

6 时 A 已分别收到 0、1、3、4 的 ACK，却没收到 ACK2；基序号（base）仍为 2，发送窗为 [2,5]，暂时不能发送 6。分组 2 初次在 2 发送，因此在 $2+5=7$ 超时重传。B 在 8 收到重复 2，只重发 ACK、不重复交付；9 时 ACK2 到 A，基序号越过已确认的 3、4，A 才能发送 6。

分组 5 初次在 5 发送，在 $5+5=10$ 超时重传。11 时到达的 ACK6 只确认 6，不能替代 ACK5；直到 12 收到 ACK5，A 才确认全部完成。B 在 10 收齐全部原始数据，A 在 $t=12$ 确认完成。共**数据 9 次、ACK 9 次、重传 2 次（分组 2 和 5）**。

SR 的原始数据均按序到达；之后重复的 2、5 落在接收方上一窗口内，仍应重发 ACK。不要用 ACK3 替代丢失的 SR ACK2，也要分清“B 收齐”和“A 知道全部成功”。判丢失与同刻事件优先级以本题明示规则为准。

Week7-Transport(1).pdf，PDF 物理第 38–41 页（GBN）、44–49 页（SR 与对照）。
