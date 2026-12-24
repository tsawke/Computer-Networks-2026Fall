# Lab 13 Practice 1｜续租与释放 IPv4 地址

DHCP（Dynamic Host Configuration Protocol，动态主机配置协议）由 R1 把地址、掩码和默认网关租给客户端。“续租”是请求延长当前地址的使用期限，“释放”是把地址还给服务器。验收时要在 Wireshark 里指出 `ip dhcp -r` 和 `ip dhcp -x` 各产生什么报文。拓扑和配置取自讲义第 10 页，题目在第 16 页。[Lab 13 讲义](D:/workspace/Computer-Networks-2026Fall/labs/lab13_DHCP_SLAACinIPv6.pdf)

在 GNS3 点 **File → Open Project**，选择[本题拓扑](D:/workspace/Computer-Networks-2026Fall/labs/lab13-practice1/lab13-practice1.gns3)。点顶部绿色三角启动设备，双击对应设备打开控制台。每条命令单独按回车。路由器首次启动如果问 `Would you like to enter the initial configuration dialog? [yes/no]:`，输入 `no`，按提示回车进入控制台。看到 `Router>`、`R1>` 或 `R2>` 时，先输入 `enable`，在 `#` 提示符下继续。

## 配好讲义中的 DHCP 服务器

在 **R1** 输入下列命令。R1 的 `f0/0` 是接交换机的接口，也是客户端默认网关。地址池在 `192.168.1.0/24`，排除 `.1` 和 `.2` 后，干净状态下 PC1 一般先拿到 `192.168.1.3/24`。DNS（Domain Name System，域名系统）服务器地址和 12 小时租期沿用讲义示例。

```text
configure terminal
hostname R1
interface f0/0
ip address 192.168.1.1 255.255.255.0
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

## 第一项　续租 `ip dhcp -r`

1. 在 GNS3 右击 **Switch1—R1** 那根线，点 **Start capture → OK**，并打开 Wireshark。顶部显示过滤栏输入 `dhcp` 并回车。
2. 在 **PC1** 输入 `ip dhcp`，等待显示地址和网关。接着输入 `show ip` 记录当前地址。初次申请通常能看到 Discover（寻找服务器）、Offer（给出候选地址）、Request（请求使用）、ACK（Acknowledgment，确认）四种报文。
3. 记下当前最后一帧的编号，在 **PC1** 输入 `ip dhcp -r`。在 Wireshark 只看这条命令后来新增的帧，展开 **Dynamic Host Configuration Protocol → Option (53) DHCP Message Type**。讲义里的简化续租过程是 **Request（类型 3）→ ACK（类型 5）**。VPCS 的手动续租实现还可能先发 **Discover**、收 **Offer**，再完成 Request、ACK。若看到 Discover，可以展开 **Option (50) Requested IP Address**，核对它是否填了原来的地址。再输入 `show ip` 核对最终地址。[VPCS 的续租命令实现](https://github.com/GNS3/vpcs/blob/master/src/command.c#L609-L687) · [Discover 对原地址的处理](https://github.com/GNS3/vpcs/blob/master/src/dhcp.c#L90-L96)
4. 截下 `-r` 后实际出现的报文。验收可以说“我执行了续租命令，请求继续使用原地址。我用 Option 53 识别这次交换里的报文类型，并且用 ACK 和 `show ip` 验证最后取得的地址。”

## 第二项　释放 `ip dhcp -x`

1. 保持抓包，在 **PC1** 输入 `ip dhcp -x`，再输入 `show ip`。IPv4（Internet Protocol version 4，互联网协议第 4 版）地址预期清空。
2. 在 Wireshark 找新增的 **DHCP Release（类型 7）**，仍然展开 **Option (53)**。重点指给助教看是谁发的以及报文类型。按协议，Release 发给服务器，服务器可以回收租约，这个操作无需 ACK。
3. 这两组都截到后，在 PC1 输入 `ip dhcp` 重新领一个地址。这样助教现场打开时可直接看 `show ip`，也可以重做释放和续租。在 GNS3 右击链路点 **Stop capture**。在 Wireshark 用 **File → Save As** 把完整抓包另存到本题目录，便于现场打开。

若抓包只记录了初次申请，先确认 PC1 已拿到地址，再在抓包运行时重做 `-r` 和 `-x`。[VPCS 命令手册](https://github.com/GNS3/vpcs/blob/master/man/vpcs.1) · [DHCP 协议规范](https://www.rfc-editor.org/rfc/rfc2131.html#section-4.4)
