# Lab 12 Practice 1｜按题验收

## 你搭的这个三角形是用来做什么的？

看拓扑右边的 PC2。它的地址是 `192.168.2.101`，接在 R3 上。假设 R1 收到一个发给 PC2 的包，它有两个选择。第一条路是 **R1 → R3 → PC2**，第一段走红色串行线。第二条是 **R1 → R2 → R3 → PC2**，多经过一台路由器，各段都走快速以太网。你要让路由器自己选一次，再改变红线两端的标称带宽，看它会不会改选。

你之前给接口配 IP（Internet Protocol，互联网协议）地址，是为了让每台路由器知道自己直接连着哪些网段。PC2 所在的 `192.168.2.0/24` 直接连在 R3 上。R1 要把包送到这里，还要学会先交给谁。**路由协议**就是让路由器互相交换网络信息、据此选择路径的一套规则。**路由表**记录选出来的结果，R1 转发数据包时就查这张表。

| 这次轮流启用的协议 | 路由器用它做什么 | 在这张图上怎么选 |
|---|---|---|
| **OSPFv2**（Open Shortest Path First version 2，开放最短路径优先协议第 2 版） | 路由器交换各自连着哪些网络、接口的开销是多少，各自算出到目的网段总开销最低的路 | 本实验里，快速以太网接口开销是 1，默认串口是 64。OSPF 把沿途出接口的开销加起来，允许多走一台路由器来降低总开销。 |
| **RIPv2**（Routing Information Protocol version 2，路由信息协议第 2 版） | 路由器把自己知道的目的网段和跳数告诉邻居，优先选跳数少的路 | 从 R1 看，直接交给连接 PC2 网段的 R3 是 1 跳，经 R2 再交给 R3 是 2 跳。 |

**怎么读一条结果？** 假设在 R1 看到 `O 192.168.2.0/24 [110/3] via 192.168.12.1`。读成一句话就是“去 PC2 所在的网段，OSPF 算出的开销是 3，R1 把包先交给 R2 的接口 `192.168.12.1`”。这个接手的邻居地址叫**下一跳（next hop）**；协议用来比较路径的数叫**度量（metric）**。方括号左边的 110 是管理距离，用于比较不同路由来源，右边的 3 才是 OSPF 的度量。行首 `O` 表示 OSPF 学到的路由，`R` 表示 RIP 学到的路由。

## 讲义第 10 页要求你验收什么？

| 题目 | 你操作时改变什么 | 给助教看什么 |
|---|---|---|
| **第一题：同一张网，两个协议怎么选？** | 保持接线和默认带宽，先用 OSPF，再用 RIP。分开运行可以分别看到两个协议选出的路由。 | 展示 **R1 去同一个目的网段 `192.168.2.0/24`** 的两条记录。指出两次各自的下一跳和度量，解释为什么一个走 R2，一个走 R3。 |
| **第二题：改变串口带宽，选择会变吗？** | 把 R1、R3 的 `s1/0` 都设为 100 Mbps（megabits per second，兆比特每秒）。这是给路由计算使用的标称带宽。对每个协议，比较它自己改前和改后的记录。 | 展示 **R1、R2 两台的路由表**。R1 观察去 PC2 网段的下一跳是否更换。R2 观察去串行网段 `192.168.13.0/24` 的两个下一跳和各自的度量。第一题保留的截图可以直接作为改前记录。 |

当前工程的接口地址已输入。双击设备打开控制台，在对应的 `R1#`、`R2#`、`R3#` 处输入命令。如果提示符以 `>` 结尾，先输入 `enable`。每行是一条命令，按一次回车。下面列的是预期结果，验收时展示你自己的输出。

## 第一题　默认带宽下，去同一目的地，两个协议各选哪个下一跳？度量是多少？

**演示目标**　在 R1 查去 PC2 所在网段 `192.168.2.0/24` 的路由。第一题做完，你会有 R1 的两张图，一张显示经 R2、度量 3，一张显示经 R3、度量 1。同时留下 R2 的输出，第二题直接拿来做“改前”对照。

### 1A　启用 OSPFv2，查看 R1、R2

先记录红色串行线的起始条件。在 R1 输入 `show interfaces s1/0 | include BW`，应看到 `BW 1544 Kbit`，表示默认标称带宽是每秒 1544 千比特。若此前已手动改过带宽，在 R1、R3 各进入 `configure terminal` → `interface s1/0` → `no bandwidth` → `end`，每条命令单独回车。

双击 R1、R2、R3，各输入下面对应的一组。`configure terminal` 进入配置模式。`router ospf 1` 启动本机编号为 1 的 OSPF 进程。`router-id` 给三台路由器各取一个唯一编号，让邻居能识别它们。`network 192.168.0.0 0.0.255.255 area 0` 选中本机地址以 `192.168.` 开头的接口，让它们在同一个 OSPF 区域 0 中工作。每个直连网段仍按自己的 `/24` 通告。`end` 退出配置，回到查看结果的窗口提示符。

**R1 窗口**

```text
configure terminal
router ospf 1
router-id 1.1.1.1
network 192.168.0.0 0.0.255.255 area 0
end
```

**R2 窗口**

```text
configure terminal
router ospf 1
router-id 2.2.2.2
network 192.168.0.0 0.0.255.255 area 0
end
```

**R3 窗口**

```text
configure terminal
router ospf 1
router-id 3.3.3.3
network 192.168.0.0 0.0.255.255 area 0
end
```

**现在截图。** 在 R1 输入 `show ip ospf neighbor`。等两位邻居的状态都以 `FULL` 开头，再在 R1、R2 分别输入 `show ip route ospf`。截下两个窗口。输出中的时间可能不同，读下面这些字段。

| 窗口 | 找到的目的网段 | 预期下一跳 | 预期方括号 |
|---|---|---|---|
| R1 | `192.168.2.0/24` | `192.168.12.1`（R2） | `[110/3]` |
| R2 | `192.168.13.0/24` | `192.168.12.254`（R1）和 `192.168.23.254`（R3） | 两条均为 `[110/65]` |

在 R2，第二个下一跳通常缩进显示在同一网段的下一行。把这两行一起截进去。方括号里，左边是管理距离，右边才是本题要读的度量。

### 1B　切换到 RIPv2，查看同样的网段

现在让同样三台路由器按跳数重新选一次。`no router ospf 1` 关闭上一步的 OSPF 进程，`router rip` 和 `version 2` 启用第二版 RIP。`no auto-summary` 关闭自动路由汇总，`network` 指定本机哪些直连网络参与 RIP。在三台路由器分别输入对应代码。

**R1 窗口**

```text
configure terminal
no router ospf 1
router rip
version 2
no auto-summary
network 192.168.12.0
network 192.168.13.0
end
```

**R2 窗口**

```text
configure terminal
no router ospf 1
router rip
version 2
no auto-summary
network 192.168.12.0
network 192.168.23.0
network 192.168.1.0
end
```

**R3 窗口**

```text
configure terminal
no router ospf 1
router rip
version 2
no auto-summary
network 192.168.13.0
network 192.168.23.0
network 192.168.2.0
end
```

**现在截图。** 在 R1、R2 分别输入 `show ip route rip`。等目标网段出现，R2 的两个下一跳都列出来后再截图。R1 的图用来回答第一题，两台的图也作为第二题 RIP 的“改前”记录。

| 窗口 | 找到的目的网段 | 预期下一跳 | 预期方括号 |
|---|---|---|---|
| R1 | `192.168.2.0/24` | `192.168.13.1`（R3） | `[120/1]` |
| R2 | `192.168.13.0/24` | `192.168.12.254`（R1）和 `192.168.23.254`（R3） | 两条均为 `[120/1]` |

**第一题当场怎么答。** 把 R1 的两张截图并排，指出相同的目的网段。“RIP 选 R3，度量是 1 跳，因为 R3 直连 PC2 网段。OSPF 选 R2，度量是 3。R1 经 R2、R3 到 PC2 网段的三个快速以太网出接口各花 1，总开销是 3。R1 直接经 R3 要走默认开销为 64 的串口，再加 R3 到 PC2 网段的 1，总开销是 65，所以 OSPF 选前一条。”

## 第二题　R1、R3 的串口都改成 100 Mbps 后，R1、R2 的路由表各发生什么变化？

**演示目标**　沿用第一题的同一拓扑和两条目的路由。先观察当前运行的 RIP，再切换回 OSPF。最终留在 OSPF、100 Mbps，助教可以直接打开路由器查看。

### 2A　改两端带宽，查看 RIP

**在 R1 和 R3 各输入一遍**下面的命令。讲义第 10 页题干指定 100 Mbps（megabits per second，兆比特每秒）。Cisco 的 `bandwidth` 单位是千比特每秒，因此输入 `100000`。讲义示例的 `10000` 对应 10 Mbps。

```text
configure terminal
interface s1/0
bandwidth 100000
end
show interfaces s1/0 | include BW
```

两端都应看到 `BW 100000 Kbit`。在 R1、R2 分别输入 `show ip route rip`，与 1B 的两张截图对照。R1 去 PC2 仍经 R3，显示 `[120/1]`。R2 去串行网段仍经 R1、R3，均为 `[120/1]`。下一跳与跳数均相同。截下这两台的 RIP 改后结果再切换协议。

### 2B　保持 100 Mbps，查看 OSPF

下面的命令只切换协议，直接在三个窗口分别执行。

**R1 窗口**

```text
configure terminal
no router rip
router ospf 1
router-id 1.1.1.1
network 192.168.0.0 0.0.255.255 area 0
end
```

**R2 窗口**

```text
configure terminal
no router rip
router ospf 1
router-id 2.2.2.2
network 192.168.0.0 0.0.255.255 area 0
end
```

**R3 窗口**

```text
configure terminal
no router rip
router ospf 1
router-id 3.3.3.3
network 192.168.0.0 0.0.255.255 area 0
end
```

在 R1 输入 `show ip ospf neighbor`，等两位邻居都到 `FULL`。然后在 **R1、R2** 分别输入 `show ip route ospf`，与 1A 的两张截图对照。R1 展示 PC2 网段，R2 展示串行网段。这里可以直接用现场控制台展示改后结果。

| 观察位置 | 改前的 OSPF 路由 | 改成 100 Mbps 后的 OSPF 路由 |
|---|---|---|
| R1 去 `192.168.2.0/24` | `[110/3]` 经 `192.168.12.1`（R2） | `[110/2]` 经 `192.168.13.1`（R3） |
| R2 去 `192.168.13.0/24` | 经 `192.168.12.254` 和 `192.168.23.254`，两条都是 `[110/65]` | 仍经这两个下一跳，两条都是 `[110/2]` |

**第二题当场怎么答。** “RIP 数跳数，两台路由器的下一跳和跳数都没变。OSPF 的串口开销从 64 降到 1。在 R1，直接经 R3 到 PC2 网段的开销变成 1＋1＝2，比绕经 R2 的 3 小，所以 R1 换下一跳。在 R2，从任意一侧到串行网段都是先走一个快速以太网接口，再计入串口开销。两条路径都从 1＋64＝65 变成 1＋1＝2，因此保留两个等价下一跳。”

**保存现场。** 在 R1、R2、R3 各输入 `write memory`。助教要看实际连通性时，双击 PC1，输入 `ping 192.168.2.101`，应收到 PC2 的回复。

## 附录　从空白接口开始时的地址配置

你的当前工程已经做过这一步。以下命令供以后从空白配置重做时使用。三台路由器都配完后，分别输入 `show ip interface brief`，接了线的接口应为 `up/up`。

**PC1**

```text
ip 192.168.1.101/24 192.168.1.1
save
```

**PC2**

```text
ip 192.168.2.101/24 192.168.2.1
save
```

**R1 窗口**

```text
configure terminal
interface f0/0
ip address 192.168.12.254 255.255.255.0
no shutdown
exit
interface s1/0
ip address 192.168.13.254 255.255.255.0
no shutdown
end
```

**R2 窗口**

```text
configure terminal
interface f0/0
ip address 192.168.12.1 255.255.255.0
no shutdown
exit
interface f0/1
ip address 192.168.23.1 255.255.255.0
no shutdown
exit
interface f2/0
ip address 192.168.1.1 255.255.255.0
no shutdown
end
```

**R3 窗口**

```text
configure terminal
interface s1/0
ip address 192.168.13.1 255.255.255.0
no shutdown
exit
interface f0/1
ip address 192.168.23.254 255.255.255.0
no shutdown
exit
interface f0/0
ip address 192.168.2.1 255.255.255.0
no shutdown
end
```
