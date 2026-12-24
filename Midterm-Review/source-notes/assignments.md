# 作业来源核查：2026 Fall 期中复习

最新权威期中范围：截至并包括运输层第 3.4 节 Principles of Reliable Data Transfer（可靠数据传输原理）。此前“包括运输层”的宽泛表述已由这一更具体的截止位置更新。3.5 TCP 详细机制、3.6–3.7 拥塞控制及网络层章节均在范围外；绪论和应用层原已讲到的 TCP 服务、HTTP 建连等基础内容仍保留。

Week 6 和 Week 7 传输层课件已加入 workspace。Week 7 物理页 39–41 明确 GBN 的 ACK(n) 确认至 n 且丢弃乱序，物理页 44–47 明确 SR 逐个确认及缓存乱序，均在 3.4 范围内。Week 3 物理页 53 说明持久 HTTP 中引用对象最少可以共耗费一个 RTT，对应 Q8(c) 的流水线结果；题干未明确流水线，替代情形仍保留。

## 来源与可信度

原题：`../../Assignments/cs305_homework1_2026.pdf`（3 个 PDF 物理页）和 `../../Assignments/cs305_homework2_2026.pdf`（2 个 PDF 物理页）。页码同时是题纸印刷页码。原题截图位于 `../../Assignments/assets/`，文件名与题号一一对应。已有的 `CS305 - 2026Fall - Written Assignment - 1.md`、`... - 2.md` 及同名 PDF 是学生已写解答，不是经核实的教师标准答案；可用于核对和进一步检查，不应直接视为权威。

## Written Assignment 1

| 题号及来源 | 考点与需要掌握的方法 | 范围与条件 |
| --- | --- | --- |
| Q1，PDF p.1 | 五层 Internet protocol stack（互联网协议栈）：application、transport、network、link、physical；逐层职责和传递单位。 | 基础知识，范围内；介绍后续各层的职责不等于纳入这些层的完整章节。 |
| Q2(i)，p.1 | circuit switching（电路交换）和 packet switching（分组交换）；Time Division Multiplexing（TDM，时分复用）和 Frequency Division Multiplexing（FDM，频分复用）。 | 范围内。比较 TDM 和 FDM 时分配方法及每电路平均速率，避免把时隙内链路速率说成持续速率；TDM 的具体优势应依课件。 |
| Q2(ii)，p.1 | peer-to-peer（P2P，点对点）文件共享中单次通信的 client/server（客户端/服务器）角色与节点可同时担任两个角色。 | 范围内。 |
| Q3，p.1 | 应用对传输服务的四类需求：可靠数据传输、吞吐量、时延、安全性；TCP 与 UDP 的服务。 | 范围内；TCP 的可靠、有序字节流不等同于吞吐量或时延保证，也不单独提供加密。 |
| Q4(i)，p.1 | 三条链路、两个交换机的 store-and-forward（存储转发）端到端时延；传输、传播、处理时延加和与单位转换。 | 无排队；每条链路 6 ms，传播分别 20、16、4 ms，交换机处理共 6 ms，合计 64 ms。假设存储转发。 |
| Q4(ii)，p.1 | P 个等长分组经 N 条等速链路的流水线。 | 延续脚注公式仅计传输时延、存储转发、无排队及其他延迟：`(N+P-1)L/R`。 |
| Q5(a)(b)，p.1 | 瞬时同批到达的排队延迟及批次周期。 | 单包排队时延不包含自身发送时间；两问均为 `(N-1)L/(2R)`，第二问批间隔恰为一批的发送时间。 |
| Q6(i)，p.2 | 解析 Hypertext Transfer Protocol（HTTP，超文本传输协议）请求行和字段：URL、HTTP 版本、持久连接、客户端地址和 User-Agent。 | 给出可定位的字段；客户端 IP 不在所给 HTTP 消息中，Host 指服务器。原题因排版把部分字段折行，阅读时依据明确的 `<cr><lf>` 边界还原，不能把排版换行误当报文换行。 |
| Q6(ii)，p.2 | cookie 识别客户端、服务器端数据库保存购买记录。 | 范围内；区分 cookie 中的标识符和服务器上的记录。 |
| Q7(a)(b)，p.2 | Web cache（Web 缓存）命中率/未命中率、瓶颈链路负载、响应时间。 | 题目重用 Figure 2.12 的 15 Mbps 接入链路，**题干**覆盖图示文字中旧的对象大小、请求速率及 Internet 时延：850,000 bits、16/s、3 s；命中率 0.6。给定模型 `Δ/(1−Δβ)` 需 `Δβ<1`；忽略局域网与命中时延时无缓存约 3.607 s，缓存后约 1.236 s。 |
| Q8(i)(ii)，p.3 | Domain Name System（DNS，域名系统）串行查询的 RTT、HTTP 页面基础对象及嵌入对象；非持久连接、并行连接、持久连接。 | 物体发送时延忽略，同一服务器、一次 DNS。设 DNS 累计 `D=ΣRTT_i`：单对象 `D+2RTT₀`；无并行 `D+18RTT₀`；五条并行 `D+6RTT₀`。Q8(ii)(c) 未说明是否 pipelining：有流水线 `D+3RTT₀`，无流水线串行请求 `D+10RTT₀`。先按讲义确定课程约定，并明确假设。 |
| Q9(a)–(c)，p.3 | client-server（客户端/服务器）文件分发的服务器上传与最慢客户端下载下界、可达到性。 | 流体模型，服务器可同时向多 peer 分配不同速率，合计不超 `u_s`，每 peer 的下载上限至少为 `d_min`。最短时间 `max(NF/u_s,F/d_min)`；本题是客户端/服务器方案，勿代入 P2P 互相上传公式。 |

## Written Assignment 2

| 题号及来源 | 考点与需要掌握的方法 | 范围与条件 |
| --- | --- | --- |
| Q1，PDF p.1 | UDP 的 one's-complement checksum（反码校验和）、end-around carry（回卷进位）、单比特和双比特差错。 | 范围内；原题明确用 8 位字求和，实际 UDP/TCP 通常用 16 位字。校验和 `11010001`；单比特错误可检测，双比特反向变化可能抵消。 |
| Q2(a)，p.1 | Go-Back-N（GBN，回退 N 帧）、Selective Repeat（SR，选择重传）的接收及 ACK（acknowledgment，确认）行为。 | **GBN/SR 范围内**：额外假设发送窗口允许五次发送、SR 接收窗能覆盖缺少 2 时到达的 3–5（例如 SR 两端窗口均至少为 5）、除第 2 段外无丢失、初始交互结束后超时；GBN/SR 数据发送数分别 9、6，ACK 数分别 8、5。GBN 丢弃乱序、SR 缓存；GBN 使用累计确认至 k 的约定。原题 TCP 部分在范围外。 |
| Q2(b)，p.1 | 原题询问 GBN、SR 和 TCP 三者最快时间。 | **原三协议比较超出范围**：它需要 TCP 的快速重传机制，故不列入必练或给出完整比较答案。 |
| Q3，p.1 | TCP 超时退避与拥塞控制窗口。 | **范围外**：涉及 3.5 TCP 机制及 3.6–3.7 拥塞控制。 |
| Q4(i)(ii)，p.2 | TCP 字节序列号、累计确认、SendBase 和 LastByteRcvd。 | **范围外**：属于 3.5 TCP 详细机制。 |
| Q5(a)(b)，p.2 | AIMD、拥塞窗口及吞吐量。 | **范围外**：属于 3.6–3.7 拥塞控制。 |
| Q6(a)(b)，p.2 | 32 位目的地址最长前缀匹配及转发表。 | **范围外**：属于网络层。 |

## Lab assignment：HTTP server

`../../Assignments/Lab - Assignments/HTTP_Server_2026/assignment.md` 是完整实验说明，Task 1–4 依次是 HTTP 报文读取及构造、GET/HEAD 静态文件、POST JSON、单范围请求。与应用层理论直接相关的概念包括请求行和响应状态行、headers、CRLF（carriage return and line feed，回车换行）分隔、Content-Length 的字节数、GET/HEAD 的请求与响应差异、状态码、单一 TCP（Transmission Control Protocol，传输控制协议）连接上的字节流分片与完整读取。题目中的特定 Python 实现、在线评测规则、文件路径和 206/416 范围处理细则属于此实验约定；仅有该实验说明不足以证明编程实现或细枝末节会考，须结合本学期通知、课件和历年期中题判断。实验规定每连接一个请求并关闭连接；这是实验实现要求，不能推广为 HTTP/1.1 的一般规则。

## 待确认

考试题型、闭卷与否、公式表、允许工具和实验操作考查细节未由现有通知确定。Q8(c) 未明确流水线，按讲义列出课程模型并保留串行替代结果。作业 2 的截止日期不改变最新 3.4 截止范围。
