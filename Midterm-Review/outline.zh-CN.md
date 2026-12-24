# CS305 期中复习大纲

**本文术语。** 互联网协议（Internet Protocol，IP）；传输控制协议（Transmission Control Protocol，TCP）；用户数据报协议（User Datagram Protocol，UDP）；超文本传输协议（Hypertext Transfer Protocol，HTTP）；域名系统（Domain Name System，DNS）；往返时间（Round-Trip Time，RTT）；确认（acknowledgment，ACK）；否定确认（negative acknowledgment，NAK）；可靠数据传输（reliable data transfer，rdt）；点对点（peer-to-peer，P2P）；频分复用（Frequency Division Multiplexing，FDM）；时分复用（Time Division Multiplexing，TDM）；内容分发网络（Content Distribution Network，CDN）；便携式文档格式（Portable Document Format，PDF）。

**其他术语。** 回退 N 帧（Go-Back-N，GBN）；选择重传（Selective Repeat，SR）；简单邮件传输协议（Simple Mail Transfer Protocol，SMTP）；邮局协议第三版（Post Office Protocol version 3，POP3）；互联网邮件访问协议（Internet Message Access Protocol，IMAP）；基于 HTTP 的动态自适应流媒体（Dynamic Adaptive Streaming over HTTP，DASH）；开放系统互连（Open Systems Interconnection，OSI）；回车换行（carriage return and line feed，CRLF）；生存时间（time to live，TTL）；传输层安全协议（Transport Layer Security，TLS）。DNS 记录标签包括 A（address，地址）、NS（name server，名称服务器）、CNAME（canonical name，规范名称）和 MX（mail exchange，邮件交换）。GET 和 HEAD 是 HTTP 方法名；A1、A2 指本学期书面作业 1、2。

**QUIC 名称。** Week 4 PDF 第 19 页使用“Quick UDP Internet Connections”（快速 UDP 互联网连接）这一历史展开。现行 [RFC 9000 第 1.2 节](https://www.rfc-editor.org/rfc/rfc9000.html#section-1.2) 将 QUIC 作为协议名称，不再作为缩写；复习课程术语时保留讲义写法。

最新考试通知：第 9 周周一课程时间考试，范围**截至并包括第 3.4 节「可靠数据传输原理」**。Week 7 PDF 物理页 5–49 为可靠传输内容；第 50 页为章节目录，第 51 页开始第 3.5 节 TCP 细节。第 3.5–3.7 节及后续章节在本次截止范围之外。此前应用层和第 3.2 节讲过的 TCP 与 UDP 基础服务比较、TCP 套接字与分用概念仍需复习。作业 2 的 Q1、Q2 中 GBN/SR 部分属于范围内；Q2 的 TCP 专属部分及 Q3–Q6 在范围外。

以下页码均从 1 开始计 PDF 物理页；仅在单独核实时引用课件印刷页码。逐页标题与可提取页码见 [讲义来源索引](source-notes/lectures.md)。A1、A2 分别指本学期书面作业 1、2，详见 [作业核查](source-notes/assignments.md)。绪论提到下层职责，并不表示把这些层的完整章节纳入范围。

## 一、绪论与网络性能

| 知识点 | 需要掌握的方法 | 讲义 PDF 物理页 | 作业 |
| --- | --- | --- | --- |
| 互联网结构、协议与服务 | 描述主机、链路、交换机、互联网服务提供商及协议的作用。 | Week 1 pp.28–44；Week 2 pp.9–17 | A1 Q1 |
| 接入、介质和传输 | 区分共享与独占接入，根据分组长度与链路速率计算传输时间。 | Week 1 pp.45–57 | A1 Q4–5 |
| 网络核心与交换 | 比较分组交换、电路交换、存储转发、路由与转发、频分复用和时分复用。 | Week 1 pp.59–69；Week 2 pp.3–8 | A1 Q2(i)、Q4 |
| 时延、丢包和吞吐量 | 分清处理、排队、传输和传播时延，在明确假设下计算流水线、瓶颈和有限缓冲区丢包。 | Week 2 pp.19–33；Week 1 pp.64–66 | A1 Q4–5 |
| 分层与封装 | 解释五层职责、协议数据单元及首部添加和去除；对比开放系统互连参考模型。 | Week 2 pp.35–47；Week 3 pp.2–9 | A1 Q1 |
| 安全概览 | 理解恶意软件、拒绝服务、嗅探、地址伪造和身份认证。 | Week 2 pp.49–55；Week 3 pp.11–17 | 暂无对应书面题 |

## 二、应用层

| 知识点 | 需要掌握的方法 | 讲义 PDF 物理页 | 作业 |
| --- | --- | --- | --- |
| 应用架构与传输需求 | 比较客户端—服务器和点对点；用地址和端口标识进程；区分可靠性、吞吐量、时延和安全需求。 | Week 3 pp.19–40 | A1 Q2(ii)、Q3 |
| 超文本传输协议（Hypertext Transfer Protocol，HTTP）与 Web | 解析请求、响应、状态码和首部；比较持久和非持久连接；计算对象获取往返时间；解释 cookie。 | Week 3 pp.42–74 | A1 Q6、Q8 |
| 缓存、条件 GET、HTTP/2 与 HTTP/3 | 按给定模型计算请求率、利用率和时延；区分命中与重新验证；解释队头阻塞和 QUIC。 | Week 4 pp.3–24 | A1 Q7 |
| 电子邮件 | 说明用户代理、邮件服务器及简单邮件传输协议（Simple Mail Transfer Protocol，SMTP）；比较发送与收取。 | Week 4 pp.27–47 | 暂无对应书面题 |
| 域名系统（Domain Name System，DNS） | 跟踪层次、递归与迭代查询、缓存与资源记录；在题目给出条件时计算查询总时延。 | Week 4 pp.49–74；Week 5 pp.3–29 | A1 Q8 |
| 点对点文件分发 | 在流体模型下推导服务器、客户端下载下界与分发时间，并解释 BitTorrent 的分块与互惠策略。 | Week 5 pp.31–42 | A1 Q2(ii)、Q9（仅客户端—服务器） |
| 视频与内容分发网络 | 解释客户端缓冲、自适应流媒体、内容副本与节点选择。 | Week 5 pp.44–62 | 暂无对应书面题 |
| 套接字概念与实验 | 理解进程、套接字、TCP 字节流与 HTTP 解析的联系。实验有助于理解；尚无证据证明 Python 实现细节会考。Week 5 路线图列出套接字编程，Week 6 pp.11–23 继续讲解。 | Week 3 pp.28–30；Week 6 pp.3–23；lab 2–7；HTTP server 实验作业 | A1 Q3、Q6 |

## 三、运输层——截至第 3.4 节

| 知识点 | 需要掌握的方法 | 讲义 PDF 物理页 | 作业 |
| --- | --- | --- | --- |
| 运输层服务 | 区分进程到进程与主机到主机通信；比较 TCP、UDP 的基础服务。 | Week 6 pp.26–32 | A1 Q1、Q3 |
| 复用与分用 | 跟踪套接字和端口；在讲义模型中使用 UDP 目标二元组与 TCP 连接四元组。 | Week 6 pp.34–53，重点 pp.46、50 | A1 Q1、Q3 |
| UDP 与校验和 | 解释 UDP 首部、计算反码校验和；区分作业 8 位字与课件 16 位例题。 | Week 6 pp.55–68，重点 pp.61–66 | A2 Q1 |
| 可靠传输与停等 | 跟踪 rdt1.0–3.0、比特差错、ACK/NAK、丢失、序列号和计时器；在明确假设下计算发送方利用率。 | Week 7 pp.5–34 | A2 Q2 中 GBN/SR 的基础 |
| 流水线、GBN 与 SR | 跟踪窗口、ACK 和重传，比较缓存与计时器，应用 SR 序列号空间一半的窗口条件。 | Week 7 pp.35–49 | A2 Q2 的 GBN/SR 部分 |

**截止位置：**Week 7 第 49 页比较 GBN 与 SR；第 50 页为章节目录，第 51 页开始第 3.5 节。TCP 重传、TCP 字节序号计算、拥塞控制及后续章节在最新通知范围外；此前应用层已讲过的 TCP 使用仍需复习。题型与允许携带的材料未知。
