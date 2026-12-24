"""Teach DASH and CDN placement as separate, directly examinable topics."""
from exam_focus_support import tr, slide, history, exercise, check


def build(lang):
    def t(en, zh):
        return tr(lang, en, zh)

    W5, W6 = 'Week5-Application.pdf', 'Week6-Transport.pdf'
    suffix = '.zh-CN' if lang == 'zh-CN' else ''
    body = t('''<p>Dynamic Adaptive Streaming over HTTP (DASH) divides a video into chunks stored at several encoding rates. HTTP stands for Hypertext Transfer Protocol. The server publishes a manifest listing the available versions; the client estimates bandwidth and considers its buffer when choosing the next chunk's rate and location. It can change rate between chunks.</p><p>Encoding bitrate, available network throughput and download time are different quantities. A buffer absorbs short-term variation, but sustained insufficient input still causes stalls. For a question asking which technique lets the client adapt the video encoding rate, answer <strong>DASH</strong>.</p>''',
        '''<p>Dynamic Adaptive Streaming over HTTP（DASH，基于 HTTP 的动态自适应流媒体）将视频分块，保存多种编码码率。HTTP 的全称是 Hypertext Transfer Protocol（超文本传输协议）。服务器提供 manifest（清单），列出可选版本；客户端结合带宽估计和缓冲状态，选择下一块的码率与获取位置，并可在块之间切换码率。</p><p>编码码率（encoding bitrate）、网络吞吐量（throughput）与下载时间是不同的量。缓冲（buffer）吸收短时变化，持续输入不足仍会卡顿。题目问“客户端随带宽变化选择视频编码码率的技术”，应答 <strong>DASH</strong>。</p>''')
    body += exercise(lang, t('Name the adaptive streaming technique', '说出自适应流媒体技术'),
        t('<p>A client selects a lower-rate video chunk after estimating less available bandwidth. Name the technique and identify who selects the next rate.</p>', '<p>客户端估计可用带宽下降后，请求较低码率的视频块。这是什么技术？由谁决定下一块的码率？</p>'),
        t('<p><strong>DASH; the client.</strong> The manifest describes available versions. The client adapts its next request to delivery conditions and its buffer state.</p>', '<p><strong>DASH；由客户端（client）决定。</strong>清单列出可选版本，客户端结合交付条件与缓冲状态调整下一次请求。</p>'),
        t('Faithful concept restatement of recalled practice 3(8), physical PDF p.4, and 21fall practice 3(6), p.5; the added client-role question checks the lecture explanation.', '对应回忆整理卷 3(8)，PDF 物理第 4 页；21fall 整理卷 3(6)，第 5 页。额外追问客户端角色，用于核对课件中的机制解释。'))
    body += slide(lang, W5, 52, t('DASH chunks and manifest', 'DASH 分块与清单'))
    body += history(lang, 'recall', 4, '3(8)')
    body += check(lang, t('After bandwidth changes, who chooses the encoding rate requested for the next DASH chunk?', '带宽变化后，由谁选择下一块 DASH 请求的编码码率？'),
        [t('The client, using the available versions and delivery conditions.', '客户端，根据可用版本与交付条件。'), t('A router that rewrites the encoded video.', '改写视频编码的路由器。'), t('The DNS server for every video frame.', '逐视频帧决定的 DNS 服务器。')], 0,
        t('The client selects the version for its next request; the manifest lists the available versions.', '客户端为下一次请求选择版本；清单列出可用版本。'))
    dash = ('streaming', '08', t('DASH: client-controlled video adaptation', 'DASH：客户端选择视频码率'), body)

    body = t('''<p>A <strong>Content Distribution Network (CDN)</strong> stores and serves copies of content at multiple geographically distributed sites. This lets many users fetch content without all depending on one distant server and its outgoing link. The lecture asks a separate deployment question: <strong>where should those server clusters be placed?</strong></p><h3>The two server-placement strategies</h3><table><thead><tr><th>Strategy</th><th>Where servers are placed</th><th>What to recognize in a question</th></tr></thead><tbody><tr><td><strong>Enter deep</strong></td><td>Inside many access networks, within Internet Service Provider (ISP) networks.</td><td>Many distributed sites, deep in access networks and close to users.</td></tr><tr><td><strong>Bring home</strong></td><td>At Internet Exchange Points (IXPs), outside the access ISPs in the lecture model.</td><td>Fewer sites with larger server clusters at exchange points.</td></tr></tbody></table><p>The contrast is <strong>many sites inside access networks</strong> versus <strong>fewer large clusters at exchange points</strong>. Both are CDN deployment strategies. Server placement decides where copies are hosted; server selection decides which existing site serves a particular client. The Domain Name System (DNS) may assist selection. Geographic proximity alone does not guarantee the lowest network delay.</p>''',
        '''<p><strong>Content Distribution Network（CDN，内容分发网络）</strong>在多个地理位置保存并提供内容副本，让大量用户不必全部依赖一台远端服务器及其出口链路。课件接着讨论部署问题：<strong>这些服务器集群放在哪里？</strong></p><h3>两种服务器部署策略（server-placement strategies）</h3><table><thead><tr><th>策略</th><th>部署位置</th><th>做题识别关键词</th></tr></thead><tbody><tr><td><strong>Enter deep（深入接入网）</strong></td><td>深入许多接入网络（access networks），放在 Internet Service Provider（ISP，互联网服务提供商）网络内部。</td><td>节点多、分布广、靠近用户、inside ISPs。</td></tr><tr><td><strong>Bring home（集中于交换点）</strong></td><td>放在 Internet Exchange Point（IXP，互联网交换点）；按课件模型位于接入 ISP 外部。</td><td>站点较少、单个集群较大、at IXPs。</td></tr></tbody></table><p>关键区别是<strong>大量节点深入接入网</strong>与<strong>较少的大型集群集中在交换点</strong>，两者都在描述 CDN 的部署。服务器部署（server placement）决定副本放在哪里；服务器选择（server selection）决定某个客户端使用已有的哪处节点。Domain Name System（DNS，域名系统）可协助选择；地理最近也未必代表网络时延最低。</p>''')
    body += exercise(lang, t('Midterm question: name both placement strategies', '期中题：写出两种部署策略'),
        t('<p>Name the two CDN server-placement strategies taught in the lectures.</p>', '<p>写出课件中 CDN 的两种服务器部署策略。</p>'),
        t('<p><strong>Enter deep and bring home.</strong></p><p>If asked to explain the difference: enter deep places many CDN servers inside access networks, close to users; bring home uses fewer, larger clusters at Internet exchange points.</p>', '<p><strong>Enter deep 和 bring home。</strong></p><p>若还要求说明区别：enter deep 把大量 CDN 节点深入部署到接入网络内、靠近用户；bring home 在互联网交换点部署较少的大型集群。</p>'),
        t('Faithful restatement of recalled practice 3(4), physical PDF p.3, and 21fall practice 3(7), p.5. The supplied completed/adapted editions are not independently authenticated original exam papers.', '忠实重述回忆整理卷 3(4)，PDF 物理第 3 页；21fall 整理卷 3(7)，第 5 页。所给补全／改编版未独立证实为逐字还原的原始考卷。'))
    body += slide(lang, W5, 57, t('Lecture: enter deep and bring home', '课件：enter deep 与 bring home'), inline=True)
    body += slide(lang, W6, 4, t('Repeated CDN placement slide', '再次讲到的 CDN 部署原页'))
    body += history(lang, 'recall', 3, '3(4)')
    body += check(lang, t('Which CDN strategy places many nodes inside access networks?', '哪种 CDN 策略把大量节点放入接入网？'),
        ['Enter deep.', 'Bring home.', t('Stop-and-wait.', '停等协议。')], 0,
        t('Enter deep places many CDN servers inside access networks close to users; bring home uses fewer large clusters at IXPs.', 'Enter deep 将大量 CDN 节点放到接入网内部、靠近用户；bring home 在 IXP 部署较少的大型集群。'))
    body += f'<p><a href="midterm-recalled{suffix}.html#recall-q3-4-question">' + t('Original-number question and full solution →', '按原编号查看题目与完整解答 →') + '</a></p>'
    body += f'<p><a href="application-complete{suffix}.html">' + t('Complete application chapter: additional mechanisms and illustrations →', '完整应用层章节：更多机制与图示 →') + '</a></p>'
    cdn = ('cdn-placement', '09', t('CDN: enter deep and bring home', 'CDN：enter deep 与 bring home'), body)
    return [dash, cdn]
