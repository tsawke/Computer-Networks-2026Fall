# Lab 7：UDP / TCP practice 与 prac check

课程来源：`../lab7_udp_tcp.pdf` 与 `../Wireshark_TCP_v8.0.pdf`。本目录包含真实抓包 `practice-live.pcapng`、课程作者参考抓包 `traces/tcp-ethereal-trace-1` 和下载的 `alice-captured.txt`。Wireshark 位于 `C:\Program Files\Wireshark\Wireshark.exe`。以下包号均以各自保存的文件为准；Wireshark 默认使用相对序列号。

## Practice 7.1：UDP 首部

在 Wireshark 打开 `practice-live.pcapng`，输入 `frame.number == 1`，展开 User Datagram Protocol。该包是向 `example.com` 发出的域名系统（Domain Name System，DNS）查询，源 IP `198.18.0.1`，目标 IP `223.5.5.5`。用户数据报协议（User Datagram Protocol，UDP）有四个首部字段，每个都是 2 字节，总计 8 字节。

| 字段 | 包 1 的值 | 长度 |
| --- | --- | --- |
| Source Port（源端口） | 50477 | 2 字节 |
| Destination Port（目的端口） | 53 | 2 字节 |
| Length（长度） | 37 字节，包含 UDP 首部及数据 | 2 字节 |
| Checksum（校验和） | `0xc0af` | 2 字节 |

Q4：UDP 的 16 位 Length 字段理论上最多表示 65,535 字节，包括 UDP 首部。普通 IPv4 数据报还受 IP 总长度约束：无 IP 选项时 UDP 数据报最多 65,515 字节，UDP 数据最多 65,507 字节。Q5：最大目的端口号是 65,535。Q6：IP 首部中的 UDP Protocol 值为十进制 17、十六进制 `0x11`。在包 1 展开 Internet Protocol Version 4 可查看 Protocol。

## Practice 7.2：参考上传流

打开 `traces/tcp-ethereal-trace-1`，输入 `tcp.stream == 0`。这个课程作者的轨迹是上传 HTTP POST，和 7.3 自己的 GET 下载是不同的连接。时间设为 View → Time Display Format → Seconds Since Beginning of Capture。

Q1：客户端 IP 为 `192.168.1.102`，TCP（Transmission Control Protocol，传输控制协议）端口为 `1161`。Q2：服务器 IP 为 `128.119.245.12`，端口为 `80`。这些是参考轨迹中的历史地址，不代表现在的地址。

Q4：包 1 是 SYN（Synchronize，同步序列号），相对 Seq = 0，原始 Seq = 232129012；TCP Flags 中 SYN 位为 1。Q5：包 2 是 SYN-ACK（Synchronize-Acknowledgment，同步及确认），相对 Seq = 0、Ack = 1；原始 Seq = 883061785、Ack = 232129013，后者是客户端 SYN 原始 Seq 加 1，因为 SYN 占用一个序列号。Flags 的 SYN 和 ACK 位都为 1。

Q6：包 4 包含 HTTP POST，相对 Seq = 1，原始 Seq = 232129013，TCP 载荷长 565 字节。查看 TCP 及下方数据区，或 Follow → TCP Stream 查看 POST。

Q11：观察参考轨迹包 54、55 与包 60：54 的 Seq = 35049、Len = 1460，55 的 Seq = 36509、Len = 1460；60 的 Ack = 37969，相比前一个确认值 35049 增加 2920，即一次累计确认两个 1460 字节的段。此前也有逐个确认，例如包 5 的 1460 字节由包 9 的 Ack = 2026 确认。ACK（Acknowledgment，确认）确认的是字节范围，不能简单认为每个确认都对应固定两个包。

Q12：以客户端发送的 TCP 载荷计，包括 HTTP 请求首部与上传内容，总数为 164090 字节；从第一段数据包 4 的 0.026477 秒到确认最后一字节的包 202 的 5.455830 秒，时间 5.429353 秒，吞吐量 164090 / 5.429353 = **30222.75 字节/秒**，约 30.22 kB/s。若老师采用最后一个数据段发送时间作为终点，包 199 为 5.297341 秒，则得到 31131.52 字节/秒；清楚说明计时边界即可。

## Practice 7.3：实际 GET 流

实际执行：`curl.exe -sSL --noproxy "*" http://gaia.cs.umass.edu/wiresharklabs/alice.txt -o alice-captured.txt`，最终 HTTP 状态 200、文件 152138 字节。保存抓包过滤了无关流量。打开 `practice-live.pcapng`，`tcp.stream == 0` 为 HTTP 初始连接，包 8 是 GET，包 10 是 301，Location 为 `https://gaia.cs.umass.edu//wiresharklabs/alice.txt`；`tcp.stream == 1` 是之后的 HTTPS（Hypertext Transfer Protocol Secure，安全超文本传输协议）连接，传输层仍为 TCP。HTTP 内容经 TLS（Transport Layer Security，传输层安全协议）加密，不能直接在普通抓包中读取其明文响应体。

抓包来自 Mihomo 虚拟接口：本机应用侧 `198.18.0.1:6147` 与虚拟地址 `198.18.0.136:443` 通信；`198.18.0.136` 为虚拟地址，不能作为 Gaia 真实服务器 IP 或远端网络路径的证据。以下是 Wireshark 对保存轨迹内两个 TCP 流的识别结果：

| 要求 | 本次观察 | 操作和解释 |
| --- | --- | --- |
| Duplicate ACK | 0 个 | 过滤 `tcp.analysis.duplicate_ack`。重复 ACK 可能由丢包或乱序引起，不能单凭它确定丢包。 |
| SACK permitted | 4 个 | 过滤 `tcp.options.sack_perm`；HTTPS 流的包 11、12 是双方握手中声明支持选择性确认。 |
| SACK option | 0 个 | 过滤 `tcp.options.sack_le`；此流没有可供选取的 SACK 范围。SACK（Selective Acknowledgment，选择性确认）的 Left Edge 包含，Right Edge 不包含。课程幻灯片示例包 203 为 `[156221, 157681)`，表示这些字节已收到；这是幻灯片示例，并非本次抓包。 |
| Retransmission | 0 个 | 过滤 `tcp.analysis.retransmission || tcp.analysis.fast_retransmission`。重传可能由超时或快速重传触发，应结合包的标记和上下文判断。 |
| Zero window | 0 个 | 过滤 `tcp.analysis.zero_window`。零窗口表示接收端暂时没有可用接收窗口；发送方暂停发送普通数据，并可通过零窗口探测等待窗口更新。 |
| Window full | 0 个 | 过滤 `tcp.analysis.window_full`。它表示当前已发送未确认的数据填满接收端通告窗口；应等待 ACK 或窗口更新后再发送更多数据。 |

本次没有捕获到 SACK 选项、重传、零窗口或窗口满，不能从这个 GET 流展示这些具体包。如老师要求必须展示它们，可在受控环境下用课程建议的 clumsy 制造丢包，再重新抓取 GET；clumsy 会影响被其过滤规则匹配的真实网络流量，检查过滤规则并在实验结束后停止。实际重抓后以新的包号和数据为准。

## 现场展示顺序

1. 打开 `practice-live.pcapng`，筛选 `frame.number == 1`，展开 UDP 依次说出 4 个字段及长度，再展开 IPv4 指出 Protocol 17。
2. 打开 `traces/tcp-ethereal-trace-1`，选包 1 和 2 讲三次握手中的 SYN、SYN-ACK、Seq 与 Ack；选包 4 讲 POST 起始序列号。
3. 选包 54、55、60 演示累计确认两个段；选择包 4、202，解释 164090 字节和计算吞吐量的时间边界。
4. 回到 `practice-live.pcapng`，筛选 `tcp.stream == 0` 找 GET 和 301，再筛选 `tcp.stream == 1` 展示 HTTPS 的 SYN、SYN-ACK 及 SACK permitted。
5. 依次输入本节异常筛选式，说明本次未观察到事件并解释其含义；若老师要求现场复现，按照上方受控重抓方法操作并报告实测结果。
