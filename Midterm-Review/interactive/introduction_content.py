"""Introduction review: original lecture and assignment references use PDF physical pages."""

from math_markup import mathify, tex


def build(ref, assignment, quiz):
    """Return chapter sections for the shared static-site builder."""
    w1 = 'Week1-Introduction.pdf'
    w2 = 'Week2-Introduction 3.pdf'

    def slide(title, file, page, printed='not verified', show=False):
        # The shared reference builder creates the matching full-resolution image.
        source = ref(title, file, page, printed)
        if not show:
            return source
        stem = 'Week1-Introduction' if file == w1 else 'Week2-Introduction-3'
        image = f'assets/{stem}-p{page}.png'
        return (f'<figure><a href="{image}" target="_blank">'
                f'<img class="question" loading="lazy" src="{image}" '
                f'alt="{title}, original slide, physical PDF page {page}"></a>'
                f'<figcaption>{title} · PDF page {page}. Open the image to enlarge.</figcaption></figure>'
                + source)

    network = '''
<p>The Internet is a <strong>network of networks</strong>: end systems (hosts) run applications at the edge, while links and packet switches connect them through access networks and the core. The course presents both a structural view—hosts, links and switches—and a service view: infrastructure that applications use to exchange data.</p>
<div class="flow" role="img" aria-label="Hosts reach one another through access networks and an interconnected network core">Host A → access network → network core → access network → Host B</div>
<p>A <strong>protocol</strong> defines the format and order of messages exchanged by communicating entities and the actions taken when messages are sent, received or other events occur. A shared set of rules lets the two sides coordinate; simply connecting wires does not define the conversation.</p>
<h3>Access networks and physical media</h3><p>An access network connects a host to its first router. Cable, digital subscriber line (DSL，数字用户线路), Ethernet and Wi-Fi provide different access arrangements. Ask whether capacity is shared: homes attached to the same cable segment share access capacity, while a dedicated connection does not share that access link in the same way. Local deployments and actual rates vary.</p>
<p>Bits propagate through guided media such as twisted-pair copper, coaxial cable and optical fiber, or through unguided radio. <strong>Link rate</strong> measures how fast bits are put on a link; <strong>propagation speed</strong> describes how fast a signal travels through its medium. Fiber is resistant to electromagnetic interference; radio conditions can vary with interference and obstacles.</p>
<h3>Internet structure and packet movement</h3><p>Hosts connect through Internet service providers (ISPs，互联网服务提供商). Access, regional, transit and content-provider networks interconnect; an Internet exchange point (IXP，互联网交换点) lets participating networks exchange traffic. A content provider may operate its own network and peer at multiple locations.</p>
<p><strong>Routing</strong> selects paths across a network. <strong>Forwarding</strong> is the local action of transferring a packet from an input to the appropriate output interface at a switch. A forwarding decision uses the router's forwarding table; choosing an entire path and handling one local hop are different questions.</p>
''' + quiz('Which statement describes forwarding?', ['A router selects an outgoing interface for an arriving packet.', 'A host changes the propagation speed of a fiber.', 'A network protocol is a physical cable.'], 0, 'Forwarding is a local router action; routing determines paths across the network.')

    switching = mathify(r'''
<p>In <strong>packet switching</strong>, a message is broken into packets and link capacity is shared on demand. In the course's <strong>store-and-forward</strong> model, a switch must receive an entire packet before it begins sending that packet on the next link. A packet may wait in an output queue; a finite buffer can fill and drop it.</p>
<p><strong>Circuit switching</strong> reserves resources along a path for a connection. Reserving a portion makes capacity predictable for the circuit, but unused reserved capacity remains idle. Frequency Division Multiplexing (FDM，频分复用) assigns frequency bands; Time Division Multiplexing (TDM，时分复用) assigns repeating time slots.</p>
<h3>Separate slot rate from long-run share</h3><p><strong>Additional example.</strong> A \(12\,\mathrm{Mbit/s}\) link allocates one of four equal time slots to each of four circuits; ignore overhead. Each circuit has a long-run average share of \(12/4=3\,\mathrm{Mbit/s}\). During its own slot the link sends at \(12\,\mathrm{Mbit/s}\). A frequency bandwidth in hertz alone does not determine a bit rate without a specified coding or modulation scheme.</p>
<p>Compared with FDM, TDM can avoid frequency guard bands between circuits and suits digital multiplexing. Its slots may still require timing and framing overhead, so the actual efficiency depends on the implementation.</p>
<p>Packet switching can use capacity statistically: idle senders do not reserve a fixed share. Bursty demand can also lead to queues or loss. The probability example on the slide requires a model for user activity; treating users as independent is a supplementary assumption.</p>
<div class="flow" role="img" aria-label="Store and forward: receive all bits, then send the packet on the next link">Receive the whole packet → wait if the output is busy → transmit on the next link</div>
''') + quiz('A packet reaches a store-and-forward switch. When may the switch begin transmitting that packet on the next link?', ['After it has received the complete packet, if the output is available.', 'As soon as the first bit arrives.', 'Only after all packets in the entire message arrive.'], 0, 'Store-and-forward waits for the complete packet; it does not require waiting for all other packets.') + quiz(r'For four equal TDM slots on a \(12\,\mathrm{Mbit/s}\) link, what is each circuit’s long-run average share, ignoring overhead?', [r'\(3\,\mathrm{Mbit/s}\)', r'\(12\,\mathrm{Mbit/s}\) continuously', r'\(48\,\mathrm{Mbit/s}\)'], 0, r'Each circuit uses one quarter of the time: \(12/4=3\,\mathrm{Mbit/s}\) on average.')

    delay = mathify(r'''
<p>Four components contribute to nodal delay: <strong>processing</strong> checks and selects an output; <strong>queueing</strong> waits for that output; <strong>transmission</strong> places all packet bits on the link; <strong>propagation</strong> carries the signal across the link. Queueing depends on the traffic and service process.</p>
<div class="formula">\[d_{\mathrm{nodal}}=d_{\mathrm{proc}}+d_{\mathrm{queue}}+d_{\mathrm{trans}}+d_{\mathrm{prop}}\]\[d_{\mathrm{trans}}=\frac{L}{R},\qquad d_{\mathrm{prop}}=\frac{d}{s}\]</div>
<p>\(L\) is packet size in bits, \(R\) link rate in bits/s, \(d\) distance and \(s\) propagation speed in matching distance/s. The two ratios produce seconds. Convert bytes to bits and kilometres to metres before calculation.</p>
<div class="interactive"><h3>Try the transmission calculation</h3><p>Enter the packet size and the rate; this calculates \(L/R\) only. Add propagation, queueing and processing separately when the question requires them.</p><label>Packet length (bits) <input id="bits" type="number" min="1" value="12000"></label><label>Link rate (Mbit/s) <input id="rate" type="number" min="0.001" step="any" value="2"></label><p id="calc" aria-live="polite"></p></div>
<h3>Store-and-forward and pipelining</h3><p>For one \(L\)-bit packet across \(N\) equal-rate links, assuming store-and-forward, no other delay and no contention, the packet takes \(NL/R\). For \(P\) equal packets sent back-to-back under the same model, the first needs \(N\) transmission intervals; each subsequent packet adds one interval.</p>
<div class="formula">\[T_{\mathrm{finish}}=\frac{(N+P-1)L}{R}\]</div><p><strong>Additional example.</strong> Three links and four packets, each \(12{,}000\,\mathrm{bit}\) at \(2\,\mathrm{Mbit/s}\): one transmission interval is \(6\,\mathrm{ms}\). The first packet finishes after \(3\times6=18\,\mathrm{ms}\); the remaining three finish one interval apart, so the last finishes after \((3+4-1)\times6=36\,\mathrm{ms}\). This model excludes propagation, processing and queueing. Different link rates or packet sizes require a new timeline.</p>
<h3>Worked question: all delay components</h3><p><strong>Adapted from Written Assignment 1 Q4(i).</strong> Three links each transmit a packet in \(6\,\mathrm{ms}\); propagation delays are \(20\), \(16\) and \(4\,\mathrm{ms}\); two switches together add \(6\,\mathrm{ms}\) processing. With store-and-forward and no queueing: transmission \(3\times6=18\,\mathrm{ms}\); propagation \(20+16+4=40\,\mathrm{ms}\); processing \(6\,\mathrm{ms}\); total \(64\,\mathrm{ms}\). The question supplies packet size, link rates, distances, propagation speed and switch processing delay; the individual 6, 20, 16 and 4 ms values are calculated from those parameters.</p>
<h3>Queues, loss and throughput</h3><p>For \(N\) equal packets arriving simultaneously to an empty idle link with no other traffic, packet \(k\) waits \((k-1)L/R\). Summing the waits gives average queueing delay \((N-1)L/(2R)\). A packet's own transmission time is not part of its queueing wait. In Assignment 1 Q5(b), batches are spaced by exactly one full batch-service time; this is why the same average applies there.</p>
<div class="formula">\[\overline{d}_{\mathrm{queue}}=\frac{1}{N}\sum_{k=1}^{N}\frac{(k-1)L}{R}=\frac{(N-1)L}{2R}\]</div>
<p>For an average arrival rate \(a\) packets/s, offered traffic intensity is \(La/R\). Bursts can cause queueing and finite-buffer drops even when this long-run average is below one. If offered load persistently exceeds service capacity, an infinite queue grows without bound. Intensity alone does not determine an exact waiting time.</p>
<p><strong>Throughput</strong> is the rate of successful delivery in bits/s. In a simple single-flow path with no competing traffic, sustainable throughput is limited by the smallest link rate. With shared links, use the available share given by the problem, rather than assuming every flow receives the full physical link rate.</p>
<p><strong>Additional example.</strong> A path has links of \(10\), \(4\) and \(8\,\mathrm{Mbit/s}\). With one flow, no other limitation and sufficient data, the bottleneck is \(4\,\mathrm{Mbit/s}\); sending an \(8\,\mathrm{Mbit}\) file at that steady rate takes approximately \(2\,\mathrm{s}\) after the flow reaches steady state. Setup and propagation can add time for a finite transfer.</p>
''') + quiz(r'A \(12{,}000\)-bit packet on a \(2\,\mathrm{Mbit/s}\) link needs how much transmission time?', [r'\(6\,\mathrm{ms}\)', r'\(6\,\mathrm{s}\)', r'\(24\,\mathrm{ms}\)'], 0, r'\(12{,}000/2{,}000{,}000\,\mathrm{s}=0.006\,\mathrm{s}=6\,\mathrm{ms}\).') + quiz('Four equal packets arrive together at an idle link. What is their average queueing delay?', [r'\(1.5L/R\)', r'\(2.5L/R\)', r'\(4L/R\)'], 0, r'The waits are \(0\), \(L/R\), \(2L/R\) and \(3L/R\), whose mean is \(1.5L/R\).')

    layers = '''
<p>Layering divides a complex system into services. Each layer offers a service to the layer above, implements its own protocol with its peer, and uses the service below. An interface describes how adjacent layers interact; a protocol describes communication between peer entities.</p>
<div class="flow" role="img" aria-label="Five Internet layers from application to physical">Application → Transport → Network → Link → Physical</div>
<p><strong>Application</strong> supports network applications; <strong>transport</strong> provides process-to-process communication; <strong>network</strong> moves datagrams between hosts; <strong>link</strong> moves frames between adjacent network nodes; <strong>physical</strong> carries bits on the medium. These introductory functions are examinable; the detailed network- and link-layer chapters lie beyond the stated cutoff.</p>
<h3>Encapsulation and decapsulation</h3><p>The sender passes an application message down the stack. A transport header is added to form a segment; a network header creates a datagram; link-layer framing creates a frame. The destination processes the corresponding headers as the data moves upward. On a routed path the link frame is handled hop by hop; the network datagram is forwarded toward its destination.</p>
<div class="flow" role="img" aria-label="Message encapsulated in transport segment, network datagram, and link frame">Message → [transport header | message] → [network header | segment] → [link header | datagram | link trailer]</div>
<p><strong>Additional illustration.</strong> A browser supplies an application message. The transport layer adds the information needed for its service; the network layer adds addressing information for host-to-host delivery; a link layer frames the data for the next hop. Do not confuse a process-level endpoint with an entire host or a single link.</p>
<p>The Open Systems Interconnection (OSI，开放系统互连) reference model uses seven layers and includes session and presentation layers. The course's five-layer Internet model groups these functions differently; both are conceptual models, and the numbering of one should not be silently substituted for the other.</p>
''' + quiz('Which layer provides process-to-process communication?', ['Transport', 'Physical', 'Link'], 0, 'The transport layer serves processes on hosts; the link layer connects adjacent nodes.') + quiz('What typically changes at each hop on a routed path?', ['The link-layer frame for the next link.', 'The entire application message by definition.', 'The number of application layers.'], 0, 'The link layer works hop by hop; the application message is not inherently rewritten by each router.')

    security = '''
<p>Network security asks what an adversary can do and which property a defense protects. The introductory lecture covers several distinct threats: <strong>malware</strong> runs unwanted code on a host; a <strong>denial-of-service</strong> attack consumes resources so legitimate users cannot obtain service; packet <strong>sniffing</strong> observes traffic available to the attacker; and Internet Protocol (IP，互联网协议) <strong>spoofing</strong> forges a source address.</p>
<p>A distributed denial-of-service (DDoS，分布式拒绝服务) attack can coordinate many compromised devices. A botnet is a collection of compromised devices controlled by an attacker. A claimed source address does not by itself establish the sender's identity.</p>
<p><strong>Authentication</strong> checks a claimed identity; encryption can protect confidentiality, and integrity mechanisms can detect unauthorized changes when correctly designed and applied. These properties solve different problems: hiding a message does not automatically prove who sent it.</p>
<p><strong>Additional check.</strong> If an attacker listens to unencrypted traffic, the threat illustrated is sniffing. If the attacker sends packets with a forged source address, it is spoofing. If many machines overwhelm a service, it is DDoS. The course overview introduces these ideas; do not assume that every implementation detail of later security chapters is part of the midterm.</p>
''' + quiz('What is the main purpose of authentication?', ['To verify a claimed identity.', 'To guarantee a particular link speed.', 'To reserve every link on a path.'], 0, 'Authentication concerns identity. Throughput and reservation are separate properties.')


    # Place each original source at its first directly relevant explanation.
    def place(body, ending, material):
        anchor = ending + '</p>'
        if body.count(anchor) != 1:
            raise ValueError(f'Expected one placement anchor: {ending}')
        return body.replace(anchor, anchor + material, 1)

    network = place(network, 'infrastructure that applications use to exchange data.', slide('Week 1 · Internet structure', w1, 31, show=True))
    network = place(network, 'simply connecting wires does not define the conversation.', slide('Week 1 · protocol definition', w1, 38))
    network = place(network, 'Local deployments and actual rates vary.', slide('Week 1 · access networks', w1, 45) + slide('Week 1 · cable access', w1, 49, show=True))
    network = place(network, 'radio conditions can vary with interference and obstacles.', slide('Week 1 · physical media', w1, 55))
    network = place(network, 'A content provider may operate its own network and peer at multiple locations.', slide('Week 2 · interconnected networks', w2, 17, show=True))
    network = place(network, 'choosing an entire path and handling one local hop are different questions.', slide('Week 1 · routing and forwarding', w1, 61))

    switching = place(switching, 'a finite buffer can fill and drop it.', slide('Week 1 · store-and-forward switching', w1, 64, show=True) + slide('Week 1 · packet queueing', w1, 65))
    switching = place(switching, 'Time Division Multiplexing (TDM，时分复用) assigns repeating time slots.', slide('Week 1 · circuit and packet switching', w1, 68) + slide('Week 2 · frequency and time division', w2, 5, show=True))
    switching = place(switching, 'the actual efficiency depends on the implementation.', assignment(1, 2))
    switching = place(switching, 'treating users as independent is a supplementary assumption.', slide('Week 2 · sharing example', w2, 7))

    delay = place(delay, 'Convert bytes to bits and kilometres to metres before calculation.', slide('Week 2 · four sources of delay', w2, 21, show=True) + slide('Week 2 · transmission versus propagation', w2, 22))
    delay = place(delay, 'the individual 6, 20, 16 and 4 ms values are calculated from those parameters.', assignment(1, 4))
    delay = place(delay, 'this is why the same average applies there.', assignment(1, 5))
    delay = place(delay, 'Intensity alone does not determine an exact waiting time.', slide('Week 2 · queueing and traffic intensity', w2, 26, show=True) + slide('Week 2 · packet loss', w2, 27))
    delay = place(delay, 'Setup and propagation can add time for a finite transfer.', slide('Week 2 · bottleneck throughput', w2, 32, show=True))

    layers = place(layers, 'the detailed network- and link-layer chapters lie beyond the stated cutoff.', slide('Week 2 · Internet protocol stack', w2, 40, show=True) + assignment(1, 1))
    layers = place(layers, 'the network datagram is forwarded toward its destination.', slide('Week 2 · encapsulation overview', w2, 41, show=True) + slide('Week 2 · headers through the stack', w2, 45) + slide('Week 2 · end-to-end encapsulation', w2, 46, 'Introduction 1-46'))
    layers = place(layers, 'the numbering of one should not be silently substituted for the other.', slide('Week 2 · OSI reference model', w2, 47))

    security = place(security, 'Internet Protocol (IP，互联网协议) <strong>spoofing</strong> forges a source address.', slide('Week 2 · malware', w2, 50) + slide('Week 2 · denial-of-service attack', w2, 51, show=True) + slide('Week 2 · packet sniffing', w2, 53) + slide('Week 2 · spoofed source address', w2, 54))
    security = place(security, 'hiding a message does not automatically prove who sent it.', slide('Week 2 · defenses', w2, 55))

    standards = '<p>The lecture also names Internet standards: a Request for Comments (RFC，征求意见稿) is a document in the Internet standards and protocol-documentation series, and the Internet Engineering Task Force (IETF，互联网工程任务组) develops Internet technical standards. For this overview, recognize the names and their role in interoperable protocols.</p>' + slide('Week 1 · protocols and Internet standards', w1, 33)
    network = network.replace('<h3>Access networks and physical media</h3>', standards + '<h3>Access networks and physical media</h3>', 1)
    layering_tradeoffs = '<p>Week 2 PDF page 39 explains the tradeoff: explicit layers provide a shared structure and make maintenance easier when implementations change while preserving a service interface. A layer can duplicate work done below it, and a function may need information hidden in another layer. These are reasons to understand the service boundary, as well as memorize the stack.</p>' + slide('Week 2 · layering benefits and drawbacks', w2, 39)
    layers = layers.replace('<h3>Encapsulation and decapsulation</h3>', layering_tradeoffs + '<h3>Encapsulation and decapsulation</h3>', 1)
    malware = '<p>In the lecture’s simplified distinction, a <strong>virus</strong> spreads through an object that the user receives and executes, while a <strong>worm</strong> can replicate without that user interaction. <strong>Spyware</strong> can record keystrokes or browsing and send information to a collection site; compromised hosts can become members of a botnet.</p>'
    security = security.replace('<p>A distributed denial-of-service', malware + '<p>A distributed denial-of-service', 1)
    defenses = '<p>The same introductory defense slide includes access restrictions, such as a Virtual Private Network (VPN，虚拟专用网络), and <strong>firewalls</strong>, which can filter traffic according to permitted senders, receivers and applications and help detect or react to denial of service. Learn which property each measure addresses; the detailed security chapter remains outside this review.</p>'
    security = security.replace('<p><strong>Additional check.</strong>', defenses + '<p><strong>Additional check.</strong>', 1)

    # Previously omitted lecture examples; keep their assumptions next to the equations.
    circuit_example = mathify(r'''
<h3>Worked lecture example: setup and reserved circuit rate</h3><p><strong>Week 2 PDF page 6.</strong> A circuit uses one of 24 equal time slots on a \(1.536\,\mathrm{Mbit/s}\) TDM link. A file has \(640{,}000\,\mathrm{bit}\), and end-to-end circuit setup takes \(500\,\mathrm{ms}\). The slide's model counts setup and transmission at the circuit's long-run rate:</p>
<div class="formula">\[R_{\mathrm{circuit}}=\frac{1.536\times10^6}{24}=64{,}000\,\mathrm{bit/s}\]\[T=0.5+\frac{640{,}000}{64{,}000}=10.5\,\mathrm{s}\]</div><p>Use the reserved circuit rate, rather than the full physical link rate. Any additional propagation or processing term must be specified before it can be added; the slide does not include one in this result.</p>
''') + slide('Week 2 · circuit switching delay example', w2, 6, show=True)
    statistical_example = mathify(r'''
<h3>Statistical sharing: what the probability means</h3><p><strong>Lecture data, supplementary probability model.</strong> Week 2 PDF page 7 gives a \(1\,\mathrm{Mbit/s}\) link, users requiring \(100\,\mathrm{kbit/s}\) while active, and each user active 10% of the time. Circuit switching reserves enough capacity for \(10\) such users. With 35 independent users, each active with probability \(0.1\), let \(X\) be the simultaneous active-user count:</p>
<div class="formula">\[X\sim\operatorname{Binomial}(35,0.1),\qquad \Pr(X>10)=\sum_{k=11}^{35}\binom{35}{k}(0.1)^k(0.9)^{35-k}\approx0.0004243\]</div><p>The slide states “less than 0.0004.” The independent-user model instead gives approximately 0.0004243, which rounds to 0.0004 at four decimal places; the strict inequality differs. Independence is an explicit supplementary assumption here. The binomial calculation explains the lecture result; the exam notice does not establish an additional requirement to derive this probability model. This example explains why packet switching can accommodate many bursty users while accepting a small chance of overload; it does not promise zero delay or loss.</p>
''')
    switching = switching.replace('<div class="flow"', circuit_example + statistical_example + '<div class="flow"', 1)

    path_example = mathify(r'''
<h3>Count actual links and processing points</h3><p><strong>Assignment 1 Q4(i), full calculation.</strong> The original parameters give \(L=1500\times8=12{,}000\,\mathrm{bit}\), three links of \(2\times10^6\,\mathrm{bit/s}\), propagation speed \(2.5\times10^8\,\mathrm{m/s}\), link lengths \(5000\), \(4000\) and \(1000\,\mathrm{km}\), and two switches each taking \(3\,\mathrm{ms}\). With store-and-forward and no queueing:</p>
<div class="formula">\[d_{\mathrm{end-end}}=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\mathrm{proc}}\]\[\frac{L}{R_i}=\frac{12{,}000}{2\times10^6}\,\mathrm{s}=6\,\mathrm{ms}\]\[\left(\frac{d_1}{s_1},\frac{d_2}{s_2},\frac{d_3}{s_3}\right)=(20,16,4)\,\mathrm{ms}\]\[d_{\mathrm{end-end}}=3(6)+(20+16+4)+2(3)=64\,\mathrm{ms}\]</div>
<p>Week 2 PDF page 28 uses the homogeneous nodal shorthand \(d_{\mathrm{end-end}}=N(d_{\mathrm{proc}}+d_{\mathrm{trans}}+d_{\mathrm{prop}})\) under its uniform-delay convention and negligible queueing. For a question that specifies individual links and switches, sum the actual contributions as above. In Q4, three link transmissions and two switch-processing delays are counted.</p>
''') + slide('Week 2 · end-to-end delay convention', w2, 28)
    delay = delay.replace('<h3>Queues, loss and throughput</h3>', path_example + '<h3>Queues, loss and throughput</h3>', 1)

    sharing = '<h3>Throughput with a shared bottleneck</h3><p>Week 2 PDF page 33 explicitly assumes ten connections fairly share a backbone of rate ' + tex(r'R') + '. If the server and client access limits are ' + tex(r'R_s') + ' and ' + tex(r'R_c') + ', respectively, the per-connection throughput in this model is:</p><div class="formula">' + tex(r'\operatorname{throughput}=\min\left\{R_s,R_c,\frac{R}{10}\right\}', display=True) + '</div><p>The equal share is an assumption of this example. A bottleneck can be a shared core link or either access link; use the minimum of the available rates. The same rule with one flow reduces to the slowest available link on the path.</p>' + slide('Week 2 · shared-link throughput', w2, 33, show=True)
    delay = delay.replace('<p><strong>Additional example.</strong> A path has links', sharing + '<p><strong>Additional example.</strong> A path has links', 1)
    measurement = '<h3>Read a traceroute measurement</h3><p>Week 2 PDF pages 29–30 show traceroute measuring the interval from a source probe to a reply from a selected hop, with three probes per hop. This is a round-trip time (RTT，往返时间), measured from the source to that hop and back, rather than the one-way delay of only the last link.</p><p><strong>Supplementary interpretation.</strong> Successive hop measurements are separate observations: load, reply handling and return paths may vary, so a later hop can report a smaller RTT. Do not add all displayed hop RTTs to obtain the end-to-end RTT. An asterisk indicates no reply before the measurement deadline; the lecture notes that a probe may be lost or a router may not reply. It does not by itself prove that the router forwards no traffic.</p>' + slide('Week 2 · traceroute measurement', w2, 29) + slide('Week 2 · traceroute example', w2, 30, show=True)
    delay = delay.replace('<h3>Store-and-forward and pipelining</h3>', measurement + '<h3>Store-and-forward and pipelining</h3>', 1)

    return [
        ('network', '01', 'A network of networks', network),
        ('switching', '02', 'Switching and sharing', switching),
        ('delay', '03', 'Delay, queues and throughput', delay),
        ('layers', '04', 'Layers and encapsulation', layers),
        ('security', '05', 'Security overview', security),
    ]
