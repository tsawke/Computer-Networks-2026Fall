# 实验与历年资料核查（zh-CN）

更新日期：2026-10-30。用户提供的最新考试范围是“up to and include section 3.4 principles of reliable data transfer”，取代先前“up to and include Transport layer”的宽泛表述。3.5 TCP 专题、3.6 拥塞控制原理及 3.7 TCP 拥塞控制按章节排除。课件在 3.4 前已出现的 TCP/UDP 服务概览、TCP 套接字四元组和应用层套接字背景仍按其原有位置保留，不能把所有提及 TCP 的内容一律排除。实际代码操作和实验细节是否考查仍须按本次通知与课程要求判断。以下页码为 PDF 物理页；除特别说明，实验课件印刷页码未核实。

## 截止位置

`lecs/Week7-Transport(1).pdf` 物理 pp.3–49 为到 3.4 的可靠传输相关内容，其中 p.49 是 Go-Back-N（GBN，回退 N 帧）和 Selective Repeat（SR，选择重传）总结；p.50 是目录页，突出 3.5；p.51 起进入 TCP 专题。Week 6 pp.11–21 的套接字交互、pp.24–53 的传输服务及分用、pp.55–68 的 UDP 和校验和均在截点以前。Week 6 pp.46、50–51 已介绍 UDP 分用和 TCP 四元组，因此保留这部分已讲概念。

## 课程实验资料与复习建议

| 来源及 PDF 物理页 | 与新范围的关系 |
| --- | --- |
| `labs/lab1_commands for network detection(1).pdf` pp.13–14、19–20 | 名称解析与连接概念可作背景；TCP 状态细节属于较后主题，网络命令实操是否考查未确认。 |
| `labs/lab2_Wireshark_Python.pdf` pp.4–17 | 用于观察协议字段；筛选语法、界面操作和 pp.18–40 Python 教程是否考查未确认。 |
| `labs/lab3_http.pdf` pp.12–29 | HTTP 请求/响应、方法、状态码与首部可结合应用层讲义复习。操作与编程细节不是考试范围已确认事项。 |
| `labs/lab4_http2_socket1.pdf` pp.4–18、22–23 | HTTP 持久连接、cookie 与 socket 基本概念可与应用层课件交叉理解；Range 和分块编码等实验专有细节是否考查未确认。 |
| `labs/lab5_DNS_socket2.pdf` pp.3–8、12–15、23–25 | DNS 查询、记录和 UDP/TCP 套接字可结合已讲应用层与分用概念；编码 DNS 报文、EDNS 和命令细节是否考查未确认。 |
| `labs/lab6_cdn_websocket.pdf` pp.2–4、10–19 | CDN 对应应用层课件；WebSocket 为实验应用层内容，帧细节及代码是否考查未确认。 |
| `labs/lab7_udp_tcp.pdf` pp.3–6、21–22 | UDP 的格式与行为、GBN/SR 的一般重传模式可结合 Week 6 和 Week 7 的 3.3–3.4 复习。 |
| `labs/lab7_udp_tcp.pdf` pp.8–20、23–31 | TCP 报文首部、字节序号与 ACK、滑动窗口、SACK、TCP 计时与快速重传等专门细节主要对应 3.5，按新范围排除；其中若有对一般滑动窗口的表述可回到 3.4 课件核对使用。 |
| `labs/Wireshark_TCP_v8.0.pdf`、Lab 7 pp.32–37 | 为 TCP 抓包和操作练习，不将 3.5 的字段计算或抓包步骤列为期中必做；若老师另有实验要求，以其通知为准。 |
| `Assignments/Lab - Assignments/HTTP_Server_2026/assignment.md` | 可核对 HTTP 请求/响应；没有证据表明须手写项目代码。 |

## 所给期中练习版

`CS305_期中回忆版_双语完整试卷.pdf` 自称 Recalled Midterm: Completed Practice，声明星号内容经过补全或改编；配套答案是待核对的整理答案。英文物理 pp.1–10、中文物理 pp.11–20 为双语版本。保留符合应用层及 3.4 范围的判断、协议与 DNS、存储转发时延、分发时延、DNS/HTTP 时延及 Q8 中的 GBN/SR 时间线。Q3 中的 TCP 四元组与 Week 6 分用课件相符；Q3 按跨界题处理：截止前课件已有控制服务名称及网络过载限制发送速率的概览，保留该层次；后续 TCP 控制窗口机制与 Q7 的 Reno 专题仍排除。Q8 带星，依据完整题设核对，不当作经证实原卷。

`21fall_双语完整试卷.pdf` 自称 2021 Fall-based Midterm Practice，星号内容为补全或改编；英文物理 pp.1–11、中文物理 pp.12–22。英文 p.3 选择题第 4 题 SR 窗口和第 6 题停止等待利用率可结合课程 3.4 复习；第 5 题 TCP 字节序号、英文 p.9 Reno 题按后续专题排除。不能据其声称逐字还原 2021 年原卷；配套答案需独立核对。

## 2023 年期末压缩包

`2023fall_network_Final(1).zip` 包含 `Final/1.jpg` 至 `Final/8.jpg` 和整理答案 `Final/sol.md`；已查看 8 张照片，来源真实性未独立验证。`Final/1.jpg` 的 Problem I Q2 可靠传输与差错检测可作为一般原理参考；Q5 的四元组部分与 Week 6 p.50 已讲分用相交，但完整原题还考 TCP 报文首部字段，应标为跨界题，不应把 TCP 首部细节强行纳入；Q7 的 TCP 序号与 ACK 属 3.5。`Final/2.jpg` Problem II Q2 的 SYN/FIN 字节计数、`Final/4.jpg` Problem III Q4 拥塞避免、`Final/6.jpg` Problem III Q13 TCP 流量控制均排除。网络层和链路层题也在范围外。`sol.md` 不是经验证的官方标准答案。

## 证据边界

本笔记中原先将 TCP 细节和拥塞控制作为完整传输层复习内容的结论已由最新 3.4 截止通知取代。历年题与实验材料用于辅助，不改变现行范围，也不足以证明要考抓包、Python 代码或完整实验。题目和答案需依据现行讲义和具体条件独立核对。


2026-10-31 补充核对：Week 3 PDF 第 35 页已有拥塞控制的网络过载限速概览，Week 6 第 32 页列出 flow control/congestion control 名称；不能将截止前服务概览和后续 TCP 机制一概排除。逐题映射见 `../work/exam-focus/`。


## 逐题题库补齐：2026-11-02

两套期中资料现已逐题整理到[历年题库](../interactive/historical-midterms.zh-CN.html)及[Markdown 题目与答案](../historical-midterms.zh-CN.md)，完整映射 58 个原编号单元：46 个范围内、2 个混合、10 个范围外。Q8 完整保留 GBN/SR 题设与两种时序。题纸中英文使用不同 PDF 物理页；双语答案册同页混排，不能套用题纸语言偏移。资料真实性仍按上文限定。
