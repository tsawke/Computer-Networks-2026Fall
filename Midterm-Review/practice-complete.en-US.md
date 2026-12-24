# Complete Practice

Coverage ends at section 3.4, Principles of Reliable Data Transfer. Questions and solutions are separated below; original question images preserve the assignment wording. Additional conditions are stated explicitly.

## Questions

### Assignment 1 Q1 — The five Internet layers

Topics: Layer responsibilities; services and encapsulation

Source: Assignment 1 Q1, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework1-q1.png).

Use the course's five-layer Internet model. The seven-layer reference model is a different model.

Name the five layers of the Internet protocol stack and state the principal responsibility of each layer.

Lecture sources: [Week 2 · Internet protocol stack, PDF 40](../lecs/Week2-Introduction%203.pdf#page=40); [Week 2 · encapsulation, PDF 41](../lecs/Week2-Introduction%203.pdf#page=41)

### Assignment 1 Q2 — Switching, multiplexing and peer roles

Topics: Circuit versus packet switching; TDM/FDM; peer-to-peer architecture

Source: Assignment 1 Q2, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework1-q2.png).

The circuit comparison uses the ideal reserved-resource model. No modulation, guard-band widths or slot overhead are specified, so no numerical efficiency comparison can be derived.

**(i)** What advantage does a circuit-switched network have over a packet-switched network? What advantages does Time Division Multiplexing (TDM) have over Frequency Division Multiplexing (FDM) in a circuit-switched network?

**(ii)** For a peer-to-peer (P2P) file-sharing application, do you agree that there is no notion of client and server sides in a communication session? Explain.

Lecture sources: [Week 1 · circuit switching, PDF 68](../lecs/Week1-Introduction.pdf#page=68); [Week 2 · FDM and TDM, PDF 5](../lecs/Week2-Introduction%203.pdf#page=5); [Week 3 · client–server architecture, PDF 24](../lecs/Week3-Application%281%29.pdf#page=24); [Week 3 · peer-to-peer architecture, PDF 25](../lecs/Week3-Application%281%29.pdf#page=25)

### Assignment 1 Q3 — Four classes of transport service

Topics: Reliability; throughput; timing; security

Source: Assignment 1 Q3, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework1-q3.png).

Interpret “provides” as a service supplied by TCP or UDP itself in the lecture model. Congestion control and flow control do not create a throughput or timing guarantee.

List the four broad classes of service a transport protocol can provide. For each class, state whether User Datagram Protocol (UDP), Transmission Control Protocol (TCP), or both provide that service.

Lecture sources: [Week 3 · transport-service requirements, PDF 32](../lecs/Week3-Application%281%29.pdf#page=32); [Week 3 · timing and security requirements, PDF 33](../lecs/Week3-Application%281%29.pdf#page=33); [Week 3 · Internet transport services, PDF 35](../lecs/Week3-Application%281%29.pdf#page=35)

### Assignment 1 Q4 — End-to-end delay and packet pipelining

Topics: Transmission, propagation and processing; unit conversion; pipelining

Source: Assignment 1 Q4, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework1-q4.png).

The solution explicitly adopts the course's store-and-forward model. Part (i) ignores queueing as stated. Part (ii) is the transmission-only generalization of the referenced formula: equal-length packets, equal positive link rates, back-to-back sending, no competing traffic, and no propagation, processing or queueing terms; $N,P$ are positive integers.

**(i)** A packet of length $L$ starts at host A and travels over three links, connected by two packet switches, to a destination host. For link $i\in\{1,2,3\}$, let $d_i$, $s_i$ and $R_i$ be its length, propagation speed and transmission rate. Each switch adds processing delay $d_{\mathrm{proc}}$. With no queueing, give the end-to-end delay in these variables.

Then calculate it for a $1500$-byte packet, $s_i=2.5\times10^8\,\mathrm{m/s}$, $R_i=2\,\mathrm{Mbit/s}$, switch processing delay $3\,\mathrm{ms}$ each, and link lengths $5000$, $4000$ and $1000\,\mathrm{km}$, respectively.

**(ii)** Generalize the referenced one-packet transmission-delay formula to $P$ packets of $L$ bits sent back-to-back over $N$ links, each of rate $R$.

Lecture sources: [Week 1 · store-and-forward, PDF 64](../lecs/Week1-Introduction.pdf#page=64); [Week 2 · four delay sources, PDF 21](../lecs/Week2-Introduction%203.pdf#page=21); [Week 2 · transmission and propagation, PDF 22](../lecs/Week2-Introduction%203.pdf#page=22); [Week 2 · end-to-end delay, PDF 28](../lecs/Week2-Introduction%203.pdf#page=28)

### Assignment 1 Q5 — Mean queueing delay for a batch

Topics: Waiting time; arithmetic series; periodic batches

Source: Assignment 1 Q5, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework1-q5.png).

Assume all packets are accepted and sent in a fixed service order, with no other traffic or additional service overhead. The link starts empty; in (b) batches repeat at exactly the specified interval. $L,R>0$ and $N$ is a positive integer.

**(a)** Suppose $N$ packets arrive simultaneously at a link where no packet is being transmitted or queued. Each packet has length $L$, and the link rate is $R$. What is the average queueing delay for these packets?

**(b)** Now suppose $N$ such packets arrive at the link every $LN/R$ seconds. What is the average queueing delay of a packet?

Lecture sources: [Week 2 · queueing and traffic intensity, PDF 25](../lecs/Week2-Introduction%203.pdf#page=25); [Week 2 · queueing delay, PDF 26](../lecs/Week2-Introduction%203.pdf#page=26)

### Assignment 1 Q6 — HTTP request and cookies

Topics: HTTP message interpretation · Persistent connections · Client and server addressing · Cookie state

Source: Assignment 1 Q6, PDF physical page 2; [original question image](../Assignments/assets/cs305-homework1-q6.png).

The full request is transcribed using the original CRLF markers. The assignment’s literal `Accept:ext/xml` and `Accept-Encoding: zip, deflate` are retained without silent correction. These literal values do not change the five requested field interpretations.

**(i)** The following Hypertext Transfer Protocol (HTTP) GET request was captured by Wireshark as American Standard Code for Information Interchange (ASCII) characters. The markers `<cr><lf>` represent Carriage Return and Line Feed (CRLF). Visual wrapping in the assignment has been joined; the display below starts a new line at each explicit CRLF boundary and retains the field contents.

```text
GET /cs453/index.html HTTP/1.1<cr><lf>
Host: gaia.cs.umass.edu<cr><lf>
User-Agent: Mozilla/5.0 (Windows;U; Windows NT 5.1; en-US; rv:1.7.2) Gecko/20040804 Netscape/7.2 (ax) <cr><lf>
Accept:ext/xml, application/xml, application/xhtml+xml, text/html;q=0.9, text/plain;q=0.8, image/png,*/*;q=0.5<cr><lf>
Accept-Language: en-us, en;q=0.5<cr><lf>
Accept-Encoding: zip, deflate<cr><lf>
Accept-Charset: ISO-8859-1, utf-8;q=0.7,*;q=0.7<cr><lf>
Keep-Alive: 300<cr><lf>
Connection:keep-alive<cr><lf>
<cr><lf>
```

Answer the following questions and identify where in the message each answer is found.

1. What is the Uniform Resource Locator (URL) of the document requested by the browser?
2. Which HTTP version does the request use?
3. Does the browser request a non-persistent or a persistent connection?
4. What is the Internet Protocol (IP) address of the host running the browser? Explain if it cannot be determined.
5. Which type of browser initiates this message, and why is browser-type information useful in an HTTP request?

**(ii)** An e-commerce site wants to keep a purchase record for each customer. Describe how it can do so using cookies.

Lecture sources: [HTTP request and response, PDF 55](../lecs/Week3-Application%281%29.pdf#page=55); [HTTP message format, PDF 56](../lecs/Week3-Application%281%29.pdf#page=56); [Cookies and state, PDF 66](../lecs/Week3-Application%281%29.pdf#page=66)

### Assignment 1 Q7 — Cache and average response time

Topics: Web caching · Access-link load · Weighted average · Units

Source: Assignment 1 Q7, PDF physical page 2; [original question image](../Assignments/assets/cs305-homework1-q7.png).

Use Q7’s stated numerical conditions. The accompanying textbook and lecture examples use different values and do not override this prompt; use the link rate from the figure. Under the requested delay model, neglect LAN delay, very small request messages and cache-hit response delay. If hit delay is not negligible, retain $T_{\mathrm{hit}}$ in the weighted mean. The corresponding $\Delta\beta<1$ is required. Do not round intermediate values prematurely.

An institutional network is connected to the Internet through the $15\ \mathrm{Mbit/s}$ access link in Figure 2.12. The institution has a high-speed Local Area Network (LAN), labeled $100\ \mathrm{Mbit/s}$ in the figure. Browsers request objects from origin servers. The mean object size, request rate and mean Internet delay are:

$$
L=850{,}000\ \mathrm{bit},\quad\beta=16\ \mathrm{s}^{-1},\quad R=15\times10^6\ \mathrm{bit/s},\quad d_I=3\ \mathrm{s}
$$

Model total average response time as average access delay plus average Internet delay. The question supplies the following access-delay model; $\Delta=L/R$ is the mean time to send one object over the access link, and $\beta$ is the object arrival rate at that link:

$$
d_{\mathrm{access}}=\frac{\Delta}{1-\Delta\beta},\qquad\Delta=\frac{L}{R}
$$

1. Find the total average response time without a cache.
2. A cache is installed in the institutional LAN, with miss probability $0.4$. Find total average response time over all requests.

Lecture sources: [Web caching, PDF 3](../lecs/Week4-Application%281%29.pdf#page=3); [Lecture caching example, PDF 5](../lecs/Week4-Application%281%29.pdf#page=5); [Cache response-time mixture, PDF 8](../lecs/Week4-Application%281%29.pdf#page=8)

### Assignment 1 Q8 — DNS and HTTP timing

Topics: Successive DNS queries · Non-persistent HTTP · Parallel connections · Persistence and pipelining

Source: Assignment 1 Q8, PDF physical page 3; [original question image](../Assignments/assets/cs305-homework1-q8.png).

Keep the successive DNS visits, common object server and zero transmission-time conditions. Use the course simplification of no additional processing or queueing delay. Fetch the base HTML before its embedded objects, with one DNS resolution. Pipelining in the persistent case is an explicit assumption rather than an unstated prompt condition.

**(i)** You click a web link in a browser. Its IP address is not cached locally, so a Domain Name System (DNS) lookup is needed. The lookup successively visits $n$ DNS servers with Round-Trip Times (RTTs):

$$
\mathrm{RTT}_1,\ldots,\mathrm{RTT}_n
$$

Let $\mathrm{RTT}_0$ denote the round-trip time between the local host and the Web server. The page contains exactly one small Hypertext Markup Language (HTML) object. Assuming zero object transmission time, how long elapses from the click until that object arrives?

**(ii)** Under the conditions in (i), the base HTML file references eight very small objects on the same server. Neglect transmission times and find the elapsed time for:

1. Non-persistent HTTP with no parallel Transmission Control Protocol (TCP) connections.
2. Non-persistent HTTP with the browser configured for five parallel TCP connections.
3. Persistent HTTP.

Lecture sources: [Non-persistent response time, PDF 52](../lecs/Week3-Application%281%29.pdf#page=52); [Persistent HTTP, PDF 53](../lecs/Week3-Application%281%29.pdf#page=53); [Iterative DNS lookup, PDF 16](../lecs/Week5-Application.pdf#page=16)

### Assignment 1 Q9 — Distribution bounds and attainability

Topics: Client-server distribution · Capacity lower bounds · Constructive schedules · Optimality proof

Source: Assignment 1 Q9, PDF physical page 3; [original question image](../Assignments/assets/cs305-homework1-q9.png).

The stated fluid model neglects packetization and protocol overhead and allows continuous rate allocation. Use positive $F,u_s,d_{\min}$ and positive integer $N$, with no further path bottleneck beyond the specified upload/download capacities. File size in bits and rates in bit/s yield time in seconds.

Distribute a file of $F$ bits to $N$ peers using a client-server architecture. Assume a fluid model: the server can transmit simultaneously to multiple peers at different rates, provided their sum does not exceed its upload capacity $u_s$. Let $d_{\min}$ denote the smallest peer download capacity.

1. If $u_s/N\le d_{\min}$, specify a scheme with distribution time $NF/u_s$.
2. If $u_s/N\ge d_{\min}$, specify a scheme with distribution time $F/d_{\min}$.
3. Conclude that the minimum distribution time is generally $\max\{NF/u_s,F/d_{\min}\}$.

Lecture sources: [Client-server versus peer-to-peer distribution, PDF 33](../lecs/Week5-Application.pdf#page=33); [Client-server distribution bounds, PDF 34](../lecs/Week5-Application.pdf#page=34)

### Assignment 2 Q1 — Checksum calculation and error detection

Topics: One's-complement addition and end-around carry · Receiver checksum verification · One-bit and two-bit errors

Source: Assignment 2 Q1, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework2-q1.png).

Use 8-bit one's-complement addition as specified: a carry out of the most significant bit is added back at the least significant bit. A one-bit or two-bit error means bit flips in the fixed-length received words or checksum. Actual TCP/UDP checksums use 16-bit words; this exercise explicitly uses eight.

Restated from Assignment 2 Q1, with its questions grouped into study steps. User Datagram Protocol (UDP) and Transmission Control Protocol (TCP) use one's-complement checksums. Use the original question's 8-bit words: `01010011`, `01100110`, `01110100`.

1. Compute the one's complement of their sum using end-around carry. Show all work.
2. Why complement the sum rather than use the sum directly?
3. How does the receiver detect errors with this scheme?
4. Can a one-bit error go undetected? Explain.
5. Can a two-bit error go undetected? If so, construct a specific example.

Lecture sources: [UDP checksum construction, PDF 63](../lecs/Week6-Transport.pdf#page=63); [Internet checksum example, PDF 64](../lecs/Week6-Transport.pdf#page=64); [Receiver verification, PDF 65](../lecs/Week6-Transport.pdf#page=65); [Undetected error example, PDF 66](../lecs/Week6-Transport.pdf#page=66)

### Assignment 2 Q2 — GBN and SR loss recovery

Topics: Cumulative versus individual ACKs · Out-of-order buffering and in-order delivery · Timeout retransmission and packet counts · In-scope and out-of-scope subquestions

Source: Assignment 2 Q2, PDF physical page 1; [original question image](../Assignments/assets/cs305-homework2-q2.png).

**Additional conditions for this adapted trace:** both sender windows allow all five initial sends; the SR receive window covers packets 3–5 while packet 2 is missing (for example, both SR windows are at least five); initial packet 2 is the only lost message; all other data, retransmissions and ACKs arrive without reordering; ACKs for earlier packets, especially ACK 1, reach A before timeout; required ACKs are generated immediately under the course rules; sequence numbers do not wrap during the trace. GBN discards out-of-order packets and ACK $k$ cumulatively acknowledges through packet $k$. SR buffers valid out-of-order packets within its receive window and acknowledges each individually.

Restated from the in-scope Go-Back-N (GBN) and Selective Repeat (SR) portions of Assignment 2 Q2(a). Host A sends five data packets to host B; the second packet is lost, and all five packets are eventually received correctly by B. The original question specifies a sufficiently long timeout for five initial packets and their acknowledgments (ACKs) to reach the corresponding endpoints if not lost.

For GBN and SR separately:

1. How many data packets does A send in total? List all sequence numbers in sending order.
2. How many ACKs does B send in total? List all acknowledgment numbers in sending order.
3. Explain receipt of packets 3, 4 and 5, followed by timeout recovery and delivery.

Scope boundary: the TCP portion of original part (a), and the three-protocol fastest-completion comparison in part (b), require detailed TCP mechanisms beyond the section 3.4 cutoff. They are outside this exercise.

Lecture sources: [Pipelined protocol mechanisms, PDF 37](../lecs/Week7-Transport%281%29.pdf#page=37); [GBN cumulative ACK convention, PDF 39](../lecs/Week7-Transport%281%29.pdf#page=39); [GBN loss trace, PDF 42](../lecs/Week7-Transport%281%29.pdf#page=42); [SR reception and timers, PDF 46](../lecs/Week7-Transport%281%29.pdf#page=46); [SR loss trace, PDF 47](../lecs/Week7-Transport%281%29.pdf#page=47); [GBN and SR comparison, PDF 49](../lecs/Week7-Transport%281%29.pdf#page=49)

## Additional concept checks

These checks come from the chapter review pages and supplement the assignment questions. Answers follow the assignment solutions.

### Check 1 — Introduction

Which statement describes forwarding?

A. A router selects an outgoing interface for an arriving packet.

B. A host changes the propagation speed of a fiber.

C. A network protocol is a physical cable.

[Review explanation](interactive/introduction.html)

### Check 2 — Introduction

A packet reaches a store-and-forward switch. When may the switch begin transmitting that packet on the next link?

A. After it has received the complete packet, if the output is available.

B. As soon as the first bit arrives.

C. Only after all packets in the entire message arrive.

[Review explanation](interactive/introduction.html)

### Check 3 — Introduction

For four equal TDM slots on a $12\,\mathrm{Mbit/s}$ link, what is each circuit’s long-run average share, ignoring overhead?

A. $3\,\mathrm{Mbit/s}$

B. $12\,\mathrm{Mbit/s}$ continuously

C. $48\,\mathrm{Mbit/s}$

[Review explanation](interactive/introduction.html)

### Check 4 — Introduction

A $12{,}000$-bit packet on a $2\,\mathrm{Mbit/s}$ link needs how much transmission time?

A. $6\,\mathrm{ms}$

B. $6\,\mathrm{s}$

C. $24\,\mathrm{ms}$

[Review explanation](interactive/introduction.html)

### Check 5 — Introduction

Four equal packets arrive together at an idle link. What is their average queueing delay?

A. $1.5L/R$

B. $2.5L/R$

C. $4L/R$

[Review explanation](interactive/introduction.html)

### Check 6 — Introduction

Which layer provides process-to-process communication?

A. Transport

B. Physical

C. Link

[Review explanation](interactive/introduction.html)

### Check 7 — Introduction

What typically changes at each hop on a routed path?

A. The link-layer frame for the next link.

B. The entire application message by definition.

C. The number of application layers.

[Review explanation](interactive/introduction.html)

### Check 8 — Introduction

What is the main purpose of authentication?

A. To verify a claimed identity.

B. To guarantee a particular link speed.

C. To reserve every link on a path.

[Review explanation](interactive/introduction.html)

### Check 9 — Application layer

Which identifies a receiving process or socket at a host?

A. A transport port together with the relevant addressing context

B. The cable length alone

C. The page title

[Review explanation](interactive/application.html)

### Check 10 — Application layer

What is the Host field in the supplied HTTP request?

A. The requested server host

B. The client IP address

C. The transport sequence number

[Review explanation](interactive/application.html)

### Check 11 — Application layer

How long is a single small object after DNS, with a new TCP connection?

A. $2\,\mathrm{RTT}_0$

B. $\mathrm{RTT}_0$

C. $3\,\mathrm{RTT}_0$

[Review explanation](interactive/application.html)

### Check 12 — Application layer

What arrival rate crosses the access link if $h=0.6$ of $\beta=16\ \mathrm{s}^{-1}$ requests hit the cache?

A. $6.4\ \mathrm{s}^{-1}$

B. $9.6\ \mathrm{s}^{-1}$

C. $16\ \mathrm{s}^{-1}$

[Review explanation](interactive/application.html)

### Check 13 — Application layer

Which protocol is used for server-to-server mail transfer in the lecture model?

A. SMTP

B. HTTP Host

C. UDP checksum

[Review explanation](interactive/application.html)

### Check 14 — Application layer

Who follows referrals in an iterative query?

A. The querying resolver

B. The authoritative server on behalf of every client

C. The HTTP server

[Review explanation](interactive/application.html)

### Check 15 — Application layer

Why does the P2P distribution model contain $F/u_s$?

A. The server must inject at least one complete copy

B. The server must upload $N$ complete copies alone

C. Every peer has unlimited download rate

[Review explanation](interactive/application.html)

### Check 16 — Application layer

Which strategy places many CDN servers inside access networks?

A. Enter deep

B. Bring home

C. Stop-and-wait

[Review explanation](interactive/application.html)

### Check 17 — Application layer

Which server socket handles an accepted TCP connection in the lecture example?

A. The connection socket returned by accept

B. The listening socket alone for every connection

C. A DNS record

[Review explanation](interactive/application.html)

### Check 18 — Transport layer

Which fields distinguish TCP connections in the section 3.2 lecture model?

A. Source IP, source port, destination IP, destination port

B. Destination port alone

C. Packet length alone

[Review explanation](interactive/transport.html)

### Check 19 — Transport layer

Can a checksum detect every possible two-bit error?

A. Yes

B. No

[Review explanation](interactive/transport.html)

### Check 20 — Transport layer

Which additional mechanism addresses packet loss in rdt3.0?

A. A timer and retransmission

B. Removing sequence numbers

C. Sending negative acknowledgments only

[Review explanation](interactive/transport.html)

### Check 21 — Transport layer

In rdt2.2, what can a duplicate ACK for the previous packet indicate to the sender?

A. Retransmit the current packet

B. Deliver data a second time

C. Remove all sequence numbers

[Review explanation](interactive/transport.html)

### Check 22 — Transport layer

Packet 0 was delivered but ACK 0 was lost. What does the receiver do when packet 0 is retransmitted?

A. Deliver the data again

B. Discard the duplicate and send ACK 0 again

C. Treat packet 0 as packet 1

[Review explanation](interactive/transport.html)

### Check 23 — Transport layer

Why can pipelining improve utilization on a long-delay path?

A. Several unacknowledged packets can be in flight

B. Packets no longer require acknowledgments

C. Propagation delay disappears

[Review explanation](interactive/transport.html)

### Check 24 — Transport layer

With an SR sequence-number space of 8 and equal sender/receiver windows, what is the largest safe window in the course model?

A. 4

B. 7

C. 8

[Review explanation](interactive/transport.html)

### Check 25 — Transport layer

In this trace with packet 2 lost, how many data transmissions does SR make?

A. 5

B. 6

C. 9

[Review explanation](interactive/transport.html)

### Check 26 — Transport layer

For SR with eight sequence numbers and equal sender and receiver windows, what is the largest safe window in the course model?

A. 4

B. 7

C. 8

[Review explanation](interactive/transport.html)

## Solutions

### Assignment 1 Q1

List the layers from the application down to the physical medium:

| Layer | Principal responsibility |
| --- | --- |

| Application | Support network applications and their application-level messages and protocols. |

| Transport | Provide communication between application processes. The selected transport protocol determines which additional services are supplied. |

| Network | Deliver datagrams from a source host to a destination host, using addressing, routing and forwarding. |

| Link | Transfer frames between adjacent nodes over an individual link. |

| Physical | Carry bits as signals over the physical medium. |

**Explanation.** Distinguish process-to-process transport, host-to-host network delivery and one-hop link delivery. Naming the introductory responsibilities of the network and link layers does not add their later detailed chapters to the midterm scope.

### Assignment 1 Q2

1. **Reserved resources:** after a circuit is established, the connection has a reserved share of resources along its path, giving a predictable transmission rate. In the ideal course model, competing packet traffic does not queue for that reserved share. Packet switching instead allocates capacity on demand, so queueing delay can vary with load. Circuit establishment itself has a setup cost, and idle reserved capacity can be wasted.
2. **Time versus frequency:** FDM allocates distinct frequency bands; TDM allocates repeating time slots. During its own slot a circuit can use the full link rate, while its long-run average rate is only its time share. TDM can avoid frequency guard bands between circuits and is convenient for digital multiplexing. This is an engineering explanation of the comparison; actual efficiency also depends on synchronization, framing and implementation overhead.
3. **Roles still exist:** disagree with the statement in (ii). In a particular exchange, the peer requesting a file or chunk is the client, and the peer supplying it is the server. One peer can play both roles in different simultaneous exchanges. A P2P architecture removes the requirement that every exchange use a single dedicated central server; it does not remove request and response roles.

**Explanation of the rate distinction.** If a link has rate $R$ and each circuit gets one of $m$ equal slots, ignoring overhead, the long-run rate per circuit is $R/m$, while the instantaneous rate during its assigned slot is $R$.

### Assignment 1 Q3

| Service class | TCP | UDP |
| --- | --- | --- |

| Reliable data transfer | Reliable, ordered byte delivery while the connection succeeds; connection failure may be reported to the application. | No built-in guarantee of delivery, ordering or duplicate suppression. |

| Throughput guarantee | No minimum throughput guarantee. | No minimum throughput guarantee. |

| Timing guarantee | No delivery deadline or maximum delay guarantee. | No delivery deadline or maximum delay guarantee. |

| Security | TCP alone supplies no encryption or endpoint authentication. | UDP alone supplies no encryption or endpoint authentication. |

**Explanation.** These are the lecture's four application requirements: reliable transfer, throughput, timing and security. A reliable byte stream does not imply a minimum rate, a bounded delay or encrypted contents. A secure protocol used above the transport layer supplies its own security service; that does not make encryption a property of ordinary TCP or UDP.

### Assignment 1 Q4

1. **Count each physical contribution.** Under store-and-forward, the complete packet is transmitted on each of the three links. Add propagation on those three links and processing at the two switches:

$$
d_{\mathrm{end-end}}=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\mathrm{proc}}
$$

1. **Convert the units first.** Use decimal megabits per second and metres:

$$
L=1500\times8=12{,}000\,\mathrm{bit},\qquad R_i=2\times10^6\,\mathrm{bit/s}
$$

$$
(d_1,d_2,d_3)=(5\times10^6,\ 4\times10^6,\ 1\times10^6)\,\mathrm{m}
$$

1. **Calculate transmission and propagation separately.**

$$
\frac{L}{R_i}=\frac{12{,}000}{2\times10^6}\,\mathrm{s}=0.006\,\mathrm{s}=6\,\mathrm{ms}
$$

$$
\begin{aligned}\frac{d_1}{s_1}&=\frac{5\times10^6}{2.5\times10^8}\,\mathrm{s}=20\,\mathrm{ms},\\\frac{d_2}{s_2}&=\frac{4\times10^6}{2.5\times10^8}\,\mathrm{s}=16\,\mathrm{ms},\\\frac{d_3}{s_3}&=\frac{1\times10^6}{2.5\times10^8}\,\mathrm{s}=4\,\mathrm{ms}.\end{aligned}
$$

1. **Sum the three transmissions, three propagation terms and two processing terms.**

$$
d_{\mathrm{end-end}}=\bigl[3(6)+(20+16+4)+2(3)\bigr]\,\mathrm{ms}=64\,\mathrm{ms}
$$

**(ii) Explanation of the pipeline.** In the transmission-only model, the first packet finishes after $NL/R$. Once the pipeline is filled, each of the remaining $P-1$ packets completes one transmission interval $L/R$ after the preceding packet:

$$
T=\frac{NL}{R}+\frac{(P-1)L}{R}=\frac{(N+P-1)L}{R}
$$

**Checks and pitfalls.** With $P=1$, this becomes $NL/R$; with $N=1$, it becomes $PL/R$. Do not charge three processing delays when there are only two switches, or add a separate complete end-to-end delay for every packet in the pipeline. Unequal link rates or additional delays require the corresponding schedule and terms.

### Assignment 1 Q5

1. **One packet's service time.** Sending one $L$-bit packet at $R$ bits/s takes $L/R$ seconds. Queueing delay excludes this packet's own transmission.
2. **Order the batch.** The first packet can start immediately. The second waits for one packet, the third for two, and packet $k$ for $k-1$ packet transmissions:

$$
w_k=(k-1)\frac{L}{R},\qquad k=1,\ldots,N
$$

1. **Take the arithmetic mean.** The waits are $0,L/R,2L/R,\ldots,(N-1)L/R$. Sum these integer multiples:

$$
\overline{w}=\frac{1}{N}\sum_{k=1}^{N}(k-1)\frac{L}{R}=\frac{L}{NR}\frac{N(N-1)}{2}=\frac{(N-1)L}{2R}
$$

1. **For (b), check residual work at the next batch.** A full batch requires $NL/R$ seconds of link service. This equals the stated arrival interval, so each batch finishes exactly when the next batch arrives. Starting empty, no unfinished work carries from one batch into the next. Each batch therefore has the same waits as in (a).

$$
\overline{w}_{(a)}=\overline{w}_{(b)}=\frac{(N-1)L}{2R}
$$

**Explanation and boundary check.** Since $L$ is in bits and $R$ in bits/s, $L/R$ and the final answer are in seconds. For $N=1$, the queueing delay is zero. If the question asked for time through completion of a packet's own transmission, its mean would instead be $(N+1)L/(2R)$. The exactly synchronized batches in (b) explain the finite waiting time even though mean offered load equals capacity; that conclusion is not a general guarantee for arbitrary traffic at the same mean load.

### Assignment 1 Q6

**(i) Locate each answer in the fields**

1. **URL:** `http://gaia.cs.umass.edu/cs453/index.html`. The request line supplies `/cs453/index.html` and `Host` supplies `gaia.cs.umass.edu`; combine them under the ordinary HTTP model used in the question.
2. **Version:** HTTP/1.1, from `HTTP/1.1` at the end of the request line.
3. **Connection:** a persistent connection is requested by `Connection:keep-alive`. This states the requester’s intent to reuse the connection; it does not guarantee server acceptance.
4. **Client IP:** it is absent from the supplied HTTP text. `Host` identifies the server. Obtain the client address from appropriate network-layer information such as the source address of the corresponding IP packet.
5. **Browser:** `User-Agent` reports Netscape/7.2 on Windows NT 5.1, with `Mozilla/5.0` as a compatibility identifier. The server can use client-software information to select a compatible representation. It is a client-supplied description rather than authentication.

**(ii) Connect a cookie to a server-side record**

1. On the first visit, create a customer identifier and an associated database record. Send the identifier in the response’s `Set-Cookie` header.
2. The browser stores the cookie and includes the identifier in the `Cookie` header of later matching requests.
3. Use the identifier to find and update the customer’s purchase record on the server. Later requests recover the same history. The cookie can contain only the identifier; the purchase details remain in the server database.

### Assignment 1 Q7

**(a) Without a cache**

1. Compute the average object transmission time:

$$
\Delta=\frac{850{,}000}{15{,}000{,}000}\ \mathrm{s}=\frac{17}{300}\ \mathrm{s}\approx0.0566667\ \mathrm{s}
$$

2. All requests traverse the access link. Check the model’s condition and compute access delay:

$$
\rho=\Delta\beta\approx0.9066667<1,\qquad d_{\mathrm{access}}=\frac{\Delta}{1-\rho}=\frac{17}{28}\ \mathrm{s}\approx0.6071429\ \mathrm{s}
$$

3. Add Internet delay:

$$
T_{\mathrm{no\ cache}}=d_I+d_{\mathrm{access}}\approx3.6071429\ \mathrm{s}
$$

**(b) With a cache**

1. Only misses cross the access link, changing its arrival rate:

$$
\beta_{\mathrm{miss}}=0.4\beta=6.4\ \mathrm{s}^{-1},\quad\rho_{\mathrm{miss}}=\Delta\beta_{\mathrm{miss}}\approx0.3626667<1
$$

2. Apply the same given model with the miss arrival rate, rather than all requests:

$$
d_{\mathrm{access,miss}}=\frac{\Delta}{1-\Delta\beta_{\mathrm{miss}}}=\frac{85}{956}\ \mathrm{s}\approx0.0889121\ \mathrm{s}
$$

3. Each miss still incurs Internet delay:

$$
T_{\mathrm{miss}}=d_I+d_{\mathrm{access,miss}}\approx3.0889121\ \mathrm{s}
$$

4. Average hits and misses over all requests, taking negligible hit delay:

$$
\overline T=0.6T_{\mathrm{hit}}+0.4T_{\mathrm{miss}}\approx0.6(0)+0.4(3.0889121)\ \mathrm{s}\approx1.2355649\ \mathrm{s}
$$

The answers are approximately $3.607\ \mathrm{s}$ without cache and $1.236\ \mathrm{s}$ with cache. The latter is the all-request average, not a miss response time.

### Assignment 1 Q8

**(i) DNS and the base object**

1. DNS visits are successive, so add their round-trip times:

$$
D=\sum_{i=1}^{n}\mathrm{RTT}_i
$$

2. The course model needs one server RTT for TCP establishment and one for the HTTP request and response:

$$
T_{(i)}=D+\mathrm{RTT}_0+\mathrm{RTT}_0=D+2\mathrm{RTT}_0
$$

**(ii)(a) Serial non-persistent connections**

There are nine objects: the base plus eight embedded objects. Each uses a new connection and two server RTTs, successively. DNS is counted once.

$$
T_{(ii)(a)}=D+2(1+8)\mathrm{RTT}_0=D+18\mathrm{RTT}_0
$$

**(ii)(b) Five parallel non-persistent connections**

Obtain the base HTML first to discover its references. The base costs two RTTs. The eight embedded objects need two batches of at most five objects, each costing two RTTs for new connections and requests.

$$
\left\lceil\frac{8}{5}\right\rceil=2,\qquad T_{(ii)(b)}=D+2\mathrm{RTT}_0+2(2\mathrm{RTT}_0)=D+6\mathrm{RTT}_0
$$

**(ii)(c) Persistent connection: specify scheduling**

1. Under the minimum-time model on Week 3 physical PDF page 53, reuse the base-object connection and pipeline the eight referenced-object requests. Count DNS, one TCP setup, the base request/response and one batch request/response:

$$
T_{(ii)(c),\mathrm{pipelined}}=D+\mathrm{RTT}_0+\mathrm{RTT}_0+\mathrm{RTT}_0=D+3\mathrm{RTT}_0
$$

2. If the connection is persistent but requests are strictly serial, waiting for each object before requesting the next, add eight further request/response RTTs:

$$
T_{(ii)(c),\mathrm{serial}}=D+\mathrm{RTT}_0+\mathrm{RTT}_0+8\mathrm{RTT}_0=D+10\mathrm{RTT}_0
$$

The original (ii)(c) does not explicitly specify pipelining. State the course-model assumption and retain the serial alternative. Connection reuse alone does not determine the schedule of the eight requests.

### Assignment 1 Q9

Write $d_i$ for peer $i$’s download limit and $r_i$ for its allocated rate. First establish two lower bounds that apply to every scheme:

1. The server is the source of all copies and must upload $NF$ bits in total, so $Tu_s\ge NF$.
2. The slowest peer must receive $F$ bits at no more than $d_{\min}$, so $Td_{\min}\ge F$.

$$
T\ge\frac{NF}{u_s},\qquad T\ge\frac{F}{d_{\min}}
$$

**(a) Server upload is limiting**

Start all copies at the same time and split server upload equally. Each rate is within every peer’s download capacity, and the aggregate equals the server limit:

$$
r_i=\frac{u_s}{N}\le d_{\min}\le d_i,\quad\sum_{i=1}^{N}r_i=u_s,\quad T_a=\frac{F}{u_s/N}=\frac{NF}{u_s}
$$

All copies complete simultaneously, attaining the server-upload lower bound.

**(b) The slowest peer is limiting**

Start all copies together and give every peer the minimum download capacity as its rate. Faster peers do not need to use their entire capacity:

$$
r_i=d_{\min}\le d_i,\quad\sum_{i=1}^{N}r_i=Nd_{\min}\le u_s,\quad T_b=\frac{F}{d_{\min}}
$$

Every peer receives a full copy by the target time, and aggregate upload is within server capacity. This feasible schedule attains the slowest-download lower bound.

**(c) Achieve the maximum of the bounds**

$$
\frac{u_s}{N}\le d_{\min}\ \Longrightarrow\ \frac{NF}{u_s}\ge\frac{F}{d_{\min}}
$$

$$
\frac{u_s}{N}\ge d_{\min}\ \Longrightarrow\ \frac{F}{d_{\min}}\ge\frac{NF}{u_s}
$$

The two conditions cover every case. In each case the corresponding schedule attains the larger lower bound, establishing the optimum:

$$
T_{\min}=\max\!\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}
$$

At equality the two constructions coincide. A lower-bound argument alone is not an optimality proof: exhibit a feasible schedule attaining it. This is client-server distribution; peers do not upload to one another.

### Assignment 2 Q1

#### 1. Add, wrap the carry, then invert

$$
\begin{aligned}\mathtt{01010011}+\mathtt{01100110}&=\mathtt{10111001},\\\mathtt{10111001}+\mathtt{01110100}&=\mathtt{1\,00101101},\\\mathtt{00101101}+\mathtt{00000001}&=\mathtt{00101110},\\C=\operatorname{NOT}_8(\mathtt{00101110})&=\mathtt{11010001}.\end{aligned}
$$

The third addition produces a ninth-bit carry. Add that carry back into the low eight bits, then invert those eight bits. The checksum is `11010001`.

#### 2. Why complement?

Let $S$ be the end-around sum and $C$ its bitwise complement. They add to the fixed all-ones value:

$$
S+C=2^8-1=255=\mathtt{11111111}.
$$

This gives every correct message the same receiver-side verification target. An uncomplemented sum could also be checked by recomputing and comparing sums; complementing enables the combined data-plus-checksum sum to be checked against all ones. Complementing does not make every error detectable.

#### 3. Receiver verification

The receiver adds all three received data words and the received checksum, again wrapping carries. Write $\boxplus$ for this one's-complement addition:

$$
\mathtt{01010011}\boxplus\mathtt{01100110}\boxplus\mathtt{01110100}\boxplus\mathtt{11010001}=\mathtt{11111111}.
$$

A result other than all ones detects an error. An all-ones result means no error was detected by this test; it does not prove that every bit is unchanged.

#### 4. A single flipped bit is detected

One bit flip changes the summed value by $+2^j$ or $-2^j$, for $0\le j\le7$. In this fixed-length eight-bit model, this single change cannot become equivalent to no change after carry wrapping, so it breaks the valid all-ones check. The argument also applies to one flipped checksum bit.

#### 5. A cancelling two-bit counterexample

```text
First word:  01010011 → 01010010
Second word: 01100110 → 01100111
```

The first change decreases the sum by one; the second increases it by one:

$$
\Delta S=-1+1=0.
$$

Leave the third word and checksum unchanged. Two data bits have changed, but the sum and receiver check are unchanged, so the error is missed. Some two-bit errors are detected; suitable opposing changes can cancel.

Common errors: discarding the ninth-bit carry instead of wrapping it, or treating an all-ones result as proof of unchanged data.

### Assignment 2 Q2

#### 1. Initial transmissions and the gap

Both protocols first send `1, 2, 3, 4, 5`. B receives packet 1, delivers its data and sends ACK 1. Packet 2 is lost, so later packets 3, 4 and 5 follow a gap in the reliable delivery sequence.

#### 2. Compare reception and retransmission

| Event | GBN | SR |
| --- | --- | --- |
| Packets 3, 4 and 5 arrive | Discard all three; repeat ACK 1 for each | Buffer all three; send ACK 3, ACK 4 and ACK 5 |
| Packet 2 times out | Retransmit all outstanding packets: 2, 3, 4 and 5 | Retransmit only packet 2 |
| Retransmissions arrive | Accept 2, 3, 4 and 5 in order; send ACK 2, ACK 3, ACK 4 and ACK 5 | Accept 2, send ACK 2, and deliver 2 followed by buffered 3, 4 and 5 |

#### 3. Complete sequences and counts

| Protocol | Data sent by A | Data transmissions | ACKs sent by B | ACK count |
| --- | --- | --- | --- | --- |
| GBN | `1,2,3,4,5,2,3,4,5` | $5+4=9$ | `1,1,1,1,2,3,4,5` | $4+4=8$ |
| SR | `1,2,3,4,5,2` | $5+1=6$ | `1,3,4,5,2` | $4+1=5$ |

#### 4. Check the counts

GBN produces four initial ACK 1 messages: one for packet 1 and one for each discarded packet 3, 4 and 5. It then produces four more ACKs after retransmission. SR acknowledges each initially received packet 1, 3, 4 and 5, then acknowledges retransmitted packet 2.

Common errors: assuming that discarded GBN data produces no repeated ACK, or that SR acknowledgment of 3, 4 and 5 means their data has already been delivered upward. Count both initial transmissions and retransmissions, and list ACKs in B's sending order. Different window, reordering, additional-loss or timing conditions can change these exact sequences and counts.

## Answers to additional checks

### Check 1

A. Forwarding is a local router action; routing determines paths across the network.

### Check 2

A. Store-and-forward waits for the complete packet; it does not require waiting for all other packets.

### Check 3

A. Each circuit uses one quarter of the time: $12/4=3\,\mathrm{Mbit/s}$ on average.

### Check 4

A. $12{,}000/2{,}000{,}000\,\mathrm{s}=0.006\,\mathrm{s}=6\,\mathrm{ms}$.

### Check 5

A. The waits are $0$, $L/R$, $2L/R$ and $3L/R$, whose mean is $1.5L/R$.

### Check 6

A. The transport layer serves processes on hosts; the link layer connects adjacent nodes.

### Check 7

A. The link layer works hop by hop; the application message is not inherently rewritten by each router.

### Check 8

A. Authentication concerns identity. Throughput and reservation are separate properties.

### Check 9

A. The host is addressed by IP; the port is used for transport demultiplexing.

### Check 10

A. Host identifies the requested server host; the browser IP is not given by this HTTP header.

### Check 11

A. The course model uses $\mathrm{RTT}_0$ for setup and $\mathrm{RTT}_0$ for the HTTP request and response.

### Check 12

A. Only misses cross the access link: $\beta_{\mathrm{miss}}=(1-h)\beta=6.4\ \mathrm{s}^{-1}$.

### Check 13

A. SMTP pushes mail between mail services; an access protocol retrieves mail for the recipient.

### Check 14

A. The queried DNS server can return a referral and the requester follows it.

### Check 15

A. At least one file copy must enter the peer system from the server.

### Check 16

A. Enter deep pushes many CDN nodes near users inside access networks.

### Check 17

A. The listening socket accepts; an accepted connection socket communicates with that client.

### Check 18

A. A TCP connection is identified by its source and destination addresses and ports.

### Check 19

B. Opposite changes can leave the sum unchanged.

### Check 20

A. A timeout causes the sender to retry when data or its acknowledgment is lost.

### Check 21

A. The repeated ACK replaces a NAK for the current packet.

### Check 22

B. The receiver expects 1, so it does not deliver the repeated 0 a second time.

### Check 23

A. The sender can transmit more packets while earlier packets and ACKs travel.

### Check 24

A. The window is at most half the sequence-number space.

### Check 25

B. It sends five originals and retransmits only packet 2.

### Check 26

A. Each window must be at most half the sequence-number space.
