# 精简版练习

范围截止并包含 3.4 可靠数据传输原理。下方将题目和解答分开组织；准确题干可核对原始作业截图，额外条件另行注明。

## 题目

### 作业 1 第 3 题 — 四类传输服务

考点：可靠性、吞吐量、时间与安全性

来源：作业 1 第 3 题，PDF 物理页码 1; [原题截图](../Assignments/assets/cs305-homework1-q3.png).

“提供”指课程模型中由 TCP 或 UDP 本身提供的服务。拥塞控制和流量控制并不构成吞吐量或时间保证。

列出传输协议可能提供的四大类服务。对每一类，说明 User Datagram Protocol（UDP，用户数据报协议）、Transmission Control Protocol（TCP，传输控制协议），或两者是否提供该服务。

课件依据：[第 3 周 · 传输服务需求, PDF 32](../lecs/Week3-Application%281%29.pdf#page=32); [第 3 周 · 时间与安全需求, PDF 33](../lecs/Week3-Application%281%29.pdf#page=33); [第 3 周 · 互联网传输服务, PDF 35](../lecs/Week3-Application%281%29.pdf#page=35)

### 作业 1 第 4 题 — 端到端时延与分组流水线

考点：发送、传播与处理时延，单位换算，流水线

来源：作业 1 第 4 题，PDF 物理页码 1; [原题截图](../Assignments/assets/cs305-homework1-q4.png).

解答明确采用课程的存储转发模型。第（i）问按题意忽略排队。第（ii）问是所引用公式的仅计发送时延推广：分组等长、链路速率相同且为正、连续发送、无竞争流量，并且不计传播、处理或排队项；$N,P$ 为正整数。

**（i）** 一个长度为 $L$ 的分组从主机 A 出发，经三条链路和两个分组交换机到达目的主机。对链路 $i\in\{1,2,3\}$，令 $d_i$、$s_i$、$R_i$ 分别表示长度、传播速度与发送速率。每个交换机增加处理时延 $d_{\mathrm{proc}}$。忽略排队时延，用这些变量写出端到端时延。

再代入：分组长 $1500$ 字节，各链路 $s_i=2.5\times10^8\,\mathrm{m/s}$、$R_i=2\,\mathrm{Mbit/s}$，每个交换机处理 $3\,\mathrm{ms}$，三条链路长度依次为 $5000$、$4000$、$1000\,\mathrm{km}$，计算数值。

**（ii）** 将题目引用的单分组发送时延公式，推广到 $P$ 个长度为 $L$ 比特的分组，连续经过 $N$ 条速率均为 $R$ 的链路。

课件依据：[第 1 周 · 存储转发, PDF 64](../lecs/Week1-Introduction.pdf#page=64); [第 2 周 · 四种时延来源, PDF 21](../lecs/Week2-Introduction%203.pdf#page=21); [第 2 周 · 发送与传播, PDF 22](../lecs/Week2-Introduction%203.pdf#page=22); [第 2 周 · 端到端时延, PDF 28](../lecs/Week2-Introduction%203.pdf#page=28)

### 作业 1 第 5 题 — 一批分组的平均排队时延

考点：等待时间、等差求和与周期批次

来源：作业 1 第 5 题，PDF 物理页码 1; [原题截图](../Assignments/assets/cs305-homework1-q5.png).

假设所有分组都被接收并按固定顺序发送，没有其他流量或额外服务开销。链路初始为空；第（b）问批次严格按题给间隔重复到达。$L,R>0$，$N$ 为正整数。

**（a）** $N$ 个分组同时到达一条当前既没有分组正在发送、也没有分组排队的链路。每个分组长 $L$，链路速率为 $R$。这些分组的平均排队时延是多少？

**（b）** 现在假设每批 $N$ 个这样的分组，按 $LN/R$ 秒的固定间隔到达该链路。一个分组的平均排队时延是多少？

课件依据：[第 2 周 · 排队与流量强度, PDF 25](../lecs/Week2-Introduction%203.pdf#page=25); [第 2 周 · 排队时延, PDF 26](../lecs/Week2-Introduction%203.pdf#page=26)

### 作业 1 第 6 题 — HTTP 请求与 Cookie

考点：HTTP 报文解析 · 持久连接 · 客户端与服务器地址 · Cookie 状态

来源：作业 1 第 6 题，PDF 物理页码 2; [原题截图](../Assignments/assets/cs305-homework1-q6.png).

完整请求依据原题 CRLF 标记转录。原题的 `Accept:ext/xml` 和 `Accept-Encoding: zip, deflate` 按原文保留；不擅自改成其他字段值。这些字面值不影响所问五个字段的判断。

**(i)** 以下为 Wireshark 捕获的超文本传输协议（Hypertext Transfer Protocol，HTTP）GET 请求，内容为美国信息交换标准代码（American Standard Code for Information Interchange，ASCII）字符。`<cr><lf>` 标记表示回车与换行（Carriage Return and Line Feed，CRLF）。原题的显示折行已合并；这里按明确的 CRLF 边界分行，保留各字段内容。

```text
GET /cs453/index.html HTTP/1.1<cr><lf>
Host: gaia.cs.umass.edu<cr><lf>
User-Agent: Mozilla/5.0 (Windows;U; Windows NT 5.1; en-US; rv:1.7.2) Gecko/20040804 Netscape/7.2 (ax) <cr><lf>
Accept:ext/xml, application/xml, application/xhtml+xml, text/html;q=0.9, text/plain;q=0.8, image/png,*/*;q=0.5<cr><lf>
Accept-Language: en-us, en;q=0.5<cr><lf>
Accept-Encoding: zip, deflate<cr><lf>
Accept-Charset: ISO-8859-1, utf-8;q=0.7,*;q=0.7<cr><lf>
Keep-Alive: 300<cr><lf>
Connection:keep-alive<cr><lf>
<cr><lf>
```

请回答下列问题，并指出从报文的哪个位置得到答案。

1. 浏览器所请求文档的统一资源定位符（Uniform Resource Locator，URL）是什么？
2. 请求采用哪个 HTTP 版本？
3. 浏览器请求非持久连接还是持久连接？
4. 运行该浏览器的主机，其互联网协议（Internet Protocol，IP）地址是什么？若无法确定，请说明。
5. 哪种浏览器发出了此消息？HTTP 请求中提供浏览器类型有什么作用？

**(ii)** 某电子商务网站希望为每位顾客保存购买记录。说明如何借助 Cookie 实现。

课件依据：[HTTP 请求与响应, PDF 55](../lecs/Week3-Application%281%29.pdf#page=55); [HTTP 报文格式, PDF 56](../lecs/Week3-Application%281%29.pdf#page=56); [Cookie 与状态, PDF 66](../lecs/Week3-Application%281%29.pdf#page=66)

### 作业 1 第 7 题 — 缓存与平均响应时间

考点：Web 缓存 · 接入链路负载 · 加权平均 · 单位换算

来源：作业 1 第 7 题，PDF 物理页码 2; [原题截图](../Assignments/assets/cs305-homework1-q7.png).

采用 Q7 题干数值；附带教材及讲义示例参数不同，不能替换题干条件。原图的链路速率可用于本题。按题目要求的时延模型，忽略 LAN、很小的请求报文及缓存命中响应时延；若命中时延不可忽略，保留加权式中的 $T_{\mathrm{hit}}$。模型要求相应的 $\Delta\beta<1$；全程使用未舍入中间值。

某机构网络通过一条接入链路连接到 Internet。图 2.12 的接入速率为 $15\ \mathrm{Mbit/s}$；机构局域网（Local Area Network，LAN）为高速网络，图示标为 $100\ \mathrm{Mbit/s}$。浏览器向源服务器发出请求，平均对象长度、请求到达率和平均 Internet 时延为：

$$
L=850{,}000\ \mathrm{bit},\quad\beta=16\ \mathrm{s}^{-1},\quad R=15\times10^6\ \mathrm{bit/s},\quad d_I=3\ \mathrm{s}
$$

将总平均响应时间建模为平均接入时延与平均 Internet 时延之和。题目规定接入时延采用下式，其中 $\Delta=L/R$ 是一个对象在接入链路上的平均发送时间，$\beta$ 是对象到达接入链路的速率：

$$
d_{\mathrm{access}}=\frac{\Delta}{1-\Delta\beta},\qquad\Delta=\frac{L}{R}
$$

1. 未安装缓存时，求总平均响应时间。
2. 现在在机构 LAN 中安装缓存，未命中率为 $0.4$。求所有请求的总平均响应时间。

课件依据：[Web 缓存, PDF 3](../lecs/Week4-Application%281%29.pdf#page=3); [讲义缓存例题, PDF 5](../lecs/Week4-Application%281%29.pdf#page=5); [缓存响应时间加权, PDF 8](../lecs/Week4-Application%281%29.pdf#page=8)

### 作业 1 第 8 题 — DNS 与 HTTP 时序

考点：DNS 串行查询 · 非持久 HTTP · 并行连接 · 持久连接与流水线

来源：作业 1 第 8 题，PDF 物理页码 3; [原题截图](../Assignments/assets/cs305-homework1-q8.png).

保持题干中的顺序 DNS 访问、同一对象服务器和零发送时间条件；按课程简化模型忽略额外处理及排队时延。先获取基础 HTML，再获取嵌入对象；只做一次 DNS 解析。持久连接部分将流水线作为明确假设，而非默默补充的题目条件。

**(i)** 在浏览器中点击一个网页链接。相关主机的 IP 地址未缓存，因此需要通过域名系统（Domain Name System，DNS）查询。获得地址之前，依次访问 $n$ 台 DNS 服务器，各次访问的往返时间（Round-Trip Time，RTT）分别为：

$$
\mathrm{RTT}_1,\ldots,\mathrm{RTT}_n
$$

设 $\mathrm{RTT}_0$ 为本地主机与 Web 服务器之间的往返时间。网页恰好只有一个很小的超文本标记语言（Hypertext Markup Language，HTML）对象，忽略对象发送时间。从点击链接到收到对象需要多久？

**(ii)** 在 (i) 的条件下，基础 HTML 文件又引用同一服务器上的八个很小对象。仍忽略发送时间，分别求：

1. 非持久 HTTP，且不允许并行传输控制协议（Transmission Control Protocol，TCP）连接。
2. 非持久 HTTP，浏览器最多配置五条并行 TCP 连接。
3. 持久 HTTP。

课件依据：[非持久连接响应时间, PDF 52](../lecs/Week3-Application%281%29.pdf#page=52); [持久 HTTP, PDF 53](../lecs/Week3-Application%281%29.pdf#page=53); [迭代 DNS 查询, PDF 16](../lecs/Week5-Application.pdf#page=16)

### 作业 1 第 9 题 — 文件分发的下界与可达性

考点：客户端—服务器分发 · 容量下界 · 构造调度 · 最优性证明

来源：作业 1 第 9 题，PDF 物理页码 3; [原题截图](../Assignments/assets/cs305-homework1-q9.png).

题设流体模型忽略分组化与协议开销，允许连续速率分配。使用正的 $F,u_s,d_{\min}$ 和正整数 $N$，假设除所给上传、下载容量外无其他路径瓶颈。速率以 bit/s、文件大小以 bit 计时，分发时间单位为 s。

用客户端—服务器体系结构，将大小为 $F$ 比特的文件分发给 $N$ 个对等方。采用流体模型：服务器可同时向多个对等方发送，为不同对等方分配不同速率，只要总上传速率不超过 $u_s$。令 $d_{\min}$ 为各对等方下载容量的最小值。

1. 若 $u_s/N\le d_{\min}$，构造一个分发时间为 $NF/u_s$ 的方案。
2. 若 $u_s/N\ge d_{\min}$，构造一个分发时间为 $F/d_{\min}$ 的方案。
3. 由此证明一般情况下最短分发时间为 $\max\{NF/u_s,F/d_{\min}\}$。

课件依据：[客户端—服务器与点对点分发, PDF 33](../lecs/Week5-Application.pdf#page=33); [客户端—服务器分发下界, PDF 34](../lecs/Week5-Application.pdf#page=34)

### 作业 2 第 1 题 — 校验和的计算与差错检测

考点：反码加法与回卷进位 · 校验和接收检查 · 单比特与双比特错误

来源：作业 2 第 1 题，PDF 物理页码 1; [原题截图](../Assignments/assets/cs305-homework2-q1.png).

采用题给的 8 位反码加法；最高位的溢出进位回卷加到最低位。单比特/双比特错误指固定长度的已接收数据字或校验和中的比特翻转。实际 TCP/UDP 校验和使用 16 位字；本题的 8 位规定优先。

依据作业 2 第 1 题重述，按学习步骤划分分问。User Datagram Protocol（UDP，用户数据报协议）与 Transmission Control Protocol（TCP，传输控制协议）采用反码校验和。本题按原题使用 8 位字，三个输入字为 `01010011`、`01100110`、`01110100`。

1. 使用回卷进位计算三者之和的反码，展示全部计算。
2. 为何对和取反，而不直接使用和作为校验和？
3. 接收方如何用该反码方案检测差错？
4. 一个比特的错误是否可能漏检？解释原因。
5. 两个比特的错误是否可能漏检？若可能，构造一个具体反例。

课件依据：[UDP 校验和的构造, PDF 63](../lecs/Week6-Transport.pdf#page=63); [互联网校验和例题, PDF 64](../lecs/Week6-Transport.pdf#page=64); [接收端检查, PDF 65](../lecs/Week6-Transport.pdf#page=65); [未检出错误的例子, PDF 66](../lecs/Week6-Transport.pdf#page=66)

### 作业 2 第 2 题 — GBN 与 SR 的丢失恢复

考点：累计确认与逐个确认 · 乱序缓存与按序交付 · 超时重传与分组计数 · 原题范围拆分

来源：作业 2 第 2 题，PDF 物理页码 1; [原题截图](../Assignments/assets/cs305-homework2-q2.png).

**本改编题补充的必要条件：**两个发送窗口均允许发出全部五个分组；缺少分组 2 时 SR 接收窗口能覆盖 3–5（例如 SR 两端窗口均至少为 5）；唯一丢失的是初次发送的分组 2；其余数据、重传数据与 ACK 均可靠到达且不重排序；较早分组的确认（特别是 ACK 1）在超时前到达发送方；按课程规则立即生成所需 ACK，且本次时序没有序号回绕。GBN 接收方丢弃乱序分组，ACK $k$ 累计确认截至分组 $k$；SR 缓存接收窗口内的正确乱序分组，并逐个确认。

依据作业 2 第 2 题 (a) 重述，只练习 Go-Back-N（GBN，回退 N 帧）与 Selective Repeat（SR，选择重传）的范围内部分。主机 A 向主机 B 发送五个数据分组，第二个分组丢失，最后五个分组均正确到达 B。原题给定超时时间足够长，使初次发送的五个分组及其 acknowledgment（ACK，确认）在未丢失时均能到达相应端点。

对 GBN 和 SR 分别求：

1. A 总共发送多少个数据分组？按发送顺序列出全部分组序号。
2. B 总共发送多少个 ACK？按发送顺序列出全部确认号。
3. 解释收到分组 3、4、5 时的动作，以及超时后的重传和交付过程。

范围边界：原题 (a) 的 TCP 分问和 (b) 的三协议最快完成时间比较需要第 3.5 节之后的详细 TCP 机制，位于本次第 3.4 节截止点之外。本练习不把这些分问纳入要求。

课件依据：[流水线协议机制, PDF 37](../lecs/Week7-Transport%281%29.pdf#page=37); [GBN 累计确认约定, PDF 39](../lecs/Week7-Transport%281%29.pdf#page=39); [GBN 丢失时序, PDF 42](../lecs/Week7-Transport%281%29.pdf#page=42); [SR 接收与计时器, PDF 46](../lecs/Week7-Transport%281%29.pdf#page=46); [SR 丢失时序, PDF 47](../lecs/Week7-Transport%281%29.pdf#page=47); [GBN 与 SR 对照, PDF 49](../lecs/Week7-Transport%281%29.pdf#page=49)

## 解答

### 作业 1 第 3 题

| 服务类别 | TCP | UDP |
| --- | --- | --- |

| 可靠数据传输 | 在连接成功工作时提供可靠、有序的字节交付；连接失败时可能向应用报告错误。 | 没有内建的交付、顺序或重复抑制保证。 |

| 吞吐量保证 | 不保证最低吞吐量。 | 不保证最低吞吐量。 |

| 时间保证 | 不保证交付截止时间或最大时延。 | 不保证交付截止时间或最大时延。 |

| 安全性 | TCP 本身不提供加密或端点身份认证。 | UDP 本身不提供加密或端点身份认证。 |

**解释。** 这对应讲义中的四类应用需求：可靠传输、吞吐量、时间和安全性。可靠字节流并不意味着最低速率、有界时延或内容加密。传输层之上的安全协议可以提供自己的安全服务，但普通 TCP、UDP 并不会因此自带加密。

### 作业 1 第 4 题

1. **逐项计数。**采用存储转发，每条链路都要完整发送一次分组。再加上三条链路的传播时延和两个交换机的处理时延：

$$
d_{\mathrm{end-end}}=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\mathrm{proc}}
$$

1. **先统一单位。**兆比特每秒采用十进制，距离转换为米：

$$
L=1500\times8=12{,}000\,\mathrm{bit},\qquad R_i=2\times10^6\,\mathrm{bit/s}
$$

$$
(d_1,d_2,d_3)=(5\times10^6,\ 4\times10^6,\ 1\times10^6)\,\mathrm{m}
$$

1. **分别计算发送与传播时延。**

$$
\frac{L}{R_i}=\frac{12{,}000}{2\times10^6}\,\mathrm{s}=0.006\,\mathrm{s}=6\,\mathrm{ms}
$$

$$
\begin{aligned}\frac{d_1}{s_1}&=\frac{5\times10^6}{2.5\times10^8}\,\mathrm{s}=20\,\mathrm{ms},\\\frac{d_2}{s_2}&=\frac{4\times10^6}{2.5\times10^8}\,\mathrm{s}=16\,\mathrm{ms},\\\frac{d_3}{s_3}&=\frac{1\times10^6}{2.5\times10^8}\,\mathrm{s}=4\,\mathrm{ms}.\end{aligned}
$$

1. **合计三次发送、三段传播和两次处理。**

$$
d_{\mathrm{end-end}}=\bigl[3(6)+(20+16+4)+2(3)\bigr]\,\mathrm{ms}=64\,\mathrm{ms}
$$

**（ii）流水线推导。**在仅计发送时延的模型中，第一个分组在 $NL/R$ 后完成。流水线建立后，余下 $P-1$ 个分组中，每个分组都比前一个晚一个发送时间间隔 $L/R$ 完成：

$$
T=\frac{NL}{R}+\frac{(P-1)L}{R}=\frac{(N+P-1)L}{R}
$$

**检查与易错点。**令 $P=1$，结果为 $NL/R$；令 $N=1$，结果为 $PL/R$。只有两个交换机时，应计两次处理时延；流水线也不应对每个分组重复累加完整端到端时延。链路速率不等或存在额外时延时，需要相应重建时序并补入各项。

### 作业 1 第 5 题

1. **单分组服务时间。**发送一个 $L$ 比特分组，若链路速率为每秒 $R$ 比特，需要 $L/R$ 秒。排队时延不包含该分组自身的发送时间。
2. **按服务顺序编号。**第一个分组可以立即开始发送；第二个等一个分组，第三个等两个，第 $k$ 个等待前面 $k-1$ 个分组发送完毕：

$$
w_k=(k-1)\frac{L}{R},\qquad k=1,\ldots,N
$$

1. **求算术平均。**等待时间依次为 $0,L/R,2L/R,\ldots,(N-1)L/R$，对这些整数倍求和：

$$
\overline{w}=\frac{1}{N}\sum_{k=1}^{N}(k-1)\frac{L}{R}=\frac{L}{NR}\frac{N(N-1)}{2}=\frac{(N-1)L}{2R}
$$

1. **第（b）问：检查下一批到达时是否有积压。**完整发送一批需要 $NL/R$ 秒，恰好等于题给的到达间隔。系统从空开始时，每批恰在下一批到达时完成，不会把未完成工作留给下一批。因此，每批的等待时间都与第（a）问相同。

$$
\overline{w}_{(a)}=\overline{w}_{(b)}=\frac{(N-1)L}{2R}
$$

**解释与边界检查。**$L$ 的单位为比特，$R$ 为比特/秒，因此 $L/R$ 和最终答案的单位均为秒。令 $N=1$，排队时延为零。若题目改问直到自身发送完成为止的时间，其平均值则为 $(N+1)L/(2R)$。第（b）问批次严格同步，因此平均输入负载虽等于容量，等待时间仍有限；这个结论不能推广为同平均负载下任意流量的保证。

### 作业 1 第 6 题

**(i) 按字段定位答案**

1. **URL：**`http://gaia.cs.umass.edu/cs453/index.html`。请求行给出路径 `/cs453/index.html`，`Host` 给出主机名 `gaia.cs.umass.edu`；在题目所用普通 HTTP 模型中组合二者即可。
2. **版本：**HTTP/1.1，由请求行末尾的 `HTTP/1.1` 判断。
3. **连接：**请求持久连接，由 `Connection:keep-alive` 判断。它表达请求方希望复用连接，并不保证服务器一定接受。
4. **客户端 IP：**所给 HTTP 文本中没有客户端 IP 地址，不能据此确定。`Host` 指服务器；客户端地址应从相应 IP 报文的源地址等网络层信息取得。
5. **浏览器：**`User-Agent` 声明 Netscape/7.2，运行于 Windows NT 5.1；`Mozilla/5.0` 是兼容性标识。服务器可利用客户端软件信息选择兼容的页面表示。该字段是客户端报告的信息，并非身份认证。

**(ii) Cookie 与服务器端记录**

1. 首次访问时，服务器生成一个顾客标识符，在数据库中建立对应记录，通过响应首部 `Set-Cookie` 发送标识符。
2. 浏览器保存 Cookie，并在以后匹配的请求中通过 `Cookie` 首部回传该标识符。
3. 服务器据此找到顾客记录，在每次购买后更新数据库；后续访问继续关联到同一购买历史。Cookie 可以仅保存标识符，购买明细保存在服务器数据库中。

### 作业 1 第 7 题

**(a) 未安装缓存**

1. 先计算单个对象的平均发送时间：

$$
\Delta=\frac{850{,}000}{15{,}000{,}000}\ \mathrm{s}=\frac{17}{300}\ \mathrm{s}\approx0.0566667\ \mathrm{s}
$$

2. 所有请求均通过接入链路，检验模型适用条件并求接入时延：

$$
\rho=\Delta\beta\approx0.9066667<1,\qquad d_{\mathrm{access}}=\frac{\Delta}{1-\rho}=\frac{17}{28}\ \mathrm{s}\approx0.6071429\ \mathrm{s}
$$

3. 加上 Internet 时延：

$$
T_{\mathrm{no\ cache}}=d_I+d_{\mathrm{access}}\approx3.6071429\ \mathrm{s}
$$

**(b) 安装缓存**

1. 只有未命中请求通过接入链路，因此先改变链路上的到达率：

$$
\beta_{\mathrm{miss}}=0.4\beta=6.4\ \mathrm{s}^{-1},\quad\rho_{\mathrm{miss}}=\Delta\beta_{\mathrm{miss}}\approx0.3626667<1
$$

2. 用未命中到达率代入同一个给定模型，而非继续使用全部请求速率：

$$
d_{\mathrm{access,miss}}=\frac{\Delta}{1-\Delta\beta_{\mathrm{miss}}}=\frac{85}{956}\ \mathrm{s}\approx0.0889121\ \mathrm{s}
$$

3. 一个未命中请求仍需经历 Internet 时延：

$$
T_{\mathrm{miss}}=d_I+d_{\mathrm{access,miss}}\approx3.0889121\ \mathrm{s}
$$

4. 再按命中与未命中概率对全部请求加权；取命中时延可忽略：

$$
\overline T=0.6T_{\mathrm{hit}}+0.4T_{\mathrm{miss}}\approx0.6(0)+0.4(3.0889121)\ \mathrm{s}\approx1.2355649\ \mathrm{s}
$$

答案约为：无缓存 $3.607\ \mathrm{s}$，有缓存 $1.236\ \mathrm{s}$。后者是所有请求的平均值，不是单个未命中请求的响应时间。

### 作业 1 第 8 题

**(i) DNS 与基础对象**

1. DNS 访问串行发生，所以相加：

$$
D=\sum_{i=1}^{n}\mathrm{RTT}_i
$$

2. 按课程模型，建立 TCP 需要一个服务器 RTT，HTTP 请求与响应再需要一个 RTT：

$$
T_{(i)}=D+\mathrm{RTT}_0+\mathrm{RTT}_0=D+2\mathrm{RTT}_0
$$

**(ii)(a) 串行非持久连接**

基础对象加八个嵌入对象，共九个对象。每个使用新连接，依次花费两个服务器 RTT；DNS 只计一次。

$$
T_{(ii)(a)}=D+2(1+8)\mathrm{RTT}_0=D+18\mathrm{RTT}_0
$$

**(ii)(b) 五条并行非持久连接**

先取得基础 HTML，才能发现其引用对象。基础对象耗时两个 RTT；八个嵌入对象分为两批，每批至多五个，每批新连接的建立与请求共两个 RTT。

$$
\left\lceil\frac{8}{5}\right\rceil=2,\qquad T_{(ii)(b)}=D+2\mathrm{RTT}_0+2(2\mathrm{RTT}_0)=D+6\mathrm{RTT}_0
$$

**(ii)(c) 持久连接：明确调度假设**

1. 按 Week 3 第 53 个 PDF 物理页所示的最少耗时模型，复用基础对象的连接，并将八个引用对象的请求流水线发送：DNS、一次 TCP 建立、基础对象请求/响应、引用对象整批请求/响应各计相应 RTT。

$$
T_{(ii)(c),\mathrm{pipelined}}=D+\mathrm{RTT}_0+\mathrm{RTT}_0+\mathrm{RTT}_0=D+3\mathrm{RTT}_0
$$

2. 若使用持久连接但每次等到一个对象完成后才发送下一个请求，则另有八个请求/响应 RTT：

$$
T_{(ii)(c),\mathrm{serial}}=D+\mathrm{RTT}_0+\mathrm{RTT}_0+8\mathrm{RTT}_0=D+10\mathrm{RTT}_0
$$

原题 (ii)(c) 未明确是否使用流水线，应说明采用的课程约定，并保留串行替代结果。持久连接只表示复用连接，本身并不能确定八个请求如何调度。

### 作业 1 第 9 题

令第 $i$ 个对等方下载上限为 $d_i$，分配速率为 $r_i$。先给出对任何调度都成立的两个下界：

1. 服务器是全部文件副本的唯一发送来源，必须总计上传 $NF$ 比特，因此 $Tu_s\ge NF$。
2. 最慢的对等方必须接收 $F$ 比特，而其速率不能超过 $d_{\min}$，因此 $Td_{\min}\ge F$。

$$
T\ge\frac{NF}{u_s},\qquad T\ge\frac{F}{d_{\min}}
$$

**(a) 服务器上传受限**

从起始时刻同时向每个对等方发送一份副本，每方均分服务器上传能力。该速率不超过任何对等方的下载上限，总速率恰好符合服务器限制：

$$
r_i=\frac{u_s}{N}\le d_{\min}\le d_i,\quad\sum_{i=1}^{N}r_i=u_s,\quad T_a=\frac{F}{u_s/N}=\frac{NF}{u_s}
$$

所有副本同时完成，因此该调度达到服务器上传下界。

**(b) 最慢客户端下载受限**

从起始时刻同时向每个对等方以最小下载容量的速率发送。即便部分对等方可下载得更快，也不必使用其全部容量：

$$
r_i=d_{\min}\le d_i,\quad\sum_{i=1}^{N}r_i=Nd_{\min}\le u_s,\quad T_b=\frac{F}{d_{\min}}
$$

所有对等方均在所需时间内收到完整副本；总上传不超过服务器容量，因此调度可行并达到最慢客户端下载下界。

**(c) 两个下界的最大值可达到**

$$
\frac{u_s}{N}\le d_{\min}\ \Longrightarrow\ \frac{NF}{u_s}\ge\frac{F}{d_{\min}}
$$

$$
\frac{u_s}{N}\ge d_{\min}\ \Longrightarrow\ \frac{F}{d_{\min}}\ge\frac{NF}{u_s}
$$

两种条件覆盖所有情况。每种情况下，相应构造都达到两个下界中的最大值；因此下界也是最优值：

$$
T_{\min}=\max\!\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}
$$

等号情形两种构造一致。仅证明下界不等于证明最优，还必须给出达到下界的可行方案。此题是客户端—服务器分发，对等方不相互上传。

### 作业 2 第 1 题

#### 1. 相加、回卷进位、逐位取反

$$
\begin{aligned}\mathtt{01010011}+\mathtt{01100110}&=\mathtt{10111001},\\\mathtt{10111001}+\mathtt{01110100}&=\mathtt{1\,00101101},\\\mathtt{00101101}+\mathtt{00000001}&=\mathtt{00101110},\\C=\operatorname{NOT}_8(\mathtt{00101110})&=\mathtt{11010001}.\end{aligned}
$$

第三个字相加产生了第九位的进位。把该进位 1 加回低八位，得到最终和，再对这八位取反。因此校验和为 `11010001`。

#### 2. 为何取反？

记回卷后的和为 $S$、校验和为 $C$。和与其逐位反码相加，结果固定为全 1：

$$
S+C=2^8-1=255=\mathtt{11111111}.
$$

这样每条正确消息都对应同一个接收端检查目标。若直接发送未取反的和，也可以让接收方重新求和后比较；取反便于把数据与校验和合并相加并检查固定的全 1 结果。取反本身不会使所有差错都变得可检出。

#### 3. 接收端检查

接收方将收到的三个数据字和收到的校验和一起相加，仍使用回卷进位。用 $\boxplus$ 表示此处的反码加法：

$$
\mathtt{01010011}\boxplus\mathtt{01100110}\boxplus\mathtt{01110100}\boxplus\mathtt{11010001}=\mathtt{11111111}.
$$

结果不是全 1 时，检测到错误；结果为全 1 时，此项检查未检出错误。后者不能证明所有比特都未改变。

#### 4. 单比特错误必被检测

翻转一个位会使总和值改变 $+2^j$ 或 $-2^j$，其中 $0\le j\le7$。在这个固定长度的 8 位模型中，单次变化无法在回卷后与零变化等价，因此会破坏正确的全 1 检查结果。该结论也适用于校验和中的单个比特翻转。

#### 5. 双比特错误的抵消反例

```text
第一个字：01010011 → 01010010
第二个字：01100110 → 01100111
```

第一个变化使和减 1，第二个使和加 1：

$$
\Delta S=-1+1=0.
$$

第三个字与校验和均不变。数据实际发生了两个比特翻转，但和及接收端检查结果均不变，因此漏检。双比特错误有些可以检测、有些会抵消。

易错点：应把第九位进位回卷，而不是直接丢弃；全 1 表示“未检出错误”，不表示“肯定没有错误”。

### 作业 2 第 2 题

#### 1. 初次发送与缺口

两种协议均先发送 `1, 2, 3, 4, 5`。B 收到分组 1 后交付数据并发送 ACK 1；分组 2 丢失。随后到达的 3、4、5 对可靠交付序列而言均位于缺口之后。

#### 2. 对比接收与重传动作

| 事件 | GBN | SR |
| --- | --- | --- |
| 收到分组 3、4、5 | 全部丢弃；每次重复发送 ACK 1 | 全部缓存；分别发送 ACK 3、4、5 |
| 分组 2 超时 | 重传全部未确认分组 2、3、4、5 | 只重传分组 2 |
| 重传到达 | 按序接受 2、3、4、5，分别发送 ACK 2、3、4、5 | 收到 2 后发送 ACK 2，并把 2 与缓存中的 3、4、5 连续交付 |

#### 3. 全部序列与计数

| 协议 | A 的数据发送序列 | 数据发送次数 | B 的 ACK 发送序列 | ACK 数量 |
| --- | --- | --- | --- | --- |
| GBN | `1,2,3,4,5,2,3,4,5` | $5+4=9$ | `1,1,1,1,2,3,4,5` | $4+4=8$ |
| SR | `1,2,3,4,5,2` | $5+1=6$ | `1,3,4,5,2` | $4+1=5$ |

#### 4. 核对计数

GBN 在初次接收阶段产生四次 ACK 1：一次对应分组 1，另三次分别对应被丢弃的分组 3、4、5。重传阶段再产生四个确认。SR 对初次正确收到的 1、3、4、5 各确认一次，最后对重传的 2 确认一次。

易错点：GBN 丢弃乱序数据仍会重复发送累计 ACK；SR 对分组 3、4、5 的确认不表示它们已经交付上层。计数包括原始发送和重传，ACK 序列按 B 的发送顺序列出。若窗口、重排序、额外丢包或计时条件改变，精确序列与计数也可能改变。
