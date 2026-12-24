# Chapter 1 中文口播稿：题目主线版

正文可直接朗读，中文关键词后的括号提供英文术语提示，可按录制需要选择是否读出。方括号为不口播的来源或备注；页码均为 PDF 物理页码。当前主线依据本学期作业和所给历年整理题，省略处表示降低讲解篇幅，不代表确认不考。全系列范围截止并包含课程第 3.4 节可靠数据传输原理（principles of reliable data transfer）。

## 开场（Opening）

Hello guys, here is Felix。今天这期视频，我们来聊一聊 Computer Networks，也就是计算机网络。

简单来说，这门课想搞清楚的就是：当我们在电脑上点击发送，消息是怎么传输到另一台设备上的？中间要经过什么，又是靠什么protocol，让这么多设备联合起来的？

当前最近这几期视频，主要会按照南方科技大学 **CS305《计算机网络》**这门课的 midterm，也就是期中考试范围来讲。大概就是从网络基础讲到 application layer，以及 Transport layer 的第 3.4 节可靠数据传输原理（principles of reliable data transfer）为止。内容主要是从lecture和lab的 slides 里梳理出来的，也会结合相关assignments。

开始之前，先叠个甲。讲解主要是我个人的理解。做这期视频，一方面是想以此加深自己的印象；另一方面，也是想给不太想一页一页翻 slides、但又想把知识点过一遍的同学，去提供一个选择。所以这几期视频的讲解也不会特别深入，主要以备考和review为主

因此呢，内容不保证百分之百正确，也不保证能完全 cover 这次 midterm。具体学习，还是以原始课件为准。如果发现哪里讲错了，或者漏掉了什么，也欢迎在评论区指出来。

好，那么废话不多说，here we go！

## 1. 网络与协议（Networks and Protocols）

[来源：Week 1 第 31、38 页；21fall 整理练习 1(1)(8)、3(1)，PDF 第 1、4 页。]

我先过一下几个定义。互联网（Internet）是网络的网络（network of networks）。端系统（end system），也叫主机（host），在网络边缘运行应用；服务器（server）也属于端系统。主机通过接入网（access network）连到路由器（router），不同网络再互相连接。链路（link）连接当前这一跳的两个节点，数据沿着它传输；路由器是把分组（packet）继续转发到下一段链路的中间设备。

设备连起来之后，还要约定怎样理解和处理报文，这就需要协议（protocol）。它规定报文（message）的格式（format）、交换顺序（order），以及发送、接收报文或者发生其他事件（event）时采取的动作（action）。题目有时把格式与顺序合成一项，但这几部分都要保留。

路由选择（routing）看源（source）到目的地（destination）的路径（path）；转发（forwarding）是当前路由器依据转发表（forwarding table），把收到的分组（packet）送到合适的输出接口（output interface）。一个看路径，一个看当前这一跳。

## 2. 交换方式（Switching）

[来源：Assignment 1 Q2(i)；Week 1 第 64–69 页；回忆版整理练习 2(1)，PDF 第 2 页。]

先说交换（switching）在解决什么问题。两台主机通常要通过多段链路（link）和中间节点（intermediate node）通信，数据需要从一段链路继续走到下一段。交换就是在中间节点组织输入链路（incoming link）与输出链路（outgoing link）之间的数据传送。多条通信还会共用链路，所以也要安排容量（capacity）怎么分配。

课程比较两种做法：分组交换（packet switching）和电路交换（circuit switching）。分组交换把消息分成分组（packet），按需共享链路（link）容量（capacity）。这里采用存储转发（store-and-forward）：中间设备先收全当前分组，再往下一条链路发送。如果出口忙，就排队；有限缓冲区（buffer）满了，后续分组可能丢失（packet loss）。

分组交换也有开销（overhead）：每个分组都带首部（header），设备也要逐包处理。题目问代价时，把这些和排队一起考虑。

电路交换先沿路径预留资源（resource reservation），建立后有可预测的容量份额。代价是连接建立（connection setup）需要时间，没使用的预留容量会闲置。

这里还要解释一下复用（multiplexing）。多条电路可以共用一条物理链路（physical link），每条电路得到其中的一部分资源，不需要每条电路各拉一根独立的线。课程介绍两种划分这些预留资源的方式。

首先是频分复用（Frequency Division Multiplexing，FDM）。频率（frequency）描述信号振荡有多快，一段频率范围叫频带（frequency band）。FDM 给不同电路分配不同频带，让它们可以在同一介质上同时传输；接收端（receiver）区分对应频带，取出所需信号。

然后是时分复用（Time Division Multiplexing，TDM）。它把时间划成短的时隙（time slot），按固定顺序重复分配。比如一轮给 A、B、C、D 各一个时隙，轮到 A 时由 A 发送，再轮到 B，下一轮又重复这个顺序。一个用户长期能发送多少，要看它每轮分到了多大时间份额。

[画面：对照 Week 2 PDF 第 5 页的频带与时间轴。FDM 强调不同频带同时传；TDM 强调固定时隙轮流传。]

假设链路速率（link rate）为 R，每条电路占 m 个等长时隙中的一个，忽略开销，长期平均速率（average rate）就是 R 除以 m；轮到自己的时隙时仍按 R 发送。

$$
R_{\mathrm{average}}=\frac{R}{m},\qquad R_{\mathrm{slot}}=R.
$$

比如物理链路是每秒十二兆比特，四条电路每轮各拿一个等长时隙。每条电路只用四分之一时间，所以长期平均是每秒三兆比特；在自己的时隙里，发送仍然按每秒十二兆比特。这里忽略开销，算的是分配到的容量；如果没有数据要发，实际长期发送速率还会更低。

$$
R=12\,\mathrm{Mbit/s},\quad m=4,\qquad R_{\mathrm{average}}=\frac{12}{4}=3\,\mathrm{Mbit/s},\quad R_{\mathrm{slot}}=12\,\mathrm{Mbit/s}.
$$

[这是说明速率区别的补充例子，不是原作业参数。]

这里的 TDM 是按固定重复时隙给电路预留份额，没有数据时该份额也可能闲置。分组交换则按当前需求安排发送机会。所以它们都可能让数据轮流占用链路，但资源分配方式不同。

这对应作业第二题第一问。FDM 的相邻频带之间通常要留一点空隙，减少互相干扰，留出的频率间隔就叫频率保护带（frequency guard band）。TDM 按时间分配，可以避免各电路频带之间的这种保护带，也便于数字复用（digital multiplexing）。

不过 TDM 仍需要同步（synchronization），也就是让收发双方对齐时隙，还会有组织、识别时隙结构的成帧（framing）开销。因此实际效率要看实现。原题没有给出这些参数，就作定性比较。

## 3. 时延、流水线与排队（Delay, Pipelining and Queueing）

[来源：Assignment 1 Q4、Q5；Week 2 第 21–33 页；21fall 整理练习 Q4，PDF 第 6 页。]

那我们看时间花在哪。分组到设备后检查并确定出口，是处理时延（processing delay）；等出口可用，是排队时延（queueing delay）；把整个分组送入链路，是发送时延（transmission delay）；信号沿介质到另一端，是传播时延（propagation delay）。

$$
d_{\mathrm{nodal}}=d_{\mathrm{proc}}+d_{\mathrm{queue}}+\frac{L}{R}+\frac{d}{s}.
$$

发送这边是分组长度（packet length）L 除以链路速率（link rate）R，单位分别是比特（bit）和比特每秒（bits per second，bit/s）。传播这边是距离（distance）d 除以传播速度（propagation speed）s。字节（byte）先乘八换成比特，千米先换成米，最后把秒和毫秒（millisecond）统一。链路速率越高，一个分组发完越快；链路越长，信号传播越久，这两段时间要分开算。

我们直接看作业 Q4。一个一千五百字节的分组，经过三条链路、两个交换机（packet switch）。每条链路两兆比特每秒（megabits per second，Mbit/s），传播速度是二点五乘十的八次方米每秒；距离依次五千、四千、一千千米；每个交换机处理三毫秒。采用存储转发，按题意忽略排队。

这边先按图数：三次发送、三段传播、两次处理。一千五百字节是一万二千比特，每次发送六毫秒。传播分别是二十、十六、四毫秒。最后加两个处理点，共六十四毫秒。

$$
T=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\mathrm{proc}},\qquad \frac{L}{R_i}=\frac{1500\times8}{2\times10^6}\,\mathrm{s}=6\,\mathrm{ms}.
$$

$$
T=[3\times6+(20+16+4)+2\times3]\,\mathrm{ms}=64\,\mathrm{ms}.
$$

如果连续发送很多分组，就可以让不同链路同时发送不同分组，这就是流水线（pipelining）。比如第一个分组已经交到第二条链路，第一条链路就可以开始发送第二个分组。接下来再看这个并行过程怎么计时。如果有 N 条等速链路、P 个等长分组，连续发送、没有竞争流量，而且只计发送时延，第一个分组先花 N 个发送时间；后面每隔一个 L 除以 R，再完成一个。

$$
T=\frac{NL}{R}+\frac{(P-1)L}{R}=\frac{(N+P-1)L}{R}.
$$

所以三条链路、四个分组，每次发送六毫秒，最后一个在三十六毫秒完成。不能把单分组的完整路径时间直接乘四，那样会漏掉不同链路上的并行。

历年整理题还给了不等速链路（unequal-rate links），同时计传播和处理。这个时候先重新画时间线（timeline）。对每条出口，看当前分组什么时候整包到齐并处理完，再看前一个分组什么时候把这条链路用完，取较晚时刻开始发送。等于说，每一步都满足“本包已就绪”和“出口已空闲”，再加这条链路的发送时间。具体到达间隔也由这个排程算，不能直接套刚才的等速公式。比如本包在六毫秒时准备好，但出口到十毫秒才空闲，那就从十毫秒开始发送。

[六／十毫秒是说明排程规则的补充例子，不是历史题参数。]

再看 Q5 的平均排队时延（mean queueing delay）。N 个等长分组同时到一条初始空闲、没有积压的链路，每个 L 比特，速率 R。假设全都能接收，按固定顺序发，没有其他流量和额外服务开销。

第一个直接发，等待零；第二个等一个分组；第 k 个等前面 k 减一个。等待的倍数从零到 N 减一，平均倍数就是首项加末项再除二。再乘一个分组的发送时间，就得到：

$$
w_k=(k-1)\frac{L}{R},\qquad \overline{w}=\frac1N\sum_{k=1}^{N}(k-1)\frac{L}{R}=\frac{(N-1)L}{2R}.
$$

这里只算等别人，不包含自己的发送。只有一个分组，等待是零；如果问到自己发送完成，平均时间还要加 L 除以 R。

第二问每隔 N 乘 L 除以 R 秒来一批。一批恰好也需要这么久发完，所以从空开始，没有跨批积压，每批平均等待都一样。这依赖精确的周期批次（periodic batches），不能只看平均输入速率，就推广到其他到达方式。

前面问的是分组要花多久。现在换一个问题：持续传输时，每秒能成功送到多少数据？这就是吞吐量（throughput），要和时延分开。在单流、没有竞争和其他限制时，每个成功交付的比特都要经过整条路径，所以最慢的一段限制长期速率，这一段叫瓶颈（bottleneck）。共享链路（shared link）则先看这条流分到多少。比如十条连接公平分享（fair sharing）速率 R 的主干，每条的主干份额是 R 除以十，再与服务器（server）和客户端（client）的接入速率取最小。

$$
\operatorname{throughput}=\min\left\{R_s,R_c,\frac{R}{10}\right\}.
$$

往返时间（Round-Trip Time，RTT）是从发出到收到回复的一来一回时间。后面应用层的时序题，会把它和发送时延分开计数。

## 4. 五层职责与封装（Layers and Encapsulation）

[来源：Assignment 1 Q1；Week 2 第 40–41、46 页；21fall 整理练习 2(3)、3(2)，PDF 第 2、4 页。]

同一次通信要完成不同的任务。分层（layering）把这些任务按职责分开，每层提供明确的服务（service），再通过上下层配合完成通信。课程用五层协议栈（five-layer protocol stack）组织这些功能。按从下往上编号：物理层（physical layer）是第一层，把比特作为信号传输；链路层（link layer）是第二层，负责相邻节点（node）之间的一跳；网络层（network layer）是第三层，负责源主机到目的主机的数据报交付；传输层（transport layer）是第四层，提供应用进程（application process）之间的通信；应用层（application layer）是第五层，支持网络应用和应用消息。

这里的进程（process），可以理解为正在运行的程序实例（program instance）。一台主机上可以同时运行多个联网进程；数据到达这台主机之后，还要交给正确的进程。所以把数据送到目标主机，和交到目标应用进程，是不同层次的工作。

这里把端点（endpoint）对清楚：传输层是进程到进程（process-to-process），网络层是主机到主机（host-to-host），链路层是逐跳（hop-by-hop）。每一层使用下面的服务（service），给上面提供服务；对等实体（peer entity）按本层协议配合。

再对着图看封装（encapsulation）。每层处理数据时都需要本层的信息，这些控制信息可以放在首部（header）里，例如交付所需的地址。应用层先有消息（message），传输层加首部（header）形成报文段（segment），网络层再加首部形成数据报（datagram），链路层形成帧（frame），最后传比特。接收端向上逐层处理，就是解封装（decapsulation）。

经过路由器时，链路层帧按下一条链路重新组织；网络层数据报继续往目的主机转发。这里区分的是逐跳的帧和主机间的数据报，转发本身不意味着重写应用消息。

## 5. 按需补充（Optional Background）

[本节不口播：完整备份保留互联网服务提供商（Internet Service Provider，ISP）互联拓扑、互联网交换点（Internet Exchange Point，IXP）、介质分类（physical media types）、开放系统互连七层模型（Open Systems Interconnection model，OSI）、路由追踪（traceroute）和安全概览（network security overview）等细节。本轮作业及所给整理题中没有找到这些细节的直接题目证据，因此主线降低篇幅；它们仍可能属于课程范围，不能据此认定不考。]

## 收尾

那这一章主要就这些。先把协议（protocol）、交换方式（switching）和五层职责（layer responsibilities）对清楚，然后重做作业 Q4、Q5。时延（delay）题先统一单位，再数链路和处理点；排队（queueing）题按发送顺序列等待。遇到不等速链路（unequal-rate links），就重新画时间线（timeline）。下一期再过应用层（application layer）。

## 备稿来源

[本节不口播。期中范围和题目权重以课程通知为准；本文没有把复习建议当作必考承诺。]

| 内容 | 课件依据（PDF 物理页） | 作业 |
| --- | --- | --- |
| 网络结构与协议 | Week 1 第 31–38、44–57、61 页；Week 2 第 9–17 页 | 基础概念 |
| 交换与复用 | Week 1 第 64–69 页；Week 2 第 4–8 页 | Q2(i) |
| 时延、队列与吞吐量 | Week 2 第 21–33 页 | Q4(i)(ii)、Q5(a)(b) |
| 分层与封装 | Week 2 第 35–47 页 | Q1 |
| 安全等可选背景 | 完整讲解保留 Week 2 第 49–55 页等来源 | 本轮未定位直接题据 |

以上题号均指 Assignment 1。[Chapter 1 中文网页](D:/workspace/Computer-Networks-2026Fall/Midterm-Review/interactive/introduction.zh-CN.html)；[Week 1 课件](D:/workspace/Computer-Networks-2026Fall/lecs/Week1-Introduction.pdf)；[Week 2 课件](<D:/workspace/Computer-Networks-2026Fall/lecs/Week2-Introduction 3.pdf>)；[Assignment 1](D:/workspace/Computer-Networks-2026Fall/Assignments/cs305_homework1_2026.pdf)。

本轮精简的逐题依据见 `../../work/exam-focus/`；回忆版与 21fall 为补全／改编练习版，不据其重复题统计真题频次。[上一版完整口播备份](D:/workspace/Computer-Networks-2026Fall/Midterm-Review/video-scripts/01-chapter1-complete-backup.zh-CN.md)。
