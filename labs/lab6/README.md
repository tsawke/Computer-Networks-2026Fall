# Lab 6：CDN 与 WebSocket 实验及 Prac Check

## 6.1 查询 CDN

在 PowerShell 中运行：

```powershell
cd D:\workspace\Computer-Networks-2026Fall\labs\lab6
curl.exe -L -D - -o ".\cdn-check-image.jpg" "https://k.sinaimg.cn/n/www/index/12377app.png/h50l50t1q806f6.jpg"
nslookup www.sina.com.cn
nslookup k.sinaimg.cn
```

图片来自新浪首页；域名 `www.sina.com.cn` 是网站域名，`k.sinaimg.cn` 是本次图片资源的域名。网站和图片各自的 DNS（Domain Name System，域名系统）查询结果可能指向不同的 CDN（Content Delivery Network，内容分发网络）节点。`curl -D -` 输出响应头，`-o` 将图片保存到本机，`-L` 跟随重定向。检查前请重新运行，因为地址和缓存状态会变化。

2026-10-27 本机实测的原始响应保存在 `cdn-headers.txt`，图片保存在 `cdn-image.jpg`。其中 `X-Cache: HIT.44`、`X-Response-Cache: edge_hit` 和 `X-Bdcdn-Cache-Status: TCP_HIT` 显示缓存命中，`X-Via-CDN` 列出了请求经过的 CDN 层；`Cache-Control: max-age=2592000` 给出缓存新鲜期，单位为秒。示例响应中的 `X-Via-CDN` 第一层 `s=59.38.117.50` 是响应头记录的服务端地址；这只能说明该次请求路径中的节点，不能直接把它当成本机 DNS 解析结果。`HIT` 表示此次请求命中缓存，不能保证每次都命中。

本次 `nslookup` 保存于 `dns-website.txt` 和 `dns-cdn.txt`：本机使用 198.18.0.2 解析器，分别返回 198.18.0.135 和 198.18.0.137。这台机器的代理环境中它们是用于代理的虚拟地址，不应当作为真实 CDN 节点公网地址。即使指定 223.5.5.5，当前代理环境下仍返回同类虚拟地址，不能据此认定已绕过代理。若现场环境允许，可暂时使用没有 DNS 劫持的网络或关闭代理后重复 `nslookup`；请以你实际的网络和连接状态为准。

补充对照：`doh-website.json` 和 `doh-cdn.json` 是本机通过 HTTPS（Hypertext Transfer Protocol Secure，安全超文本传输协议）请求 Cloudflare 的 DNS over HTTPS（DoH，通过 HTTPS 查询域名系统）接口的原始结果，包含 CNAME（Canonical Name，规范名称）链及 A 记录。例如本次图片域名返回 151.242.229.118、151.242.229.119、151.242.229.121、151.242.229.122。可用下列命令重查：

```powershell
curl.exe -H "accept: application/dns-json" "https://cloudflare-dns.com/dns-query?name=www.sina.com.cn&type=A"
curl.exe -H "accept: application/dns-json" "https://cloudflare-dns.com/dns-query?name=k.sinaimg.cn&type=A"
```

这两个响应反映该次 Cloudflare 解析器的视角，实际经过代理，解析器地理位置未知，因此不能当作本地直连结果或所访问节点的保证。DNS 的节点选择、时间、网络、解析器与缓存都会影响结果。

请在另一个省份的同学电脑上对同一网址及图片域名运行上面的 `nslookup`，记录省份、日期时间、使用的 DNS、代理状态和结果，再与本机对比。若对方也使用代理，应注明解析视角；不同省份也有可能得到相同地址。这个跨省结果需要由对方实际测量。

## 6.2 运行弹幕

已建立虚拟环境并安装 `requirements.txt` 中的 `websockets==15.0.1`。在 PowerShell 中运行：

```powershell
cd D:\workspace\Computer-Networks-2026Fall\labs\lab6
.\.venv\Scripts\python.exe .\ws_practice\server.py
```

保持这个终端打开，再在文件管理器打开 `ws_practice\danmu.html`，复制成 3 个浏览器标签页。打开后在任意一个标签页输入文字并点击 `Send`；三个页面都会显示该条弹幕。分别从三个标签发送一条消息。完成后回到服务器窗口按 Ctrl+C。原始页面依赖在线加载 jQuery，因此需要网络连接。

如果换了电脑或虚拟环境失效，先在本目录执行以下命令，然后重新启动服务：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Python（Python 编程语言）服务器用集合维护在线连接；接收到一个文本帧后，向集合中每个连接发送原消息，包括发送者。浏览器用 WebSocket（WebSocket 双向通信协议）和服务器保持 TCP（Transmission Control Protocol，传输控制协议）连接，收到消息后在屏幕创建从右向左移动的文字。客户端 HTML、JavaScript 和 CSS 保持原始模板。

## Wireshark 抓包和现场讲解

1. 启动 Wireshark（网络抓包分析工具），选择 `Adapter for loopback traffic capture`，开始抓包；如果该选项不存在，请检查 Npcap（Windows 抓包驱动）的环回支持。
2. 启动服务器并打开三个标签页，发送一条容易辨认的文字。显示过滤器输入 `tcp.port == 8765`；查看握手后可切换 `websocket`。
3. 找到三个从不同客户端端口发送的 HTTP（Hypertext Transfer Protocol，超文本传输协议）`GET`，请求含 `Upgrade: websocket`；服务端对应返回 `101 Switching Protocols`。
4. 找到客户端发给端口 8765 的文本帧，再找服务器向三个客户端端口发出的同内容文本帧。客户端发往服务器的帧带 mask（掩码），服务器发往客户端的帧不带 mask。消息只被发送一次，由服务器广播给 3 个连接。
5. 结束抓包并保存，向助教展示三个标签页与这些帧。TCP 分段或 Wireshark 重组可能影响显示方式；以实际抓包为准。

已保存当前版本的真实抓包 `websocket-minimal.pcapng`，采集自 2026-10-27 的本机环回接口。帧 4/6、11/13、18/20 分别是三个页面的 GET/101；帧 22 是一个客户端发出的 `lab6 broadcast`，帧 24、26、28 是服务器分别向三个客户端发出的同一消息。源端口会随每次运行改变，以上帧号只适用于这个文件。

现场可能被问到：WebSocket 初始使用 HTTP 升级握手，收到 101 后在同一 TCP 连接上双向传输帧；一次连接无需为每条消息重新发送 HTTP 请求。服务器收到一条消息后遍历在线连接发送，因此每个标签页都能收到。CDN 将内容缓存在靠近用户的边缘节点，`HIT`、`edge_hit` 和 `X-Via-CDN` 为本次请求提供缓存及经过节点的证据。
