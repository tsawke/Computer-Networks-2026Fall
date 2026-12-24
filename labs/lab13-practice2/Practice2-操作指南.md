# Lab 13 Practice 2｜为什么 DHCP 中继和普通 ping 的地址表现不同

DHCP（Dynamic Host Configuration Protocol，动态主机配置协议）客户端 PC1 所在网段是 `192.168.2.0/24`，服务器 R1 位于 `192.168.1.0/24`。PC1 最初用广播寻找服务器。R2 在客户端这一侧接到广播，再把 DHCP 请求中继给 R1。题目要求先证明 PC1 能自动取得地址并 ping 通 R1，再在 R2 两侧比较 DHCP 和 ping 的地址变化。地址和接线沿用讲义第 23 页。[Lab 13 讲义](D:/workspace/Computer-Networks-2026Fall/labs/lab13_DHCP_SLAACinIPv6.pdf)

在 GNS3 点 **File → Open Project**，选择[本题拓扑](D:/workspace/Computer-Networks-2026Fall/labs/lab13-practice2/lab13-practice2.gns3)。点顶部绿色三角启动设备，双击对应设备打开控制台。每条命令单独按回车。路由器首次启动如果问 `Would you like to enter the initial configuration dialog? [yes/no]:`，输入 `no`，按提示回车进入控制台。看到 `Router>`、`R1>` 或 `R2>` 时，先输入 `enable`，在 `#` 提示符下继续。

## 第一项　让 PC1 跨网段取得地址并 ping 通 R1

**R2** 按讲义给的接口地址和中继配置输入。`ip helper-address 192.168.1.1` 写在面向 PC1 的 `f0/0` 上，表示把这个方向收到的 DHCP 广播中继到 R1。R2 的两个网段都直连。

```text
configure terminal
hostname R2
interface f0/0
ip address 192.168.2.1 255.255.255.0
ip helper-address 192.168.1.1
no shutdown
exit
interface f0/1
ip address 192.168.1.254 255.255.255.0
no shutdown
end
write memory
```

**R1** 输入以下命令。地址池填客户端网段 `192.168.2.0/24`，下发的网关是 R2 的 `192.168.2.1`。静态路由告诉 R1，回到客户端网段要交给 R2 的 `192.168.1.254`。保留 `.1` 和 `.2`，使首次分配可以复现讲义里的 `.3`。

```text
configure terminal
hostname R1
interface f0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
exit
ip route 192.168.2.0 255.255.255.0 192.168.1.254
service dhcp
ip dhcp excluded-address 192.168.2.1 192.168.2.2
ip dhcp pool LAN2
network 192.168.2.0 255.255.255.0
default-router 192.168.2.1
end
write memory
```

在 GNS3 分别右击 **Switch1—R2** 和 **R2—R1** 两根线，每根点 **Start capture → OK**。记住哪一窗是客户端侧，哪一窗是服务器侧。两侧开始抓包后，在 **PC1** 输入以下命令，等拿到地址后再 ping。

```text
ip dhcp
show ip
ping 192.168.1.1
```

预期 PC1 获得 `192.168.2.x/24`，网关为 `192.168.2.1`，并看到来自 R1 `192.168.1.1` 的回复。在 R1 输入 `show ip dhcp binding`，可核对服务器记录的地址。截图时保留 PC1 的获租和 ping 输出。

## 第二项　对照同一条 Discover 和同一个 Echo Request

两个 Wireshark 窗口的显示过滤栏都输入 `dhcp || icmp` 并回车。ICMP（Internet Control Message Protocol，互联网控制报文协议）是普通 IPv4 ping 使用的协议。

先在两侧找到同一次 **DHCP Discover**，展开 DHCP 详情核对 **Transaction ID**（事务标识）和 **Client MAC address**（Media Access Control address，媒体访问控制地址）。再展开 **Internet Protocol Version 4** 对照源和目的地址。服务器侧的 DHCP 详情还可看 **Relay agent IP address（giaddr）**，它告诉 R1 客户端来自哪个网段。

然后在两侧都找同一个 **ICMP Echo (ping) request**。在 ICMP 详情用 **Sequence Number**（序号）配对，再对照两份 IPv4 首部。

| 同一个请求 | Switch1—R2 客户端侧 | R2—R1 服务器侧 |
|---|---|---|
| 初次 DHCP Discover 的源 → 目的 | `0.0.0.0 → 255.255.255.255` | `192.168.2.1 → 192.168.1.1`，`giaddr = 192.168.2.1` |
| ICMP Echo Request 的源 → 目的 | `192.168.2.x → 192.168.1.1` | 同样是 `192.168.2.x → 192.168.1.1` |

讲义里服务器侧 Discover 的源地址是 `192.168.2.1`。现场按抓包里的源地址读数。普通转发时还可观察 TTL（Time To Live，生存时间）经过 R2 减 1。它与源、目的地址是不同的首部字段。

验收时可以说“**两种报文的地址变化不同。** R2 把客户端的 DHCP 广播中继为发往 R1 的单播，并填上客户端侧接口地址，让 R1 知道从哪个地址池分配。普通 ping 经过 R2 时，源仍是 PC1，目的仍是 R1，R2 按路由转发。”留下两侧截图或分别通过 **File → Save As** 保存两份抓包。 [DHCP 中继与地址分配规则](https://www.rfc-editor.org/rfc/rfc2131.html#section-4.1)
