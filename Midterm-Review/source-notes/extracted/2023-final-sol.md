下面这份试卷题目主体是**英文**（CS305 Computer Networks）。我按页内容把能看清的题都整理成：**简要英文答案（EN Answer）+ 中文小白解释**。

---

## Problem I — True/False（每题 2 分）

1. **EN Answer:** **T**
   **中文小白：** 输出口速率有限，输入来的包来不及转发，就会在输入端排队。

2. **EN Answer:** **T**
   **中文小白：** 想“可靠传输”，至少要能发现出错（error detection），否则不知道要不要重传。

3. **EN Answer:** **F**
   **中文小白：** **数据平面**是每台路由器怎么转发包；**控制平面**是路由选择/控制，不是端到端传数据。

4. **EN Answer:** **F**
   **中文小白：** “网络里的移动”通常指**换了接入点/网络位置（可能要换 IP）**，不是单纯人走到隔壁房间。

5. **EN Answer:** **F**
   **中文小白：** TCP 段里没有 IP 地址字段；**IP 地址在 IP 头里**，TCP 头里主要是端口、序号、确认号等。

6. **EN Answer:** **T**
   **中文小白：** IP 就是“尽力而为”best-effort：不保证到达、不保证顺序、不保证不丢包。

7. **EN Answer:** **F**
   **中文小白：** ACK 号是“我收到了你发来的数据到哪里”，不由“我这次发的 seq=38、4 字节”强制决定。

8. **EN Answer:** **T**
   **中文小白：** DHCP 就是典型客户端-服务器：客户端申请地址，服务器分配。

9. **EN Answer:** **T**
   **中文小白：** OSPF 属于链路状态：每个路由器拿到全图，然后自己跑 Dijkstra 最短路。

10. **EN Answer:** **F**
    **中文小白：** 蓝牙更像**短距离自组织（ad hoc / PAN）**，不算典型“基础设施网络”（infrastructure-based）。

---

## Problem II — Multiple Choice（每题 2 分）

1. NOT the difference between Ethernet and 802.11?
   **EN Answer:** **D**
   **中文小白：** 它们都属于“无连接（connectionless）”的链路层服务，这个不算差别。

2. TCP seq: SYN=900, FIN seq=2001, no retransmission. How many bytes A sent?
   **EN Answer:** **A (1100)**
   **中文小白：** SYN 占 1 个序号：下一字节从 901 开始。FIN 的 seq=2001 表示数据到 2000 结束。
   数据字节数 = 2001 − 901 = **1100**。

3. True about AS routing?
   **EN Answer:** **B**
   **中文小白：** 各 AS 内部协议可不同（OSPF/RIP都行），但 AS 之间基本统一用 **BGP**。

4. Forwarding table longest-prefix match interfaces? (196, 1, 136)
   **EN Answer:** **A (3; 1; 2)**
   **中文小白：** 196 落在 /26→3；1 只落在 /24→1；136 落在 /25→2。

5. Generalized forwarding can achieve?
   **EN Answer:** **A, B, C, D**
   **中文小白：** OpenFlow/SDN 的“匹配-动作”能做二层转发、防火墙规则、负载均衡转发、甚至改头字段实现 NAT。

6. Two BGP messages received by router 1b about x?
   **EN Answer:** **D**
   **中文小白：** 1b 会从两条路学到 x：

   * 经 AS2 再到 AS3：next-hop 是 **IP1**，AS-PATH 是 **AS2, AS3**
   * 直接从 AS3 来：next-hop 是 **IP5**，AS-PATH 是 **AS3**

7. Remove link 1d–3d. Protocols routers 2c, 2d, 1c, 1d learn prefix x from?
   **EN Answer:** **C (eBGP; iBGP; eBGP; iBGP)**
   **中文小白：** 跨 AS 学路由靠 eBGP；AS 内传播外部路由靠 iBGP（不是 RIP/OSPF 直接学外部前缀）。

8. In router 1b forwarding table, value of y for destination x?
   **EN Answer:** **B (2)**
   **中文小白：** BGP 先比 AS-PATH 长度：走 **AS3**（更短）→ next-hop IP5；表里 IP5 对应接口 2，所以 y=2。

9. Oscillation problem: best method to (partially) solve?
   **EN Answer:** **B**
   **中文小白：** 大家同步改路由会“你追我赶”振荡；随机化更新时间能打散同步，减少振荡。

10. Which device/protocol is NOT plug-and-play?
    **EN Answer:** **B (Routers)**
    **中文小白：** 交换机/ARP/DHCP 都很“插上就能用”；路由器通常需要配置路由/策略，不算纯即插即用。

---

## Problem III — Fill in the blanks（每空 1 分）

### (1) Slotted ALOHA（5 个节点，每个以 p 发送）

**EN Answer:** ( 5p(1-p)^4 )
**中文小白：** 成功=“恰好 1 个发”：5 种选择谁发 × 其他 4 个都不发。

### (2) 2D parity（even parity），收到：101011 101100 010111

**EN Answer:** **101011111100010111**
**中文小白：** 检查发现“第 2 行”和“第 2 列”奇偶不对 → 交点那一位错，把它翻转即可。

### (3) Mobile IP indirect routing：目的 IP（i）（ii）（iii）

**EN Answer:**
(i) **128.119.40.186**; (ii) **79.129.13.2**; (iii) **128.119.40.186**
**中文小白：**

* (i) 通信者先发到“永久地址”
* (ii) Home Agent 把包“隧道”到 care-of address
* (iii) 解封装后原包目的地址还是永久地址

### (4) TCP congestion avoidance：cwnd 8KB → 32KB，MSS=1KB，RTT=4ms

**EN Answer:** **96 ms**
**中文小白：** 拥塞避免每 RTT 只涨 1 MSS：8→32 要涨 24 次 RTT。24×4ms=96ms。

### (5) ARP / switching 图（A 发给 E）

a) **EN Answer:** **I5**
**中文小白：** E 在别的子网，A 要先找默认网关（R1 在子网1那口 I5）的 MAC。

b) **EN Answer:** **I2, I3, I4, I5**
**中文小白：** ARP 请求是广播，子网1里除 A 外大家都能收到。

c) **EN Answer:** **I5**
**中文小白：** 只有被问到的那台（网关 I5）会回 ARP reply。

d) **EN Answer:** **I1**
**中文小白：** ARP reply 是单播回 A；交换机已从 ARP 请求学到 A 在哪口，所以最终只到 A。

e)（B→D，B 已知 D 的 MAC）
**EN Answer:** **I1, I3, I4, I5**
**中文小白：** 交换机表一开始空，不知道 D 在哪口，会泛洪，所以很多接口“收到帧”（但只有 D 真正接收处理）。

f)（之后 A→B）S1 会收到吗？
**EN Answer:** **No**
**中文小白：** 上一步交换机已经学到 B 的位置，A→B 单播直达，不需要泛洪到 S1。

g) Gateway of Subnet2 is IP of ______
**EN Answer:** **I6**
**中文小白：** 子网2的网关就是 R1 在子网2那边的接口。

### 术语填空（用题目给的词表）

6. **EN Answer:** **network; link**
   **中文小白：** 主机到主机靠网络层；一跳一跳靠链路层。

7. **EN Answer:** **hidden terminal; fading**
   **中文小白：** Wi-Fi 很难“边发边检测碰撞”，因为隐藏终端+信号衰落。

8. **EN Answer:** **tunneling**
   **中文小白：** IPv4/IPv6 过渡常见就是“把一种协议包套在另一种里”传。

9. **EN Answer:** **VLANs**
   **中文小白：** VLAN 让一台交换机上划分多个虚拟局域网。

10. **EN Answer:** **synchronization**
    **中文小白：** 以太网前导码用于收发双方“对齐时钟/同步”。

11. **EN Answer:** **RTS; DIFS; binary exponential backoff**
    **中文小白：** RTS 先占坑；空闲等 DIFS；忙就二进制指数退避随机等。

12. **EN Answer:** **4G**
    **中文小白：** 4G/LTE 走 all-IP，语音数据都当 IP 包传。

13. **EN Answer:** **flow control**
    **中文小白：** TCP 流量控制防止“发送方把接收方缓冲区撑爆”。

---

## Problem IV — SDN（写三点特征，用句子）

**EN Answer (3 features):**

1. SDN separates the control plane from the data plane, and forwarding devices become simple packet-forwarders controlled by a controller.
2. SDN provides programmable, flow-based control (match–action rules) via open APIs, enabling rapid deployment of new network functions.
3. The controller has a logically centralized view of the network, which enables global optimization such as traffic engineering and consistent policy enforcement.

**中文小白：**

1. 以前每台路由器自己“想怎么走”，SDN 把“大脑（控制）”抽到控制器里，设备只负责照规则转发。
2. 规则像“如果包长这样就怎么处理”，可以写程序批量下发，更新功能更快。
3. 控制器能看到全网，更容易做全局最优（比如把流量均匀分担、统一防火墙策略）。

---

## Problem V — BGP Policy（5 分）

a) X 不想帮 B 转发去 Y 的流量，X 怎么做？
**EN Answer:** X should apply a BGP export policy that **does not advertise routes to Y (or routes learned from Y/C) to B**, so B will not choose X as a transit path to reach Y.
**中文小白：** BGP 能“选择告诉谁什么路”。X 不把“到 Y 的路”通告给 B，B 就不会把去 Y 的流量丢给 X 当中转。

b) 仍可能 W→X→Y 的一种应用？
**EN Answer:** **Application-layer relaying/caching**, e.g., a **CDN cache** or **P2P (BitTorrent)** where hosts in X fetch content first and then upload/serve it to Y.
**中文小白：** 就算网络层不走 X 中转，应用层也能“绕路”：比如 X 有缓存/CDN 节点，或 P2P 里 X 先下到内容再分享给 Y。

---

## Problem VI — Subnetting & NAT（12 分）

a) How many subnets in total?
**EN Answer:** **5**
**中文小白：** 3 个“有主机的 LAN 子网” + 2 条“路由器互连链路子网” = 5。

b) Allocate from 176.14.254.0/23; A needs 240, B 100, C 96
**EN Answer (one valid allocation):**

* Subnet A: **176.14.254.0/24**
* Subnet B: **176.14.255.0/25**
* Subnet C: **176.14.255.128/25**
  **中文小白：** 240 需要至少 256 地址 → /24；100 和 96 都需要至少 128 地址 → /25；刚好把 /23（512 地址）分完。

c) NAT table (4 TCP connections to 128.119.40.86:80)
**EN Answer (example entries):**

* 192.168.1.2:5001 → **138.76.29.7:40001** (dst 128.119.40.86:80)
* 192.168.1.2:5002 → **138.76.29.7:40002** (dst 128.119.40.86:80)
* 192.168.1.3:5003 → **138.76.29.7:40003** (dst 128.119.40.86:80)
* 192.168.1.3:5004 → **138.76.29.7:40004** (dst 128.119.40.86:80)
  **中文小白：** NAT/PAT 用“公网 IP + 不同端口”区分多条连接，所以外部端口必须互不相同。

---

## Problem VII — Distance Vector（12 分）

网络：w–x=10，w–y=5，y–z=1，x–z=2；前缀：

* X 连接 **176.14.255.0/25**
* Z 连接 **176.14.255.128/25**

### (a) DV table of node y after convergence (WITHOUT poisoned reverse)

**EN Answer (cost via neighbor):**

| Destination | via w | via z | best    |
| ----------- | ----: | ----: | ------- |
| w           |     5 |     7 | 5 via w |
| x           |    15 |     3 | 3 via z |
| z           |    11 |     1 | 1 via z |

**中文小白：** y 到 x 走 y→z→x（1+2=3）最短；到 z 直接 1；到 w 直接 5。

### (b) DV table of node y after convergence (WITH poisoned reverse)

**EN Answer:**（被“毒化反转”的那条经邻居路径会变成 ∞）

| Destination | via w | via z | best    |
| ----------- | ----: | ----: | ------- |
| w           |     5 |     ∞ | 5 via w |
| x           |    15 |     3 | 3 via z |
| z           |     ∞ |     1 | 1 via z |

**中文小白：** 毒化反转的目的：防止你和邻居互相以为“对方有更短路”导致环路。

### (c) Forwarding table of y for the two prefixes

**EN Answer:**

* 176.14.255.0/25 → next hop **z**, interface **(y,z)**
* 176.14.255.128/25 → next hop **z**, interface **(y,z)**

**中文小白：** 两个网段都得先到 z（一个在 z 上，另一个要经 z 去 x）。

### (d) WITHOUT poisoned reverse, change cost(y,z)=100

(i) **EN Answer:** Nodes **y and z** update immediately.
**中文小白：** 只有链路两端最先发现链路代价变了。

(ii) **EN Answer (node y, 1st iteration using old neighbor info):**

* to z: min(100 direct, 5 + 6 via w) = **11 via w**
* to x: min(100+2 via z, 5+10 via w) = **15 via w**
  **中文小白：** y 会“误以为”绕到 w 再到 z 更便宜（因为 w 还没来得及把坏消息更新出去）。

(iii) **EN Answer (why bad news travels slowly):** Count-to-infinity: neighbors keep believing each other has a good route, so the estimated cost increases gradually over many iterations.
**中文小白：** 坏消息（链路变贵/断了）不会一下子全网知道，大家互相“误导”，代价一点点变大，典型“坏消息传得慢”。

---

如果你希望我把这些答案整理成**一页“标准答案表”**（只给选项/数值，不写解释），我也可以顺手给你做一个更适合考前速刷的版本。