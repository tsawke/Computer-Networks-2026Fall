# CS305 答辩问答与实验备查

[六页幻灯片](CS305_slides.pdf)　[完整原理和代码位置](CS305_summary_zh.md)　[英文讲稿](CS305_pre_script_en.md)

**四类核心问题共 25 题，另有 6 题实验备查。** 读完问题先自己回答，再看英文示范。每名组员都要能从架构讲到故障恢复。实验记录在文末，只有追问涉及验证方法或设计依据时才需要用。

## 架构与缓存（第 2–3 页）

### 1. What did you build, and how do the components work together?

The course provides the origin and the network framework. We built the edge servers and the client. The client gets a trusted list of sizes and hashes, called a manifest, from the origin. It measures the edges, chooses one for each chunk, verifies the bytes and assembles the file. On a cache miss, the edge fetches the chunk from the origin.

记住两条路径。内容分发网络（Content Delivery Network，CDN）的边缘节点发文件块，源站直接给客户端校验清单。选源改变数据路径，保持核对标准不变。

### 2. What happens if two files both have a chunk numbered zero?

We use the file identifier and chunk number together as the cache key. Each edge has one capacity limit across all files. A hit moves the entry to the newest position. When we exceed capacity, we remove the least recently used entry.

键解决跨文件混淆，最近最少使用（Least Recently Used，LRU）顺序决定容量不足时淘汰谁。写入时也会刷新位置。

### 3. Why release the lock on a cache miss?

A slow origin request could block every cache hit if we held the lock. We release it while fetching, verify the length and hash, then lock again to insert the chunk. Two simultaneous misses may fetch the same data twice. A second request could wait for the first if we tracked pending fetches by key.

最后一句是可选改进。现有代码保证缓存顺序和容量正确，允许并发未命中时重复回源。

## 测量与负载（第 4 页）

### 4. Is probe time the same as a network round trip?

We start timing when the connection starts and stop at the last byte of the probe reply. That includes connection setup and server processing. A small probe can finish quickly even when the path carries large chunks slowly.

网络往返时间（Round-Trip Time，RTT）关注数据来回一次的耗时。应用层计时还包含协议和服务端开销。

### 5. What does goodput tell you? What can make it misleading?

We divide the number of verified bits by the seconds from connection start to the last byte of the chunk. That gives us useful bits per second. A cache miss adds waiting time, so even a fast path can give us a low sample. We smooth the samples to reduce the effect of individual requests.

有效吞吐率包括这次请求经历的等待，不能当作链路配置带宽。校验失败的字节不进入成功速率样本。

### 6. How does the moving average react to a change in speed?

We use an exponentially weighted moving average, or EWMA. The first verified chunk sets the estimate. Suppose we expect eight megabits per second and measure four. We give the new sample three quarters of the weight, so our next estimate is five. We can react quickly to a slowdown while keeping some history.

指数加权移动平均（Exponentially Weighted Moving Average，EWMA）把第 \(t\) 次实测 \(G_t\) 和旧估计 \(\widehat G_{t-1}\) 混合。若 \(S\) 个有效字节从开始连接到收完用时 \(\Delta t\) 毫秒，则 \(G_t=0.008S/\Delta t\)，单位为兆比特每秒。更新公式为 \(\widehat G_t=(1-\alpha)\widehat G_{t-1}+\alpha G_t\)。默认情况下，实测值低于旧估计时 \(\alpha=0.75\)，实测值大于旧估计的 1.5 倍时取 0.65，其他情况取 0.25。

### 7. Why do two different rules use 65 percent?

On slide four, 65 percent is the weight of a strong recovery sample. On slide five, it is a threshold for an early trial after a sharp slowdown. Both rules compare the new sample with the old estimate. The trial decision uses the raw sample before smoothing.

旧估计为 8 时，测得 16 超过 12，按 65% 的权重更新成 13.2。若恰好测得 12，按 25% 的权重更新成 9。相反，测得 4 时，提前探索比较 \(4<0.65\times8=5.2\)，成立。此时速率按 75% 的权重更新成 5。服务器占用率另有自己的平滑权重。

### 8. Why subtract your own traffic from server load?

Our prediction already accounts for the chunks we have in flight. If the server reports three busy slots out of four and we occupy one, we estimate that other clients use two of the four slots. That helps us avoid counting our own traffic twice.

自身并发数和服务器采样时刻可能错开，因此这是估计。状态读数过期后，调度器会停止使用它来估算外部占用。

### 9. Can you walk us through the load penalty?

We call the estimated fraction of slots used by others L. We subtract our share from the smoothed load and use zero if the result is negative. We multiply the time estimate by one plus four times L squared, with an extra term above half capacity. At fifty percent external load, the multiplier is two. At seventy-five percent, it is four point seven five.

第 4 页中，服务器共有 \(K\) 个位置，我们占了 \(N\) 个。从平滑后的总占用率 \(u\) 中扣除我们的份额，得到 \(L=\max(0,u-N/K)\)。倍率公式为 \(P(L)=1+4L^2+6\max(0,L-0.5)\)。总占用 75%、自己占 25% 时，要代入 50%。若外部占用本身就是 75%，才代入 75%。先确认分母是服务器允许的全部并发请求数。

### 10. Why use a square and an extra penalty above fifty percent?

A small increase in load matters less when there are plenty of free slots. As the server fills up, new requests may have to wait. The square gives a gradual increase, and the extra term makes us shift traffic sooner under heavier load. The constants are design choices. A busy server may still have spare bandwidth, so a strong penalty can slow a download.

追问系数时，4 控制二次项，6 决定超过 0.5 后额外增加的斜率。刚好等于 0.5，额外项为 0。不同观测样本、不同负载形态可能适合不同参数。

## 调度与并发（第 5 页）

### 11. How do you score a server before it has sent a verified chunk?

We start with an assumed rate of twenty megabits per second and add the probe time. If we have no probe result either, we use twenty milliseconds. After the first verified chunk, we use measured goodput, which already includes time spent waiting.

设 \(S\) 是分块字节数，\(d_i\) 是节点 \(i\) 的平滑探测时间。初次估计 \(T_i=d_i+0.008S/20\)，固定项 \(D_i=d_i\)，单位都是毫秒。以 100,000 字节为例，没有任何测量时，\(T_i=20+40=60\) 毫秒。若已有速率但没有探测耗时，固定项取 0。

### 12. What do the four labels under the cost formula mean?

First we estimate the request time from the smoothed rate. Second, each of our active requests adds 55 percent of the transfer portion, leaving the fixed delay unchanged. Third, we multiply by the penalty for other clients. Finally, a failed probe raises the score by 35 percent. We compare eligible servers again for each chunk.

第 5 页把成本写成 \(C=[T+0.55N(T-D)]P(L)R\)。第二个下括号表示自己的请求带来的额外成本，\(T-D\) 是传输部分。下面用下标 \(i\) 区分不同服务器。\(\widehat G_i\) 为节点 \(i\) 最新的平滑速率，\(T_i=0.008S/\widehat G_i\)，\(D_i=\min(d_i,T_i/2)\)。\(N_i\) 是自己的在途分块数，\(P(L_i)\) 是第 4 页的负载倍率。最近探测失败时 \(R_i=1.35\)，否则为 1。完整排序公式为 \(C_i=\bigl[D_i+(T_i-D_i)(1+0.55N_i)\bigr]\,P(L_i)\,R_i\)。

### 13. Why cap the fixed part and keep a server after a failed probe?

A slow probe could make the entire request look like fixed overhead. Keeping at least half of the estimate in the transfer term lets us account for competing requests. A single probe failure can be temporary, so we raise the score by 35 percent and keep the server available for a later trial.

有历史速率时，若 \(T_i=100\) 毫秒、探测耗时 90 毫秒，固定部分最多取 50 毫秒。一个本机在途请求使成本变成 \(50+50\times1.55=127.5\)。0.55 和 1.35 是工程参数。探测失败提高成本，完整数据校验失败则触发隔离。

### 14. Can you calculate the scores for two eligible servers?

Suppose both servers have a free slot. A starts at 100 milliseconds. Ten are fixed, so our active transfer adds 55 percent of the remaining 90. That brings the score to 149.5. Other clients occupy half the slots, so the score doubles to 299. Both probes succeeded. B has no competing requests, so it wins with a score of 200. The scores rank the servers. Actual times may differ.

[技术手册第 5 页](CS305_summary_zh.md)给出了计算过程。额外成本 49.5 来自 0.55 × 1 × (100 − 10)。外部负载 50% 来自总占用 75% 减去自己的 25%。这两项分开算可以避免重复惩罚。最近一次探测失败时另乘 1.35。若负载状态已过期，忽略这份旧负载。

### 15. Why try a server that used to be slow?

If we stop sending chunks there, its last speed estimate can stay out of date. A probe measures delay, but a real chunk tells us how fast useful data arrives. An occasional trial costs time if the server is still slow. If it has recovered, we can move more work there.

试探用真实待下载的块。即使节点仍慢，只要校验通过，这个块就完成了。

### 16. Why 65 percent? What happens at exactly 65 percent?

With one transfer slot, a large slowdown can leave us waiting for the next scheduled trial. We try another available server early when the new rate falls below 65 percent of the old estimate and at least two chunks remain. Equality does not trigger this rule. A higher threshold reacts to smaller dips, and a lower one delays some switches.

这里全局只有一个位置，等当前块结束再给下一块选源。65% 是工程取舍。没有单独对所有门槛做对照，也没有证据证明它普遍最优。正好 65% 时，普通成本比较或周期探索仍可换源。首次采样、重试偏好和探索都能改变参与比较的候选集。若分值并列最低，客户端在这些节点中随机选一台。

### 17. How do you keep concurrency under control?

We check both the global request count and the count for the chosen edge. Each active request occupies one slot in each count. When it finishes, we release both slots. A failed chunk can enter the retry queue only after its previous request ends.

全局与单节点上限必须同时满足。全局名额取配置值和工作线程上限 10 中的较小值。单节点名额取客户端限制和已知服务端容量中较小者。同一块同一时刻只有一个在途请求。不同块才能同时从多台节点传输。

### 18. Why might two servers take just as long as one?

Both paths can share the same narrow link. If that link carries five megabits per second, both transfers together can use at most that rate. With independent paths, both can contribute bandwidth. Near the end, we also compare sending a chunk to a slow server now with waiting for a faster server to free a slot.

能并发和能加速是两个问题。独立线路可能提供额外带宽，共享瓶颈会限制总速率。

### 19. How do you account for your own parallel transfers?

We separate a fixed delay from the estimated request time. Each of our active transfers on that server adds 55 percent of the remaining transfer component to the cost. The load multiplier then accounts for other clients. That is why we subtract our share of busy slots first.

自己的并发先修正传输时间，再使用外部负载倍率。固定延迟最多取估计时间的一半。对于已有速率的节点，完整请求耗时已经包含固定开销，直接再加一次探测耗时会重复计算。

## 完整性与恢复（第 6 页）

### 20. When do you wait, retry or exclude a server?

A busy edge gets a cooldown. A retry delay from that edge applies to it alone. If a response ends early, we discard the partial data and retry the chunk. If a complete reply fails the length or hash check, we exclude that edge for this download. We stop when we have no valid source, no attempts left or no time left.

冷却结束只放一个试探请求。隔离要持续到本次任务结束。重试按块限次，初次请求也占一次。

### 21. What happens if a server asks you to wait but another server is free?

A 503 response means the service is unavailable. A 429 means there are too many requests. We honor a valid Retry-After delay on the server that sent it. The chunk has its own retry timer. Once that timer expires, another eligible server can take the chunk even while the first server is cooling down.

超文本传输协议（Hypertext Transfer Protocol，HTTP）中的 503 和 429 都可能是暂时故障。分块重试的退避、出错节点的冷却和整个任务的期限分别控制不同范围。另一节点可以接手，需要等该块自己的退避结束，并且有可用并发位置。

### 22. Why allow just one trial after cooldown?

If we reopen every slot at once and the server is still failing, we waste several attempts. We let one chunk through and restore normal use only if it passes verification. We also track a failure counter so that an earlier success cannot cancel a more recent failure.

试探请求记下发出时的故障代次。回收结果时核对代次，并确认节点没有被隔离。隔离节点即使后来有旧请求成功，本次文件内也不再分配新块。

### 23. Why do you need four time limits?

The connection timeout limits how long we wait to connect. The idle timeout limits a gap with no new bytes. A server could send one byte at a time and avoid that limit, so we also bound the time to receive the whole response body. The file deadline covers all attempts and the final checks.

能举出零星发字节这个反例，就能解释为什么读取空闲和整个响应体需要分别计时。

### 24. Why verify the entire file after checking every chunk?

Good chunks can still land in the wrong order. We multiply the chunk number by the standard chunk size to get its byte offset. We write the verified bytes there. Then we read the temporary file back in order and check its full length and hash. Only then do we replace the target in one step. A failed download leaves the original file intact.

原子替换表示目标路径从旧文件一次切换到新文件。大文件写入和校验发生在临时文件上。

### 25. What if both edges send the same wrong bytes?

We check both against the manifest from the origin. If neither passes and no other edge is available, we fail the download and keep the old file. This depends on having a trusted manifest.

两台服务器互相同意也不代表内容正确。可信清单独立于被校验的数据来源。

## 可选实验备查

**为什么放在这里？** 12 月 18 日邮件和课程群通知已免除现场演示和陈述中的实验展示。原始[评分表第 5.4 节](../sustech-cs305-f26-project-starter/docs/Specification.pdf)仍列有实验与证据。通知没有说明这 4 分是否调整，也没有说一定会问实验。本节的用途是给设计问题提供可以核实的事实。若时间有限，先把上面四类机制讲清楚。下面的数字均来自本地记录。

### How do you know the client switched in both directions?

We swapped the two server rates twice during a download. We counted chunk requests to the server that had just become faster. In one run, the count rose from three to eleven after the first swap and from three to ten after the second. We required an increase after both swaps.

[标准场景原始记录](../work/perf-lab/replay120/summary.jsonl)中查找 `nominal`、`role=0`、`repeat=0`。A 先快，配置速率为 8 和 2.5 兆比特每秒。按代理收到分块请求的时刻计数，窗口分别为交换前 0.76 秒和交换后等待 0.22 秒再观察 0.76 秒。第一次看 B，第二次看 A。配置量是速率，观测量是请求数。

### Did the optimization solve every case? Why did the rerun improve?

The original client passed 88 of 120 local trials. The revised client passed 115. All five misses still produced correct files. We ran the same revision again with fewer simultaneous experiments and all 120 passed. The earlier logs cannot tell us exactly why those five missed the switching target.

12 种条件，每种让两个节点分别先快，各 5 次。每次下载两次换速都达标才算一次成功。首轮未通过的五次有三次速差小，一次延迟不对称，一次高延迟。比较代码版本时用 88 和 115。后面的 120 是同一优化包在不同并行安排下的复测。课程按两种起始顺序中较低的成功率判分，官方窗口没有公开。见[性能报告第 1、6 节](../CS305-performance.md)和[复测汇总](../work/perf-lab/replay120/audit.json)。

### How do you know two servers actually delivered data in parallel?

We recorded when each read returned bytes for different chunks from different servers. With two transfers allowed globally and one per server, the longest overlap was 156 milliseconds. We saw 11 reads on one side and 15 on the other during that interval.

[接收记录](../work/perf-lab/replay120/read-check.json)里，全局 4、单节点 2 时另测到 328 毫秒，双方各有 13 和 15 次非空读取。重叠时长指两个分块从首次读到数据到末次读到数据的区间交集。它支持确有并行传输，无法单独说明下载加速多少。同一份记录还包含缓存并发例子，18 次访问得到 12 次命中和 6 次未命中，代理记录 6 次回源。

### Did the client always finish sooner when it shifted traffic?

No. In one test, the faster server was busy but still had bandwidth available. Moving more chunks to the slower server increased the mean transfer time from 4.334 to 5.186 seconds. That is why we measured both where requests went and how long the transfer took.

下表中的传输耗时均从代理收到第一个分块请求到最后一个分块请求处理结束，单位为秒。不同测试使用的基准不同。[选源与负载记录](../work/perf-lab/linux-audit.log)和[固定网络对照](../CS305-performance.md)可分别查证。

| 要解释的现象 | 实际对照 | 可以说明什么 |
|---|---|---|
| 单并发下的选源 | 同一份 48 块文件，轮流选两台节点耗时 5.746 秒，自适应选源耗时 3.168 秒，快节点从 24 块变为 45 块 | 这次比轮流选源缩短约 44.9%。基准是轮询。 |
| 负载变化 | 较快节点 4 个位置中有 3 个被后台占用，另一节点收到的请求从 2/19 变为 17/18 | 比较的是两个观察窗口内的份额。 |
| 负载变化的重复测量 | 6 组条件各 4 次，空闲节点份额提高至少 20 个百分点的次数从原提交 #306 的 13/24 变为优化版的 24/24 | 用加载前 0.80 秒和加载后 0.55 至 1.35 秒比较。20 个百分点为本地判据。 |
| 独立链路 | 原提交 #306 与优化版各跑 2 次，均值为 2.361 和 2.004 秒 | 两条可独立使用的路径有机会加快传输。 |
| 较快节点繁忙 | 相同两个版本各跑 2 次，均值为 4.334 和 5.186 秒 | 服务占用高时，链路仍可能有富余带宽。 |
| 共享瓶颈 | 共同速率上限 5 兆比特每秒，各跑 4 次，均值均约 3.339 秒 | 两条路径可以同时传输，仍共享总上限。 |
| 短文件 | 每版 6 次，均值分别为 1.077 和 1.112 秒 | 这组数据中优化版略慢，文件短时试探带来的收益可能有限。 |

### How did you check that a corrupt server was really excluded?

We corrupted one reply from the east server. The client rejected chunk zero and requested it from the west server. After quarantine, the proxy saw zero new chunk requests to the east server. The final file matched the manifest.

[故障日志](../sustech-cs305-f26-project-starter/runtime/verify-corrupt_demo.json)记录的顺序是校验失败、隔离、重派、完成。关键在于代理独立观察到隔离后没有新的分块请求，并且整文件指纹正确。这里的块号来自这次记录，调度先后可以改变块号。

### What did the functional tests cover?

The final package passed all five public samples and eight extra checks on Linux. On Windows, one timeout check failed. In ten follow-up runs the reported timeout varied, but all ten preserved the old file and removed the temporary file.

[Linux 记录](../work/perf-lab/replay120/linux-functional.log)包含回源校验、跨文件缓存、空文件、输出路径、等待与重试、下载中失效和整文件检查。[Windows 扩展检查](../work/perf-lab/replay120/windows-functional.log)为 7/8，跳过了外部符号链接子项。[专项复查](../work/perf-lab/replay120/windows-deadlines.json)中 7 次报告响应体超时，3 次报告网络超时。功能结果、换速判据和正式课程分数要分开解释。
