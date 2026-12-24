# Lab 13 Practice 3｜同一条链路怎样同时自动配置 IPv4 和 IPv6

DHCPv4（Dynamic Host Configuration Protocol for IPv4，IPv4 动态主机配置协议）由 R1 从地址池里给 PC1、PC2 选地址。SLAAC（Stateless Address Autoconfiguration，无状态地址自动配置）中，R1 在 RA（Router Advertisement，路由器通告）里告诉 PC3 网段前缀，PC3 用前缀和自己的接口标识生成完整的 IPv6（Internet Protocol version 6，互联网协议第 6 版）地址。双栈指 R1 的同一接口同时能用两种协议。拓扑、IPv6 地址和步骤见讲义第 27、30 页，IPv4 地址池沿用第 10 页。[Lab 13 讲义](D:/workspace/Computer-Networks-2026Fall/labs/lab13_DHCP_SLAACinIPv6.pdf)

在 GNS3 点 **File → Open Project**，选择[本题拓扑](D:/workspace/Computer-Networks-2026Fall/labs/lab13-practice3/lab13-practice3.gns3)。点顶部绿色三角启动设备，双击对应设备打开控制台。每条命令单独按回车。路由器首次启动如果问 `Would you like to enter the initial configuration dialog? [yes/no]:`，输入 `no`，按提示回车进入控制台。看到 `Router>`、`R1>` 或 `R2>` 时，先输入 `enable`，在 `#` 提示符下继续。

## 第一项　展示 R1 的双栈配置

在 **R1** 输入以下命令。`f0/0` 同时配置 `192.168.1.1/24` 和 `2001:abcd:1::1/64`。开启 `ipv6 unicast-routing` 后，这条以太网接口可以发默认的 IPv6 路由器通告。IPv4 地址则继续由 DHCP 池分配。若想同时看到通告，在发起 PC3 测试前，右击 **Switch1—R1 → Start capture → OK**。

```text
configure terminal
hostname R1
ipv6 unicast-routing
interface f0/0
ip address 192.168.1.1 255.255.255.0
ipv6 address 2001:abcd:1::1/64
no shutdown
exit
service dhcp
ip dhcp excluded-address 192.168.1.1 192.168.1.2
ip dhcp pool LAN_POOL_13
network 192.168.1.0 255.255.255.0
default-router 192.168.1.1
dns-server 114.114.114.114
lease 0 12 0
end
write memory
```

在 R1 输入 `show running-config interface FastEthernet0/0` 展示一个接口上的两个地址，再用 `show ip dhcp pool` 查看 IPv4 地址池。

## 第二项　展示三台 PC 获得的地址并 ping

在 **PC1 和 PC2** 的控制台各输入一遍这组命令。看 `show ip` 的地址是不同的 `192.168.1.x/24`，网关相同，都是 `192.168.1.1`。ping 有回复表示两台都能用 IPv4 到达 R1。

```text
ip dhcp
show ip
ping 192.168.1.1
```

在 **PC3** 控制台输入下面三行。用 `show ipv6` 找 **GLOBAL SCOPE** 下以 `2001:abcd:1:` 开头、长度为 `/64` 的地址。后半段由 PC3 生成，以你的输出为准。ping 的目标是 R1 的 IPv6 地址。

```text
ip auto
show ipv6
ping 2001:abcd:1::1
```

口头可以说“PC1 和 PC2 的 IPv4 地址由 R1 分配。PC3 收到 R1 通告的 `2001:abcd:1::/64`，据此生成自己的 IPv6 地址。三台各用获得的地址去 ping 同一台 R1。”若展示抓包，在 Wireshark 用 `icmpv6.type == 133 || icmpv6.type == 134` 找 RS（Router Solicitation，路由器请求）和 RA。展开 RA 的 **Prefix Information**，指出 `2001:abcd:1::/64`。[IPv6 无状态地址自动配置规范](https://www.rfc-editor.org/rfc/rfc4862.html#section-5.5)

验收时可以重新运行三台 PC 的获取命令，再查看地址、重跑 ping。路由器配置已由 `write memory` 保存。
