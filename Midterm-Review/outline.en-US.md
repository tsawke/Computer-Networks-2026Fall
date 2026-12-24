# CS305 midterm review outline

**Terminology for this document.** Internet Protocol (IP, 互联网协议); Transmission Control Protocol (TCP, 传输控制协议); User Datagram Protocol (UDP, 用户数据报协议); Hypertext Transfer Protocol (HTTP, 超文本传输协议); Domain Name System (DNS, 域名系统); Round-Trip Time (RTT, 往返时间); acknowledgment (ACK, 确认); negative acknowledgment (NAK, 否定确认); reliable data transfer (rdt, 可靠数据传输); peer-to-peer (P2P, 点对点); Frequency Division Multiplexing (FDM, 频分复用); Time Division Multiplexing (TDM, 时分复用); Content Distribution Network (CDN, 内容分发网络); Portable Document Format (PDF, 便携式文档格式).

**Further terms.** Go-Back-N (GBN, 回退 N 帧); Selective Repeat (SR, 选择重传); Simple Mail Transfer Protocol (SMTP, 简单邮件传输协议); Post Office Protocol version 3 (POP3, 邮局协议第三版); Internet Message Access Protocol (IMAP, 互联网邮件访问协议); Dynamic Adaptive Streaming over HTTP (DASH, 基于 HTTP 的动态自适应流媒体); Open Systems Interconnection (OSI, 开放系统互连); carriage return and line feed (CRLF, 回车换行); time to live (TTL, 生存时间); Transport Layer Security (TLS, 传输层安全协议). DNS record labels include A (address, 地址), NS (name server, 名称服务器), CNAME (canonical name, 规范名称) and MX (mail exchange, 邮件交换). GET and HEAD are HTTP method names; A1 and A2 refer to this semester's written assignments 1 and 2.

**QUIC naming.** Week 4 PDF p.19 calls it “Quick UDP Internet Connections” (快速 UDP 互联网连接), a historical expansion. In the current [RFC 9000, Section 1.2](https://www.rfc-editor.org/rfc/rfc9000.html#section-1.2), QUIC is the protocol's name rather than an acronym; use the lecture wording when identifying its course terminology.

The latest exam notice specifies Monday of Week 9 during course time, covering **up to and including Section 3.4, principles of reliable data transfer**. Week 7 PDF physical pp.5–49 contain the reliable-transfer material; p.50 is a chapter roadmap and p.51 begins the Section 3.5 TCP details. Sections 3.5–3.7 and later chapters are outside the stated cutoff. TCP versus UDP service comparisons and TCP socket/demultiplexing concepts already taught in the application layer and Section 3.2 remain relevant. Assignment 2 Q1 and the GBN/SR portions of Q2 fall within this boundary; the TCP-specific portion of Q2 and Q3–Q6 are outside it.

Page references below count physical PDF pages starting at 1. A slide's printed label is cited separately only when verified; see [lecture source index](source-notes/lectures.md). A1 and A2 mean the original 2026 written assignments 1 and 2; see [assignment source notes](source-notes/assignments.md). Concepts in introductory slides that mention lower-layer functions do not bring those complete chapters into scope.

## 1. Introduction and network performance

| Topic | Mastery | Lecture PDF physical pages | Assignment |
| --- | --- | --- | --- |
| Internet structure, protocols and services | Describe hosts, links, switches, Internet service providers, protocols and communication endpoints. | Week 1 pp.28–44; Week 2 pp.9–17 | A1 Q1 |
| Access, media and transmission | Distinguish shared and dedicated access; calculate transmission time from packet size and link rate. | Week 1 pp.45–57 | A1 Q4–5 |
| Network core and switching | Compare packet and circuit switching, store-and-forward, routing versus forwarding, frequency and time division multiplexing. | Week 1 pp.59–69; Week 2 pp.3–8 | A1 Q2(i), Q4 |
| Delay, loss, and throughput | Separate processing, queueing, transmission and propagation delay; compute pipelines, bottlenecks and finite-buffer loss under stated assumptions. | Week 2 pp.19–33; Week 1 pp.64–66 | A1 Q4–5 |
| Layers and encapsulation | Explain five-layer responsibilities, protocol data units and header addition/removal; compare the Open Systems Interconnection model. | Week 2 pp.35–47; Week 3 pp.2–9 | A1 Q1 |
| Security overview | Identify malware, denial of service, sniffing, spoofing and authentication at the conceptual level. | Week 2 pp.49–55; Week 3 pp.11–17 | No matching written question found |

## 2. Application layer

| Topic | Mastery | Lecture PDF physical pages | Assignment |
| --- | --- | --- | --- |
| Application architecture and transport needs | Compare client-server and peer-to-peer; identify processes by address and port; distinguish reliability, throughput, timing and security requirements and transport services. | Week 3 pp.19–40 | A1 Q2(ii), Q3 |
| Hypertext Transfer Protocol (HTTP) and Web | Parse requests, responses, status codes and headers; compare persistent and nonpersistent HTTP; calculate object-fetch round-trip times; explain cookies. | Week 3 pp.42–74 | A1 Q6, Q8 |
| Cache, conditional GET, HTTP/2 and HTTP/3 | Compute request rate, utilization and delay using the stated model; distinguish cache hit and revalidation; explain head-of-line blocking and QUIC. | Week 4 pp.3–24 | A1 Q7 |
| Electronic mail | Explain user agent, mail server and Simple Mail Transfer Protocol (SMTP); compare sending and access using Post Office Protocol version 3 (POP3), Internet Message Access Protocol (IMAP) and Web mail. | Week 4 pp.27–47 | No matching written question found |
| Domain Name System (DNS) | Trace hierarchy, recursive/iterative queries, caching and records; calculate cumulative lookup delay when stated. | Week 4 pp.49–74; Week 5 pp.3–29 | A1 Q8 |
| Peer-to-peer file distribution | Derive server and client lower bounds, distribution-time formulas under the fluid model, and describe BitTorrent chunk selection and tit-for-tat. | Week 5 pp.31–42 | A1 Q2(ii), Q9 (client-server only) |
| Streaming and content distribution networks | Explain client buffering, adaptive streaming and content replication/cluster selection. | Week 5 pp.44–62 | No matching written question found |
| Socket concepts and labs | Process/socket interface, TCP byte streams and HTTP message parsing. Lab material strengthens the conceptual links; no evidence establishes Python implementation as examinable. Week 6 pp.11–23 cover socket programming after the Week 5 roadmap. | Week 3 pp.28–30; Week 6 pp.3–23; labs 2–7; lab HTTP server assignment | A1 Q3, Q6 |

## 3. Transport layer — through Section 3.4

| Topic | Mastery and method | Lecture PDF physical pages | Assignment |
| --- | --- | --- | --- |
| Transport services | Distinguish process-to-process from host-to-host communication; compare basic TCP and UDP services. | Week 6 pp.26–32 | A1 Q1, Q3 |
| Multiplexing and demultiplexing | Trace sockets and ports; use the UDP destination pair and TCP connection four-tuple in the lecture model. | Week 6 pp.34–53, notably pp.46, 50 | A1 Q1, Q3 |
| UDP and checksum | Interpret the UDP header and compute one's-complement checksum; distinguish 8-bit assignment words from the 16-bit lecture example. | Week 6 pp.55–68, notably pp.61–66 | A2 Q1 |
| Reliable transfer and stop-and-wait | Trace rdt1.0–3.0, bit errors, ACK/NAK, loss, sequence numbers and timers; calculate sender utilization under explicit assumptions. | Week 7 pp.5–34 | A2 Q2 GBN/SR background |
| Pipelining, GBN and SR | Trace windows, ACKs and retransmissions, compare buffering and timers, and apply the SR half-sequence-space condition. | Week 7 pp.35–49 | A2 Q2 GBN/SR portions only |

**Cutoff:** Week 7 p.49 is a GBN/SR comparison; p.50 is the chapter roadmap and p.51 begins Section 3.5. TCP retransmission, sequence-number calculation, congestion control and the later chapters are outside the latest notice. Previously taught application-layer use of TCP remains in scope. The exam format and permitted aids are unknown.
