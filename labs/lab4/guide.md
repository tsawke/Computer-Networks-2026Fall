# Practice 1 实验指南

测试文件是无换行的 `0123456789`，共 10 字节。原代码由课件截图转录，保留其行为。修改版用于单个字节范围练习，不是完整的 HTTP 条件请求或多范围实现。

## 运行原版并抓包

在 PowerShell 7 中运行：

```powershell
cd 'D:\workspace\Computer-Networks-2026Fall\labs\lab4'
python .\p1_range_original.py
```

保持终端运行。在 Wireshark 选择回环接口（通常为 Adapter for loopback traffic capture），开始抓包，显示过滤器使用 `tcp.port == 8000`。TCP 是 Transmission Control Protocol（传输控制协议），此处承载 HTTP，即 Hypertext Transfer Protocol（超文本传输协议）。

另开一个 PowerShell 7 终端依次运行：

```powershell
curl.exe --noproxy "*" -i -v "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:x=0-1" "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:x=11-" "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:Bytes=0-1" "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:bytes=0-1" "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:bytes=11-" "http://localhost:8000/test_range.txt"
```

`--noproxy "*"` 使这些实验请求直接连接本机；`-i` 显示响应头，`-v` 显示详细交互，`-H` 设置请求头。未知范围单位 `x` 应被忽略；`Bytes` 与 `bytes` 等价。

在 Wireshark 中右键相应请求，选择 Follow → TCP Stream，检查请求、响应头及实际传输正文。若 HTTP 未被自动识别，可通过 Analyze → Decode As 将该端口解码为 HTTP。curl 可能只显示 Content-Length 声明的部分，或提示收到额外数据；不要据此认定服务器只发送了两个字节。保存抓包为 `original.pcapng`。

## Q1：原版是否支持 200、206、416？

原版能够产生这三种状态码，但部分响应的语义或正文不正确。下面是本机 Python 3.13.9 下的真实测试结果。自动测试使用临时回环端口，正文长度用原始套接字读到连接关闭后统计；这些结果不是 Wireshark 抓包。

| 请求 | 原版状态码 | 原版 Content-Length | 原版实际正文 | 修正版状态码 | 修正版正文 |
|---|---:|---:|---|---:|---|
| 无 Range | 200 | 10 | 0123456789 | 200 | 0123456789 |
| x=0-1 | 206 | 2 | 0123456789 | 200 | 0123456789 |
| x=11- | 416 | 未提供 | 空 | 200 | 0123456789 |
| Bytes=0-1 | 206 | 2 | 0123456789 | 206 | 01 |
| bytes=0-1 | 206 | 2 | 0123456789 | 206 | 01 |
| bytes=11- | 416 | 未提供 | 空 | 416 | 空 |
| bytes=0-99 | 416 | 未提供 | 空 | 206 | 0123456789 |
| bytes=-3 | 206 | 4 | 0123456789 | 206 | 789 |
| bytes=5-2 | 206 | -2 | 56789 | 200 | 0123456789 |

## Q2：缺陷与修复

原版直接取等号后的内容，没有检查单位。修正版对 `bytes` 做大小写不敏感匹配，未知单位回退到普通响应。

原版只执行 `f.seek(start)`。继承的 `copyfile()` 会从当前位置读到文件末尾，`Content-Length` 本身不会限制服务器写出的字节数。修正版覆盖 `copyfile()`，最多发送 `end - start + 1` 字节。

原版在 `end >= file_size` 时直接返回 416。对于起点仍在文件内的有效区间，应把终点截断到文件最后一个字节。修正版使用 `min(end, size - 1)`；起点越界则返回 416。

原版把后缀范围 `bytes=-3` 解释成 `0-3`。修正版把它解释为文件的最后 3 字节，即 `7-9`。

原版没有检查区间逆序，`bytes=5-2` 会产生负数 Content-Length。修正版选择忽略格式无效的 Range，返回完整文件 200。忽略或拒绝无效范围都可以；此处的 200 是明确的实现策略。多个范围也统一忽略，不实现 multipart 响应。

原版 `send_head()` 同时影响 HEAD 方法，却没有排除它。HEAD 只获取响应头，Range 的范围语义在这里仅适用于 GET；修正版对 HEAD 使用父类处理。

原版先发送 206，再打开文件；宽泛异常捕获还可能在成功响应已发出后尝试发送另一份响应。修正版先打开文件并定位，再发送成功响应头，并缩小异常处理范围。

类名虽然包含 KeepAlive，但原版继承的响应协议版本默认是 HTTP/1.0。修正版明确使用 HTTP/1.1，并为无正文的 416 添加 Content-Length: 0、为每个请求重置范围状态，使用线程服务器处理连接。原版 HTTP/1.0 的 416 可用关闭连接标记结束，不能仅因没有 Content-Length 就认定它在该模式下非法。

## 修改后复测

在原服务器终端按 Ctrl+C，再从同一目录运行：

```powershell
python .\p1_range_fixed.py
```

重新开始 Wireshark 抓包，执行前面的命令，再补充：

```powershell
curl.exe --noproxy "*" -i -v -H "Range:bytes=0-99" "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:bytes=-3" "http://localhost:8000/test_range.txt"
curl.exe --noproxy "*" -i -v -H "Range:bytes=5-2" "http://localhost:8000/test_range.txt"
```

修正版 `bytes=0-1` 应包含 `Content-Range: bytes 0-1/10`、`Content-Length: 2`，且实际正文只有 `01`。`bytes=11-` 应返回 416，包含 `Content-Range: bytes */10` 和 `Content-Length: 0`。保存为 `fixed.pcapng`，保留对应终端与流内容截图。

## 自动测试证据

```powershell
python -B .\verify_practice.py
```

脚本临时启动两种处理器，使用本机动态端口，完成后自动关闭。它检查 15 个输入用例、修正版在同一连接上的 4 次连续请求，并对每个版本执行 6 次 curl 请求。所有修正版断言已通过。原始结果见 `test_results.json`，curl 输出见 `curl_results.txt`。这不代替课程要求的手动 Wireshark 抓包。

协议参考：https://www.rfc-editor.org/rfc/rfc9110.html#section-14

Python 参考：https://docs.python.org/3/library/http.server.html

Wireshark 回环抓包：https://wiki.wireshark.org/CaptureSetup/Loopback
