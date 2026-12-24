# Past Midterm Question Bank

The current midterm ends at and includes section 3.4, Principles of Reliable Data Transfer. Earlier TCP/UDP service and socket concepts remain in scope. Detailed TCP byte sequence/ACK questions and Reno congestion-window questions are retained as labelled reference entries. A mixed item is split in its solution so the historical paper does not expand the current syllabus.

These are the two supplied bilingual completed/adapted practice editions, typeset on 26 October 2026. Their status as verbatim original exam papers is unverified. A star in the source marks a completed or adapted item. The two editions overlap substantially and do not provide independent exam-frequency evidence. Questions below restate the supplied material; expandable source pages preserve its exact wording. Solutions are study explanations checked against the stated conditions, rather than verified official answers.

## Recalled midterm practice

### Questions

#### Q1(1) — UDP timing guarantees

In scope

Source: [Recalled midterm practice, PDF 1](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: UDP provides timing guarantees to applications.

#### Q1(2) — SMTP direction

In scope

Source: [Recalled midterm practice, PDF 1](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: SMTP is a pull protocol.

#### Q1(3) — A network of networks

In scope

Source: [Recalled midterm practice, PDF 1](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: The Internet is a network of networks.

#### Q2(1) — Packet-switching overhead

In scope

Source: [Recalled midterm practice, PDF 2](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=2).

Faithful restatement of this supplied study-edition item. The source marks it with a star as completed or adapted content. No new numerical conditions are added here.

Which of the following is an overhead associated with packet switching? Choose one.

A. It always has very low link utilization.
B. Packet headers and per-packet processing consume resources.
C. Its propagation delay is determined by the packet length.
D. It cannot connect heterogeneous end systems.

#### Q2(2) — Layer numbering and communication endpoints

In scope

Source: [Recalled midterm practice, PDF 2](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=2).

Faithful restatement of this supplied study-edition item. The source marks it with a star as completed or adapted content. No new numerical conditions are added here.

Which statement is incorrect? Count the five Internet layers upward from the physical layer.

A. The transport layer is the fourth layer.
B. The transport layer provides host-to-host, rather than process-to-process, logical communication.
C. TCP is connection-oriented; UDP is connectionless.
D. TCP implements flow and congestion control; UDP itself implements neither.

#### Q2(3) — Stop-and-wait: find packet length from utilization

In scope

Source: [Recalled midterm practice, PDF 2](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=2).

Starred completed/adapted item. The supplied editorial record says these stop-and-wait parameters were newly assigned; they are not recovered original-exam values.

The receiver immediately sends an acknowledgment (ACK); the sender always has data and sends the next packet immediately upon ACK arrival. Ignore ACK transmission time, processing and queueing. Use decimal kbit/s.

A loss-free stop-and-wait sender has rate $R=800\,\mathrm{kbit/s}$ and one-way propagation delay $d=3\,\mathrm{ms}$. Which packet length gives sender utilization $U=40\%$?

A. 240 bytes; B. 400 bytes; C. 480 bytes; D. 800 bytes.

#### Q3(1) — Definition of a protocol

In scope

Source: [Recalled midterm practice, PDF 3](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

State the two main parts of the definition of a protocol given in the lectures.

#### Q3(2) — Mail submission and access

In scope

Source: [Recalled midterm practice, PDF 3](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Which application-layer protocols are used for (a) submitting a message from the sender's user agent to the sender's mail service and (b) accessing messages at the recipient's mail service? Include both traditional email clients and webmail, as shown in the lectures.

#### Q3(3) — Transports used by DNS and SMTP

In scope

Source: [Recalled midterm practice, PDF 3](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

The first blank concerns a small conventional DNS query.

Name the usual transport for a small conventional DNS query and the transport for SMTP, in that order.

#### Q3(4) — CDN placement strategies

In scope

Source: [Recalled midterm practice, PDF 3](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Name the two CDN server-placement strategies taught in the lectures.

#### Q3(5) — Congestion control and flow control: scope boundary

Partly in scope

Source: [Recalled midterm practice, PDF 3](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Whose sending rate does congestion control reduce when the network is overloaded? For flow control, whose transmission is limited, and whose receive buffer is protected?

#### Q3(6) — Encapsulation data units

In scope

Source: [Recalled midterm practice, PDF 4](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Using the generic terms in the lecture's encapsulation diagram, name the protocol data units at the application, transport, network and link layers, in that order.

#### Q3(7) — Reliable-transfer mechanisms

In scope

Source: [Recalled midterm practice, PDF 4](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

In the lecture's reliable-data-transfer protocols, which mechanisms (a) detect bit errors, (b) tell the sender that a packet was received correctly, and (c) recover from a lost data packet or ACK in rdt3.0?

#### Q3(8) — Adaptive HTTP streaming

In scope

Source: [Recalled midterm practice, PDF 4](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Which HTTP-based adaptive streaming technique lets clients select among encoding rates as available bandwidth changes?

#### Q3(9) — TCP connection demultiplexing

In scope

Source: [Recalled midterm practice, PDF 4](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. The source marks it with a star as completed or adapted content. No new numerical conditions are added here.

Which four fields does TCP use to demultiplex an incoming segment to the socket for an established connection?

#### Q4(1) — Store-and-forward with unequal links: part 1

In scope

Source: [Recalled midterm practice, PDF 5](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=5).

The supplied practice edition normalizes file/packet units and explicitly completes the processing model. The recalled propagation value is retained in that edition. This solution adds no numerical assumptions.

Each switch receives the whole packet before processing and forwarding. Ignore headers and other traffic. Different links operate simultaneously; processing a packet may overlap transmission of an earlier packet. Measure from A’s first transmitted bit to B’s last received bit. Decimal kB = 1000 bytes.

A sends a 6 kB file as four equal 1500-byte packets to B over three store-and-forward links. Every link has propagation delay $3\,\mathrm{ms}$. The original rates are $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$.

Ignore processing delay. Find the total file delivery time.

#### Q4(2) — Store-and-forward with unequal links: part 2

In scope

Source: [Recalled midterm practice, PDF 5](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=5).

The supplied practice edition normalizes file/packet units and explicitly completes the processing model. The recalled propagation value is retained in that edition. This solution adds no numerical assumptions.

Each switch receives the whole packet before processing and forwarding. Ignore headers and other traffic. Different links operate simultaneously; processing a packet may overlap transmission of an earlier packet. Measure from A’s first transmitted bit to B’s last received bit. Decimal kB = 1000 bytes.

A sends a 6 kB file as four equal 1500-byte packets to B over three store-and-forward links. Every link has propagation delay $3\,\mathrm{ms}$. The original rates are $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$.

Now set $R_2=250\,\mathrm{kbit/s}$. Each of the two switches processes every packet for 3 ms before forwarding. Find the new total delivery time.

#### Q5(1) — Client-server file distribution

In scope

Source: [Recalled midterm practice, PDF 6](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=6).

The supplied edition normalizes the file unit and upload/download directions. Both supplied papers use the same parameters and model; this is not independent evidence of exam frequency.

Use the ideal fluid model. All peers stay online and may redistribute data immediately upon receipt. The network core is not a bottleneck. Ignore overhead and propagation. Decimal bit-rate units.

Distribute a file $F=30\,\mathrm{Gbit}$ to $N=1000$ peers. The server upload rate is $u_s=30\,\mathrm{Mbit/s}$. Each peer has download rate $d_i=2\,\mathrm{Mbit/s}$ and upload rate $u_i=300\,\mathrm{kbit/s}$.

Find the minimum client-server distribution time.

#### Q5(2) — Peer-to-peer file distribution

In scope

Source: [Recalled midterm practice, PDF 6](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=6).

The supplied edition normalizes the file unit and upload/download directions. Both supplied papers use the same parameters and model; this is not independent evidence of exam frequency.

Use the ideal fluid model. All peers stay online and may redistribute data immediately upon receipt. The network core is not a bottleneck. Ignore overhead and propagation. Decimal bit-rate units.

Distribute a file $F=30\,\mathrm{Gbit}$ to $N=1000$ peers. The server upload rate is $u_s=30\,\mathrm{Mbit/s}$. Each peer has download rate $d_i=2\,\mathrm{Mbit/s}$ and upload rate $u_i=300\,\mathrm{kbit/s}$.

Find the minimum peer-to-peer (P2P) distribution time. Show all lower bounds before taking their maximum.

#### Q6 — Empty-cache DNS followed by one HTTP object

In scope

Source: [Recalled midterm practice, PDF 7](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=7).

The supplied completed edition explicitly defines the DNS hierarchy, initial caches and ignored delays. Both papers use the same model and values.

All relevant caches start empty. Use a new TCP connection and HTTP/1.1 to fetch one HTML object without embedded objects. Ignore local-LAN, processing and transmission delay. Exclude Transport Layer Security (TLS) and TCP closing.

H requests `http://www.abc.com/index.html`. H asks its local resolver recursively; that resolver then makes three sequential iterative queries to the root, `.com` top-level domain (TLD) and `abc.com` authoritative servers. Each external Domain Name System (DNS) query has round-trip time (RTT) 10 ms. The H-to-web-server RTT is also 10 ms.

Starting at the click, find the time until the one HTML object is received. Show the DNS and Hypertext Transfer Protocol (HTTP) components separately.

#### Q7 — Historical extension: simplified TCP Reno growth

Beyond section 3.4

Source: [Recalled midterm practice, PDF 8](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=8).

Starred historical-topic extension. The supplied editorial record says the Reno curve was reconstructed to be consistent with this explicit model. It is not an authenticated historical curve or a reason to expand the current cutoff.

**Beyond this midterm’s Section 3.4 cutoff.** Use the original plot and its supplied simplified round-based model. The congestion window $cwnd$ is shown at the start of each round in maximum segment size (MSS) units; each round lasts one round-trip time (RTT). Initially the slow-start threshold is $ssthresh=32$. Below the threshold, slow start doubles the window up to the threshold; at or above it, congestion avoidance adds 1 MSS per round. Three duplicate ACKs halve both the window and threshold. A timeout sets the threshold to half the pre-loss window and resets the window to 1. Assume a full flight and ignore fast-recovery transients.

1. Identify slow-start growth intervals, including their endpoint rounds.
2. Identify congestion-avoidance growth intervals.
3. What loss signal occurs at the end of round 16?
4. What is the threshold during round 18?

#### Q8 — Full GBN and SR timelines with periodic ACK loss

In scope

Source: [Recalled midterm practice, PDF 9](../reference-materials/historical-exams/CS305_%E6%9C%9F%E4%B8%AD%E5%9B%9E%E5%BF%86%E7%89%88_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=9).

Starred completed item. The supplied editorial record says these timing and ACK conventions were added to make the exercise determinate. This is the full supplied Q8, rather than the shorter stop-and-wait adaptation previously used in the chapter explanation.

All seven original timing, loss, window and timer rules are retained in the question above. The following original PDF page is the timeline workspace. The two supplied practice editions use exactly the same model.

A sends exactly packets 0–6 to B. Compare Go-Back-N (GBN) and Selective Repeat (SR). Draw both timelines, label data, acknowledgments (ACKs), losses and retransmissions, and stop only once A has confirmation of every packet.

1. Both sender windows have size $N=4$; the SR receiver window is also 4. Sequence numbers have 4 bits. A sends packet 0 at $t=0$.
2. Every data transmission succeeds. Successful data and ACK transmissions each take one time unit; B immediately ACKs every received packet.
3. ACKs sent by B at $t=0,3,6,9,\ldots$ are lost; all others succeed. Loss depends on ACK *sending* time, not arrival time.
4. A timer expires 5 units after its latest start: starting at 2 means expiry at 7.
5. At each integer time A handles timeouts before arriving ACKs. If it retransmits then, it sends no new data; otherwise it sends at most one new packet if allowed by its window. Simultaneous arrivals are processed in sequence-number order.
6. GBN starts one timer when the first outstanding packet is sent. An advancing ACK restarts the timer if outstanding packets remain, otherwise stops it. Timeout retransmits all outstanding packets and restarts the timer. SR starts or restarts an independent timer whenever a packet is sent or retransmitted.
7. GBN ACK $k$ confirms all packets through $k$; SR ACK $k$ confirms only $k$. Duplicate SR data must be ACKed again without duplicate application delivery.

### Solutions

#### Q1(1) — UDP timing guarantees

In scope

**False.** User Datagram Protocol (UDP) does not guarantee a delivery deadline, delivery itself, or a minimum throughput. Small protocol overhead can help some applications, but it does not guarantee when a packet arrives.

Week3-Application(1).pdf, physical PDF page 35.

#### Q1(2) — SMTP direction

In scope

**False.** Simple Mail Transfer Protocol (SMTP) pushes mail toward the receiving mail server. Post Office Protocol Version 3 (POP3) and Internet Message Access Protocol (IMAP) let a traditional recipient client access mail at its server. A webmail browser uses Hypertext Transfer Protocol (HTTP) to communicate with the webmail service.

Week4-Application(1).pdf, physical PDF pages 43 and 47.

#### Q1(3) — A network of networks

In scope

**True.** The Internet interconnects separately managed networks, including access networks and Internet service provider (ISP) networks. An end-to-end path can cross several of them.

#### Q2(1) — Packet-switching overhead

In scope

**B: packet headers and per-packet processing consume resources.** Headers use link capacity, and a switch must process packets. Link utilization depends on offered traffic; it is not always low. Propagation delay is $d/s$, determined by distance $d$ and propagation speed $s$. Packet length instead affects transmission time $L/R$. Packet switching can interconnect heterogeneous end systems.

#### Q2(2) — Layer numbering and communication endpoints

In scope

**B is incorrect.** The network layer provides logical host-to-host communication; the transport layer extends it to process-to-process communication using ports and multiplexing/demultiplexing. From bottom to top, the layers are physical (1), link (2), network (3), transport (4), and application (5).

Transmission Control Protocol (TCP) is connection-oriented and includes flow and congestion control. UDP is connectionless and does not itself implement those controls. These service-level properties appear before the Section 3.4 cutoff; detailed TCP control algorithms are outside this midterm scope.

#### Q2(3) — Stop-and-wait: find packet length from utilization

In scope

**B: 400 bytes.** Let $x=L/R$ be the packet transmission time. The sender transmits for $x$ in a cycle lasting $x+2d$:

$$
U=\frac{L/R}{L/R+2d},\qquad L=\frac{U}{1-U}(2d)R.
$$

$$
L=\frac{0.4}{0.6}\times0.006\,\mathrm{s}\times800000\,\mathrm{bit/s}=3200\,\mathrm{bit}=400\,\mathrm{bytes}.
$$

Check: transmission takes 4 ms, round-trip propagation takes 6 ms, and $4/(4+6)=0.4$. Round-trip time (RTT) here excludes the data serialization already counted separately. Convert bits to bytes by dividing by 8.

Week7-Transport(1).pdf, physical PDF pp. 33–36: stop-and-wait performance.

#### Q3(1) — Definition of a protocol

In scope

**(1) The format and order of messages exchanged between network entities. (2) The actions taken when messages are sent or received, or when other events occur.** A complete answer specifies both the messages and what participants do in response; listing message formats alone is incomplete.

Week1-Introduction.pdf, physical PDF page 38.

#### Q3(2) — Mail submission and access

In scope

| Operation | Traditional client | Webmail browser |
| --- | --- | --- |
| (a) Submit mail | SMTP | HTTP |
| (b) Access received mail | POP3 or IMAP | HTTP |

Simple Mail Transfer Protocol (SMTP) transfers mail; Post Office Protocol Version 3 (POP3) and Internet Message Access Protocol (IMAP) provide mail access; Hypertext Transfer Protocol (HTTP) connects a browser to webmail. Mail-server-to-mail-server transfer uses SMTP in both models. Identify which two entities communicate before choosing the protocol.

Week4-Application(1).pdf, physical PDF pages 43 and 47.

#### Q3(3) — Transports used by DNS and SMTP

In scope

**UDP; TCP.** A small conventional Domain Name System (DNS) query usually uses User Datagram Protocol (UDP). Simple Mail Transfer Protocol (SMTP) uses Transmission Control Protocol (TCP). DNS also supports TCP, so preserve the question's restriction to a small conventional query.

#### Q3(4) — CDN placement strategies

In scope

**Enter deep; bring home.** A content distribution network (CDN) stores and serves copies at distributed sites. Enter deep places servers inside many access networks, close to users. Bring home places fewer, larger clusters at Internet exchange points (IXPs). Compare where servers are placed and how many sites are used.

Week5-Application.pdf, physical PDF page 57.

#### Q3(5) — Congestion control and flow control: scope boundary

Partly in scope

**Congestion control reduces the sender's rate when the network is overloaded. Flow control limits the sender to protect the receiver's receive buffer.** They address different constraints: the network and the receiving endpoint.

**Scope:** the pre-cutoff slides explicitly include the congestion-control service description and name flow control. Keep that overview. Detailed receive-window operation and TCP window calculations belong to the later TCP section and are not added to this midterm. The supplied key discusses the receiver-advertised window; that detail is outside the required review here.

Week3-Application(1).pdf, physical PDF page 35; Week6-Transport.pdf, physical PDF page 32 (service overview only).

#### Q3(6) — Encapsulation data units

In scope

**Message; segment; datagram; frame.** These are the generic protocol data unit (PDU) names in the lecture diagram, in the requested top-to-bottom order. In a more specific discussion, UDP data is also called a UDP datagram; preserve the generic terminology requested by this question.

Week2-Introduction 3.pdf, physical PDF page 41.

#### Q3(7) — Reliable-transfer mechanisms

In scope

**(a) Checksum. (b) Acknowledgment (ACK). (c) Timeout and retransmission.** Reliable data transfer (rdt) uses a checksum to detect errors and feedback to report successful reception. If the expected ACK does not arrive, the sender's timer expires and it retransmits. A sequence number lets the receiver recognize a retransmitted duplicate and avoid delivering it twice. A checksum alone does not recover lost packets.

#### Q3(8) — Adaptive HTTP streaming

In scope

**DASH: Dynamic Adaptive Streaming over HTTP.** The server stores chunks encoded at several rates. The client consults a manifest, measures available bandwidth, and requests an appropriate encoded version for each chunk. It can change the chosen rate as conditions change. HTTP stands for Hypertext Transfer Protocol.

Week5-Application.pdf, physical PDF page 52.

#### Q3(9) — TCP connection demultiplexing

In scope

**Source IP address, source port number, destination IP address, destination port number.** Transmission Control Protocol (TCP) uses this four-tuple to identify an established connection. Internet Protocol (IP) addresses identify hosts; ports distinguish transport endpoints within hosts. Using only the destination port cannot distinguish all accepted connections at a server.

Week6-Transport.pdf, physical PDF page 50.

#### Q4(1) — Store-and-forward with unequal links: part 1

In scope

**123 ms.** Use decimal units: $L=1500\times8=12000\,\mathrm{bit}$, and $6000/1500=4$ packets. The link transmission times are 24, 12 and 6 ms. At each switch, the next transmission starts only after both packet preparation and link availability:

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

Add that link’s transmission time, then its propagation time to obtain the next full-packet arrival. All entries below are in milliseconds; intervals show transmission, excluding propagation.

| Packet | Link 1 sends | Link 2 sends | Link 3 sends | B receives all bits |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 27–39 | 42–48 | 51 |
| 2 | 24–48 | 51–63 | 66–72 | 75 |
| 3 | 48–72 | 75–87 | 90–96 | 99 |
| 4 | 72–96 | 99–111 | 114–120 | 123 |

$$
T_{\mathrm{first}}=24+12+6+3\times3=51\,\mathrm{ms}.
$$

$$
T=51+(4-1)\times24=123\,\mathrm{ms}.
$$

The first link is the bottleneck. The schedule confirms a 24 ms interval between later completions.

The equal-rate formula cannot be substituted directly. Multiplying one packet’s full path time by four would discard the pipeline overlap. The recalled version uses 3 ms propagation per link; the 2021 Fall-based version uses 2 ms, so their answers differ by 3 ms.

Week1-Introduction.pdf physical PDF p. 64; Week2-Introduction 3.pdf physical PDF pp. 21–28: store-and-forward and delay.

#### Q4(2) — Store-and-forward with unequal links: part 2

In scope

**237 ms.** Use decimal units: $L=1500\times8=12000\,\mathrm{bit}$, and $6000/1500=4$ packets. The link transmission times are 24, 48 and 6 ms. At each switch, the next transmission starts only after both packet preparation and link availability:

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

Add that link’s transmission time, then its propagation time to obtain the next full-packet arrival. All entries below are in milliseconds; intervals show transmission, excluding propagation.

| Packet | Link 1 sends | Link 2 sends | Link 3 sends | B receives all bits |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 30–78 | 84–90 | 93 |
| 2 | 24–48 | 78–126 | 132–138 | 141 |
| 3 | 48–72 | 126–174 | 180–186 | 189 |
| 4 | 72–96 | 174–222 | 228–234 | 237 |

$$
T_{\mathrm{first}}=24+48+6+3\times3+2\times3=93\,\mathrm{ms}.
$$

$$
T=93+(4-1)\times48=237\,\mathrm{ms}.
$$

The middle link is the bottleneck. In this particular model its 48 ms transmission time exceeds the other link and processing times, and preparation overlaps earlier transmissions; the schedule confirms a 48 ms completion interval.

The equal-rate formula cannot be substituted directly. Multiplying one packet’s full path time by four would discard the pipeline overlap. The recalled version uses 3 ms propagation per link; the 2021 Fall-based version uses 2 ms, so their answers differ by 3 ms.

Week1-Introduction.pdf physical PDF p. 64; Week2-Introduction 3.pdf physical PDF pp. 21–28: store-and-forward and delay.

#### Q5(1) — Client-server file distribution

In scope

The server must upload $N$ copies, and every client must download one full copy. These give independent lower bounds:

$$
\frac{NF}{u_s}=\frac{1000\times30\times10^9}{30\times10^6}=1000000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=\frac{30\times10^9}{2\times10^6}=15000\,\mathrm{s}.
$$

$$
D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}=1000000\,\mathrm{s}\approx277.78\,\mathrm{h}.
$$

The server upload is limiting. Under the ideal model, give each of the 1000 clients 0.03 Mbit/s, well below its 2 Mbit/s download limit; all finish in 1,000,000 s. Peer upload is unused in this model. The file is already measured in bits, so no multiplication by 8 is needed.

Week5-Application.pdf, physical PDF pp. 33–37: file-distribution bounds.

#### Q5(2) — Peer-to-peer file distribution

In scope

Three independent requirements give three lower bounds: the server uploads at least one complete copy; every peer downloads a copy; and server plus peers upload $NF$ bits in total.

$$
\frac{F}{u_s}=1000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=15000\,\mathrm{s}.
$$

$$
u_s+\sum_{i=1}^{N}u_i=30+1000\times0.3=330\,\mathrm{Mbit/s}.
$$

$$
\frac{NF}{u_s+\sum_i u_i}=\frac{1000\times30\times10^9}{330\times10^6}\approx90909.09\,\mathrm{s}.
$$

$$
D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_i u_i}\right\}\approx90909.1\,\mathrm{s}\approx25.25\,\mathrm{h}.
$$

The aggregate upload bound dominates. These bounds are attainable in the stated ideal fluid model; real packet scheduling, protocol overhead and peers leaving can increase the time. Add upload capacities in the denominator; each peer’s download rate gives a separate bound.

Week5-Application.pdf, physical PDF pp. 33–37: file-distribution bounds.

#### Q6 — Empty-cache DNS followed by one HTTP object

In scope

**50 ms.** The three external DNS exchanges are sequential, costing $3\times10=30\,\mathrm{ms}$. A new Transmission Control Protocol (TCP) connection costs one web RTT; the HTTP request and object response cost one more web RTT under the stated negligible-transmission model.

| Stage | Duration | Completion from click |
| --- | --- | --- |
| Root query | 10 ms | 10 ms |
| .com TLD query | 10 ms | 20 ms |
| Authoritative query | 10 ms | 30 ms |
| TCP connection setup | 10 ms | 40 ms |
| HTTP request and object response | 10 ms | 50 ms |

$$
T=T_{\mathrm{DNS}}+T_{\mathrm{HTTP}}=3(10)+2(10)=50\,\mathrm{ms}.
$$

The local recursive request does not add another RTT here because local-LAN delay is explicitly ignored. “Recursive from H” and “iterative from the resolver” describe different legs. No embedded objects require extra exchanges. A DNS cache hit or an already open connection would change the initial conditions.

Week3-Application(1).pdf, physical PDF pp. 50–53: HTTP timing; Week4-Application(1).pdf, physical PDF pp. 57, 61–64: DNS hierarchy and queries.

#### Q7 — Historical extension: simplified TCP Reno growth

Beyond section 3.4

**Optional reference only.** (1) Slow-start growth is rounds 1–6 and 23–26: the plotted values are $1,2,4,8,16,32$ and $1,2,4,8$. (2) Congestion-avoidance growth is rounds 6–16 and 17–22, adding 1 per round. Round 6 is a shared endpoint of growth intervals, not two rules applied simultaneously. (3) Three duplicate ACKs follow round 16, because the window drops from 42 to 21 rather than to 1. (4) $ssthresh=42/2=21\,\mathrm{MSS}$ during round 18.

The later drop from 26 to 1 follows a timeout after round 22; its new threshold is $26/2=13$. These statements use the normalized curve in this completed practice edition. Keep the detailed Reno model in the backup material.

#### Q8 — Full GBN and SR timelines with periodic ACK loss

In scope

#### GBN: cumulative ACKs cover lost ACKs

In the following tables, Dk means data packet k; R marks a retransmission; * marks a lost ACK. Times are the abstract units in the question.

| Time | ACK arrives at A | A sends data | B sends ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | D6 | ACK5* |
| 7 | — | — | ACK6 |
| 8 | ACK6 | — | — |

ACK2 sent at 3 is lost, but ACK3 arriving at 5 cumulatively confirms packets 0–3. ACK5 sent at 6 is lost, but ACK6 arriving at 8 covers it. Advancing ACKs keep restarting the timer before expiry. B receives all data at 7; A confirms completion at $t=8$. There are **7 data transmissions, 7 ACK transmissions and 0 retransmissions**, counting lost ACKs as transmissions.

#### SR: individually lost ACKs require individually timed retries

| Time | ACK arrives at A | A sends data | B sends ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | — | ACK5* |
| 7 | — | D2R | — |
| 8 | — | — | ACK2 |
| 9 | ACK2 | D6 | — |
| 10 | — | D5R | ACK6 |
| 11 | ACK6 | — | ACK5 |
| 12 | ACK5 | — | — |

At 6, A has individual ACKs for 0, 1, 3 and 4, but not 2. Its base remains 2 and its sender window is [2,5], so packet 6 cannot be sent. Packet 2, first sent at 2, times out at $2+5=7$. B receives the duplicate at 8 and re-ACKs it without another delivery. ACK2 reaches A at 9, allowing its base to advance past already ACKed 3 and 4, and A sends packet 6.

Packet 5, first sent at 5, times out at $5+5=10$. A retransmits 5 at 10. ACK6 arrives at 11 but does not acknowledge 5; A waits until ACK5 arrives at 12. B receives all original data by 10; A confirms completion at $t=12$. There are **9 data transmissions, 9 ACK transmissions and 2 retransmissions (2 and 5)**.

SR receiver windows accept the original packets in order. The later duplicates 2 and 5 fall in the preceding receive window and are re-ACKed. Never replace SR’s missing ACK2 with ACK3, and never treat the time B receives all data as the time A knows completion. Loss time and event priority follow this question’s explicit conventions.

Week7-Transport(1).pdf, physical PDF pp. 38–41 (GBN) and 44–49 (SR and comparison).

## 2021 Fall-based midterm practice

### Questions

#### Q1(1) — A server is an end system

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: A web server is an end system.

#### Q1(2) — Stateless HTTP

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: HTTP is a stateless protocol.

#### Q1(3) — SMTP direction

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: SMTP is a pull protocol.

#### Q1(4) — UDP timing guarantees

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: UDP provides timing guarantees to applications.

#### Q1(5) — HTTP responses without a body

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: Every HTTP response contains a message body.

#### Q1(6) — TCP sequence and ACK fields — outside scope

Beyond section 3.4

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: A sends B a TCP segment with sequence number 20 and 8 data bytes. The ACK field in this same A-to-B segment must be 28.

#### Q1(7) — Local DNS caching

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: Local DNS servers do not use caching.

#### Q1(8) — A network of networks

In scope

Source: [2021 Fall-based midterm practice, PDF 1](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=1).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

True or false: The Internet is a network of networks.

#### Q2(1) — Which DNS server is queried first?

In scope

Source: [2021 Fall-based midterm practice, PDF 2](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=2).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

A host needs to resolve `www.computernetwork.com` and has no cached answer. Its configured local DNS server is `202.120.66.68`; the TLD server is `11.2.8.6`; the authoritative server is `202.113.16.10`. Which server does the host query first?

A. 202.120.66.68 (default DNS)
B. 11.2.8.6 (TLD DNS)
C. 202.113.16.10 (authoritative DNS)
D. Any one, with no preference.

#### Q2(2) — Packet-switching overhead

In scope

Source: [2021 Fall-based midterm practice, PDF 2](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=2).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Which of the following is an overhead associated with packet switching? Choose one.

A. It always has very low link utilization.
B. Packet headers and per-packet processing consume resources.
C. Its propagation delay is determined by the packet length.
D. It cannot connect heterogeneous end systems.

#### Q2(3) — Layer numbering and communication endpoints

In scope

Source: [2021 Fall-based midterm practice, PDF 2](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=2).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Which statement is incorrect? Count the five Internet layers upward from the physical layer.

A. The transport layer is the fourth layer.
B. The transport layer provides host-to-host, rather than process-to-process, logical communication.
C. TCP is connection-oriented; UDP is connectionless.
D. TCP implements flow and congestion control; UDP itself implements neither.

#### Q2(4) — Selective Repeat: safe sequence-number window

In scope

Source: [2021 Fall-based midterm practice, PDF 3](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of the supplied practice question; no additional numerical assumptions.

The sender and receiver windows have the same size; sequence numbers are reused modulo 32.

Selective Repeat (SR) uses 5-bit sequence numbers and equal-sized sender and receiver windows. What is the largest safe window?

A. 15; B. 16; C. 31; D. 32.

#### Q2(5) — TCP cumulative byte acknowledgment — outside scope

Beyond section 3.4

Source: [2021 Fall-based midterm practice, PDF 3](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Faithful restatement of this supplied study-edition item. The source marks it with a star as completed or adapted content. No new numerical conditions are added here.

All preceding bytes have arrived; the three segments arrive in order; SYN and FIN are not set.

A sends three TCP data segments: $\mathrm{SEQ}=92$ with 8 bytes, $\mathrm{SEQ}=100$ with 20 bytes, and $\mathrm{SEQ}=120$ with 40 bytes. SYN and FIN are not set. B has received all preceding bytes and receives the segments in order. What cumulative acknowledgment number does B use after receiving the third segment?

A. 100
B. 120
C. 140
D. 160

#### Q2(6) — Stop-and-wait: find packet length from utilization

In scope

Source: [2021 Fall-based midterm practice, PDF 3](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=3).

Starred completed/adapted item. The supplied editorial record says these stop-and-wait parameters were newly assigned; they are not recovered original-exam values.

The receiver immediately sends an acknowledgment (ACK); the sender always has data and sends the next packet immediately upon ACK arrival. Ignore ACK transmission time, processing and queueing. Use decimal kbit/s.

A loss-free stop-and-wait sender has rate $R=800\,\mathrm{kbit/s}$ and one-way propagation delay $d=3\,\mathrm{ms}$. Which packet length gives sender utilization $U=40\%$?

A. 240 bytes; B. 400 bytes; C. 480 bytes; D. 800 bytes.

#### Q3(1) — Definition of a protocol

In scope

Source: [2021 Fall-based midterm practice, PDF 4](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

State the two main parts of the definition of a protocol given in the lectures.

#### Q3(2) — Encapsulation data units

In scope

Source: [2021 Fall-based midterm practice, PDF 4](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Using the generic terms in the lecture's encapsulation diagram, name the protocol data units at the application, transport, network and link layers, in that order.

#### Q3(3) — Transports used by DNS and SMTP

In scope

Source: [2021 Fall-based midterm practice, PDF 4](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

The first blank concerns a small conventional DNS query.

Name the usual transport for a small conventional DNS query and the transport for SMTP, in that order.

#### Q3(4) — Mail submission and access

In scope

Source: [2021 Fall-based midterm practice, PDF 4](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Which application-layer protocols are used for (a) submitting a message from the sender's user agent to the sender's mail service and (b) accessing messages at the recipient's mail service? Include both traditional email clients and webmail, as shown in the lectures.

#### Q3(5) — Reliable-transfer mechanisms

In scope

Source: [2021 Fall-based midterm practice, PDF 4](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=4).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

In the lecture's reliable-data-transfer protocols, which mechanisms (a) detect bit errors, (b) tell the sender that a packet was received correctly, and (c) recover from a lost data packet or ACK in rdt3.0?

#### Q3(6) — Adaptive HTTP streaming

In scope

Source: [2021 Fall-based midterm practice, PDF 5](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=5).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Which HTTP-based adaptive streaming technique lets clients select among encoding rates as available bandwidth changes?

#### Q3(7) — CDN placement strategies

In scope

Source: [2021 Fall-based midterm practice, PDF 5](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=5).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Name the two CDN server-placement strategies taught in the lectures.

#### Q3(8) — Count UDP and TCP server sockets

In scope

Source: [2021 Fall-based midterm practice, PDF 5](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=5).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

The count follows the specified lecture server model and a single local UDP address/port.

Use the server models in the lectures. A UDP server receives datagrams from $n$ clients at one local IP address and port. What is the minimum number of server sockets needed? A TCP server maintains $n$ accepted connections and one welcoming (listening) socket. How many server sockets does it have?

#### Q3(9) — Congestion control and flow control: scope boundary

Partly in scope

Source: [2021 Fall-based midterm practice, PDF 5](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=5).

Faithful restatement of this supplied study-edition item. Its historical-original wording has not been independently verified; an unstarred item is not proof of authenticity.

Whose sending rate does congestion control reduce when the network is overloaded? For flow control, whose transmission is limited, and whose receive buffer is protected?

#### Q4(1) — Store-and-forward with unequal links: part 1

In scope

Source: [2021 Fall-based midterm practice, PDF 6](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=6).

The supplied practice edition normalizes file/packet units and explicitly completes the processing model. The recalled propagation value is retained in that edition. This solution adds no numerical assumptions.

Each switch receives the whole packet before processing and forwarding. Ignore headers and other traffic. Different links operate simultaneously; processing a packet may overlap transmission of an earlier packet. Measure from A’s first transmitted bit to B’s last received bit. Decimal kB = 1000 bytes.

A sends a 6 kB file as four equal 1500-byte packets to B over three store-and-forward links. Every link has propagation delay $2\,\mathrm{ms}$. The original rates are $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$.

Ignore processing delay. Find the total file delivery time.

#### Q4(2) — Store-and-forward with unequal links: part 2

In scope

Source: [2021 Fall-based midterm practice, PDF 6](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=6).

The supplied practice edition normalizes file/packet units and explicitly completes the processing model. The recalled propagation value is retained in that edition. This solution adds no numerical assumptions.

Each switch receives the whole packet before processing and forwarding. Ignore headers and other traffic. Different links operate simultaneously; processing a packet may overlap transmission of an earlier packet. Measure from A’s first transmitted bit to B’s last received bit. Decimal kB = 1000 bytes.

A sends a 6 kB file as four equal 1500-byte packets to B over three store-and-forward links. Every link has propagation delay $2\,\mathrm{ms}$. The original rates are $R_1=500\,\mathrm{kbit/s},R_2=1\,\mathrm{Mbit/s},R_3=2\,\mathrm{Mbit/s}$.

Now set $R_2=250\,\mathrm{kbit/s}$. Each of the two switches processes every packet for 3 ms before forwarding. Find the new total delivery time.

#### Q5(1) — Client-server file distribution

In scope

Source: [2021 Fall-based midterm practice, PDF 7](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=7).

The supplied edition normalizes the file unit and upload/download directions. Both supplied papers use the same parameters and model; this is not independent evidence of exam frequency.

Use the ideal fluid model. All peers stay online and may redistribute data immediately upon receipt. The network core is not a bottleneck. Ignore overhead and propagation. Decimal bit-rate units.

Distribute a file $F=30\,\mathrm{Gbit}$ to $N=1000$ peers. The server upload rate is $u_s=30\,\mathrm{Mbit/s}$. Each peer has download rate $d_i=2\,\mathrm{Mbit/s}$ and upload rate $u_i=300\,\mathrm{kbit/s}$.

Find the minimum client-server distribution time.

#### Q5(2) — Peer-to-peer file distribution

In scope

Source: [2021 Fall-based midterm practice, PDF 7](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=7).

The supplied edition normalizes the file unit and upload/download directions. Both supplied papers use the same parameters and model; this is not independent evidence of exam frequency.

Use the ideal fluid model. All peers stay online and may redistribute data immediately upon receipt. The network core is not a bottleneck. Ignore overhead and propagation. Decimal bit-rate units.

Distribute a file $F=30\,\mathrm{Gbit}$ to $N=1000$ peers. The server upload rate is $u_s=30\,\mathrm{Mbit/s}$. Each peer has download rate $d_i=2\,\mathrm{Mbit/s}$ and upload rate $u_i=300\,\mathrm{kbit/s}$.

Find the minimum peer-to-peer (P2P) distribution time. Show all lower bounds before taking their maximum.

#### Q6 — Empty-cache DNS followed by one HTTP object

In scope

Source: [2021 Fall-based midterm practice, PDF 8](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=8).

The supplied completed edition explicitly defines the DNS hierarchy, initial caches and ignored delays. Both papers use the same model and values.

All relevant caches start empty. Use a new TCP connection and HTTP/1.1 to fetch one HTML object without embedded objects. Ignore local-LAN, processing and transmission delay. Exclude Transport Layer Security (TLS) and TCP closing.

H requests `http://www.abc.com/index.html`. H asks its local resolver recursively; that resolver then makes three sequential iterative queries to the root, `.com` top-level domain (TLD) and `abc.com` authoritative servers. Each external Domain Name System (DNS) query has round-trip time (RTT) 10 ms. The H-to-web-server RTT is also 10 ms.

Starting at the click, find the time until the one HTML object is received. Show the DNS and Hypertext Transfer Protocol (HTTP) components separately.

#### Q7 — Historical extension: simplified TCP Reno growth

Beyond section 3.4

Source: [2021 Fall-based midterm practice, PDF 9](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=9).

Starred historical-topic extension. The supplied editorial record says the Reno curve was reconstructed to be consistent with this explicit model. It is not an authenticated historical curve or a reason to expand the current cutoff.

**Beyond this midterm’s Section 3.4 cutoff.** Use the original plot and its supplied simplified round-based model. The congestion window $cwnd$ is shown at the start of each round in maximum segment size (MSS) units; each round lasts one round-trip time (RTT). Initially the slow-start threshold is $ssthresh=32$. Below the threshold, slow start doubles the window up to the threshold; at or above it, congestion avoidance adds 1 MSS per round. Three duplicate ACKs halve both the window and threshold. A timeout sets the threshold to half the pre-loss window and resets the window to 1. Assume a full flight and ignore fast-recovery transients.

1. Identify slow-start growth intervals, including their endpoint rounds.
2. Identify congestion-avoidance growth intervals.
3. What loss signal occurs at the end of round 16?
4. What is the threshold during round 18?

#### Q8 — Full GBN and SR timelines with periodic ACK loss

In scope

Source: [2021 Fall-based midterm practice, PDF 10](../reference-materials/historical-exams/21fall_%E5%8F%8C%E8%AF%AD%E5%AE%8C%E6%95%B4%E8%AF%95%E5%8D%B7.pdf#page=10).

Starred completed item. The supplied editorial record says these timing and ACK conventions were added to make the exercise determinate. This is the full supplied Q8, rather than the shorter stop-and-wait adaptation previously used in the chapter explanation.

All seven original timing, loss, window and timer rules are retained in the question above. The following original PDF page is the timeline workspace. The two supplied practice editions use exactly the same model.

A sends exactly packets 0–6 to B. Compare Go-Back-N (GBN) and Selective Repeat (SR). Draw both timelines, label data, acknowledgments (ACKs), losses and retransmissions, and stop only once A has confirmation of every packet.

1. Both sender windows have size $N=4$; the SR receiver window is also 4. Sequence numbers have 4 bits. A sends packet 0 at $t=0$.
2. Every data transmission succeeds. Successful data and ACK transmissions each take one time unit; B immediately ACKs every received packet.
3. ACKs sent by B at $t=0,3,6,9,\ldots$ are lost; all others succeed. Loss depends on ACK *sending* time, not arrival time.
4. A timer expires 5 units after its latest start: starting at 2 means expiry at 7.
5. At each integer time A handles timeouts before arriving ACKs. If it retransmits then, it sends no new data; otherwise it sends at most one new packet if allowed by its window. Simultaneous arrivals are processed in sequence-number order.
6. GBN starts one timer when the first outstanding packet is sent. An advancing ACK restarts the timer if outstanding packets remain, otherwise stops it. Timeout retransmits all outstanding packets and restarts the timer. SR starts or restarts an independent timer whenever a packet is sent or retransmitted.
7. GBN ACK $k$ confirms all packets through $k$; SR ACK $k$ confirms only $k$. Duplicate SR data must be ACKed again without duplicate application delivery.

### Solutions

#### Q1(1) — A server is an end system

In scope

**True.** A web server is a host running an application at the network edge. End system includes servers as well as user devices; the term does not mean only the requesting client.

#### Q1(2) — Stateless HTTP

In scope

**True.** Hypertext Transfer Protocol (HTTP) does not inherently require the server to retain the history of a client's prior requests. Cookies and server-side records can associate requests with application state. A website can therefore remember a shopping cart while using stateless HTTP.

#### Q1(3) — SMTP direction

In scope

**False.** Simple Mail Transfer Protocol (SMTP) pushes mail toward the receiving mail server. Post Office Protocol Version 3 (POP3) and Internet Message Access Protocol (IMAP) let a traditional recipient client access mail at its server. A webmail browser uses Hypertext Transfer Protocol (HTTP) to communicate with the webmail service.

Week4-Application(1).pdf, physical PDF pages 43 and 47.

#### Q1(4) — UDP timing guarantees

In scope

**False.** User Datagram Protocol (UDP) does not guarantee a delivery deadline, delivery itself, or a minimum throughput. Small protocol overhead can help some applications, but it does not guarantee when a packet arrives.

Week3-Application(1).pdf, physical PDF page 35.

#### Q1(5) — HTTP responses without a body

In scope

**False.** A response to a HEAD request has no message body. A `304 Not Modified` response is another example. Hypertext Transfer Protocol (HTTP) response headers and a response body are distinct parts; the body is not present in every response.

#### Q1(6) — TCP sequence and ACK fields — outside scope

Beyond section 3.4

**Outside the Section 3.4 cutoff: detailed TCP byte-sequence and acknowledgment semantics.**

Reference answer: **false.** In Transmission Control Protocol (TCP), the acknowledgment (ACK) field in A$\to$B describes the next byte A expects from B, so A's outgoing sequence number does not determine it. Under a separate assumption that B has received all A's bytes through 27 and no later bytes, B's reply would acknowledge byte 28. That is a field in B$\to$A, not necessarily the field in the original A$\to$B segment.

#### Q1(7) — Local DNS caching

In scope

**False.** A local Domain Name System (DNS) resolver caches useful records for their Time To Live (TTL). A valid cached answer can avoid repeating upstream queries and reduce response time. An empty-cache timing question explicitly removes that benefit at the start.

#### Q1(8) — A network of networks

In scope

**True.** The Internet interconnects separately managed networks, including access networks and Internet service provider (ISP) networks. An end-to-end path can cross several of them.

#### Q2(1) — Which DNS server is queried first?

In scope

**A: 202.120.66.68, the configured local DNS resolver.** In this Domain Name System (DNS) model, the host asks its local resolver. The resolver then obtains the answer from its cache or through the hierarchy, including the Top-Level Domain (TLD) and authoritative servers as needed. Distinguish the host's first query from the resolver's later upstream queries.

#### Q2(2) — Packet-switching overhead

In scope

**B: packet headers and per-packet processing consume resources.** Headers use link capacity, and a switch must process packets. Link utilization depends on offered traffic; it is not always low. Propagation delay is $d/s$, determined by distance $d$ and propagation speed $s$. Packet length instead affects transmission time $L/R$. Packet switching can interconnect heterogeneous end systems.

#### Q2(3) — Layer numbering and communication endpoints

In scope

**B is incorrect.** The network layer provides logical host-to-host communication; the transport layer extends it to process-to-process communication using ports and multiplexing/demultiplexing. From bottom to top, the layers are physical (1), link (2), network (3), transport (4), and application (5).

Transmission Control Protocol (TCP) is connection-oriented and includes flow and congestion control. UDP is connectionless and does not itself implement those controls. These service-level properties appear before the Section 3.4 cutoff; detailed TCP control algorithms are outside this midterm scope.

#### Q2(4) — Selective Repeat: safe sequence-number window

In scope

**B: 16 packets.** Five bits provide $M=2^5=32$ sequence numbers. With equal sender and receiver windows $W$, SR requires enough sequence space for both a current window and the preceding window of possible duplicates:

$$
2W\le M,\qquad W_{\max}=\frac{32}{2}=16.
$$

A larger window lets an old retransmission after sequence-number wraparound appear to be new data. The limit is half the sequence space, not the largest representable sequence number.

Week7-Transport(1).pdf, physical PDF pp. 44–48: SR and sequence-number ambiguity.

#### Q2(5) — TCP cumulative byte acknowledgment — outside scope

Beyond section 3.4

**Outside scope: detailed Transmission Control Protocol (TCP) byte numbering is in the later TCP section.** Reference answer: **D, 160.** The segments contain bytes 92–99, 100–119, and 120–159. An acknowledgment (ACK) gives the next expected byte, so $\mathrm{ACK}=120+40=160$. The stated absence of SYN (synchronize) and FIN (finish) flags avoids an extra sequence-space contribution from those control flags.

#### Q2(6) — Stop-and-wait: find packet length from utilization

In scope

**B: 400 bytes.** Let $x=L/R$ be the packet transmission time. The sender transmits for $x$ in a cycle lasting $x+2d$:

$$
U=\frac{L/R}{L/R+2d},\qquad L=\frac{U}{1-U}(2d)R.
$$

$$
L=\frac{0.4}{0.6}\times0.006\,\mathrm{s}\times800000\,\mathrm{bit/s}=3200\,\mathrm{bit}=400\,\mathrm{bytes}.
$$

Check: transmission takes 4 ms, round-trip propagation takes 6 ms, and $4/(4+6)=0.4$. Round-trip time (RTT) here excludes the data serialization already counted separately. Convert bits to bytes by dividing by 8.

Week7-Transport(1).pdf, physical PDF pp. 33–36: stop-and-wait performance.

#### Q3(1) — Definition of a protocol

In scope

**(1) The format and order of messages exchanged between network entities. (2) The actions taken when messages are sent or received, or when other events occur.** A complete answer specifies both the messages and what participants do in response; listing message formats alone is incomplete.

Week1-Introduction.pdf, physical PDF page 38.

#### Q3(2) — Encapsulation data units

In scope

**Message; segment; datagram; frame.** These are the generic protocol data unit (PDU) names in the lecture diagram, in the requested top-to-bottom order. In a more specific discussion, UDP data is also called a UDP datagram; preserve the generic terminology requested by this question.

Week2-Introduction 3.pdf, physical PDF page 41.

#### Q3(3) — Transports used by DNS and SMTP

In scope

**UDP; TCP.** A small conventional Domain Name System (DNS) query usually uses User Datagram Protocol (UDP). Simple Mail Transfer Protocol (SMTP) uses Transmission Control Protocol (TCP). DNS also supports TCP, so preserve the question's restriction to a small conventional query.

#### Q3(4) — Mail submission and access

In scope

| Operation | Traditional client | Webmail browser |
| --- | --- | --- |
| (a) Submit mail | SMTP | HTTP |
| (b) Access received mail | POP3 or IMAP | HTTP |

Simple Mail Transfer Protocol (SMTP) transfers mail; Post Office Protocol Version 3 (POP3) and Internet Message Access Protocol (IMAP) provide mail access; Hypertext Transfer Protocol (HTTP) connects a browser to webmail. Mail-server-to-mail-server transfer uses SMTP in both models. Identify which two entities communicate before choosing the protocol.

Week4-Application(1).pdf, physical PDF pages 43 and 47.

#### Q3(5) — Reliable-transfer mechanisms

In scope

**(a) Checksum. (b) Acknowledgment (ACK). (c) Timeout and retransmission.** Reliable data transfer (rdt) uses a checksum to detect errors and feedback to report successful reception. If the expected ACK does not arrive, the sender's timer expires and it retransmits. A sequence number lets the receiver recognize a retransmitted duplicate and avoid delivering it twice. A checksum alone does not recover lost packets.

#### Q3(6) — Adaptive HTTP streaming

In scope

**DASH: Dynamic Adaptive Streaming over HTTP.** The server stores chunks encoded at several rates. The client consults a manifest, measures available bandwidth, and requests an appropriate encoded version for each chunk. It can change the chosen rate as conditions change. HTTP stands for Hypertext Transfer Protocol.

Week5-Application.pdf, physical PDF page 52.

#### Q3(7) — CDN placement strategies

In scope

**Enter deep; bring home.** A content distribution network (CDN) stores and serves copies at distributed sites. Enter deep places servers inside many access networks, close to users. Bring home places fewer, larger clusters at Internet exchange points (IXPs). Compare where servers are placed and how many sites are used.

Week5-Application.pdf, physical PDF page 57.

#### Q3(8) — Count UDP and TCP server sockets

In scope

**UDP: $1$. TCP: $n+1$.** In the stated User Datagram Protocol (UDP) model, one socket bound to the same local Internet Protocol (IP) address and port can receive datagrams from all clients. The Transmission Control Protocol (TCP) server has one listening socket plus a separate accepted connection socket for each of its $n$ established connections. Count the listener as well as the accepted sockets.

#### Q3(9) — Congestion control and flow control: scope boundary

Partly in scope

**Congestion control reduces the sender's rate when the network is overloaded. Flow control limits the sender to protect the receiver's receive buffer.** They address different constraints: the network and the receiving endpoint.

**Scope:** the pre-cutoff slides explicitly include the congestion-control service description and name flow control. Keep that overview. Detailed receive-window operation and TCP window calculations belong to the later TCP section and are not added to this midterm. The supplied key discusses the receiver-advertised window; that detail is outside the required review here.

Week3-Application(1).pdf, physical PDF page 35; Week6-Transport.pdf, physical PDF page 32 (service overview only).

#### Q4(1) — Store-and-forward with unequal links: part 1

In scope

**120 ms.** Use decimal units: $L=1500\times8=12000\,\mathrm{bit}$, and $6000/1500=4$ packets. The link transmission times are 24, 12 and 6 ms. At each switch, the next transmission starts only after both packet preparation and link availability:

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

Add that link’s transmission time, then its propagation time to obtain the next full-packet arrival. All entries below are in milliseconds; intervals show transmission, excluding propagation.

| Packet | Link 1 sends | Link 2 sends | Link 3 sends | B receives all bits |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 26–38 | 40–46 | 48 |
| 2 | 24–48 | 50–62 | 64–70 | 72 |
| 3 | 48–72 | 74–86 | 88–94 | 96 |
| 4 | 72–96 | 98–110 | 112–118 | 120 |

$$
T_{\mathrm{first}}=24+12+6+3\times2=48\,\mathrm{ms}.
$$

$$
T=48+(4-1)\times24=120\,\mathrm{ms}.
$$

The first link is the bottleneck. The schedule confirms a 24 ms interval between later completions.

The equal-rate formula cannot be substituted directly. Multiplying one packet’s full path time by four would discard the pipeline overlap. The recalled version uses 3 ms propagation per link; the 2021 Fall-based version uses 2 ms, so their answers differ by 3 ms.

Week1-Introduction.pdf physical PDF p. 64; Week2-Introduction 3.pdf physical PDF pp. 21–28: store-and-forward and delay.

#### Q4(2) — Store-and-forward with unequal links: part 2

In scope

**234 ms.** Use decimal units: $L=1500\times8=12000\,\mathrm{bit}$, and $6000/1500=4$ packets. The link transmission times are 24, 48 and 6 ms. At each switch, the next transmission starts only after both packet preparation and link availability:

$$
t_{\mathrm{start}}=\max(t_{\mathrm{full\ arrival}}+d_{\mathrm{proc}},\ t_{\mathrm{previous\ transmission\ end}}).
$$

Add that link’s transmission time, then its propagation time to obtain the next full-packet arrival. All entries below are in milliseconds; intervals show transmission, excluding propagation.

| Packet | Link 1 sends | Link 2 sends | Link 3 sends | B receives all bits |
| --- | --- | --- | --- | --- |
| 1 | 0–24 | 29–77 | 82–88 | 90 |
| 2 | 24–48 | 77–125 | 130–136 | 138 |
| 3 | 48–72 | 125–173 | 178–184 | 186 |
| 4 | 72–96 | 173–221 | 226–232 | 234 |

$$
T_{\mathrm{first}}=24+48+6+3\times2+2\times3=90\,\mathrm{ms}.
$$

$$
T=90+(4-1)\times48=234\,\mathrm{ms}.
$$

The middle link is the bottleneck. In this particular model its 48 ms transmission time exceeds the other link and processing times, and preparation overlaps earlier transmissions; the schedule confirms a 48 ms completion interval.

The equal-rate formula cannot be substituted directly. Multiplying one packet’s full path time by four would discard the pipeline overlap. The recalled version uses 3 ms propagation per link; the 2021 Fall-based version uses 2 ms, so their answers differ by 3 ms.

Week1-Introduction.pdf physical PDF p. 64; Week2-Introduction 3.pdf physical PDF pp. 21–28: store-and-forward and delay.

#### Q5(1) — Client-server file distribution

In scope

The server must upload $N$ copies, and every client must download one full copy. These give independent lower bounds:

$$
\frac{NF}{u_s}=\frac{1000\times30\times10^9}{30\times10^6}=1000000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=\frac{30\times10^9}{2\times10^6}=15000\,\mathrm{s}.
$$

$$
D_{\mathrm{CS}}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}=1000000\,\mathrm{s}\approx277.78\,\mathrm{h}.
$$

The server upload is limiting. Under the ideal model, give each of the 1000 clients 0.03 Mbit/s, well below its 2 Mbit/s download limit; all finish in 1,000,000 s. Peer upload is unused in this model. The file is already measured in bits, so no multiplication by 8 is needed.

Week5-Application.pdf, physical PDF pp. 33–37: file-distribution bounds.

#### Q5(2) — Peer-to-peer file distribution

In scope

Three independent requirements give three lower bounds: the server uploads at least one complete copy; every peer downloads a copy; and server plus peers upload $NF$ bits in total.

$$
\frac{F}{u_s}=1000\,\mathrm{s},\qquad \frac{F}{d_{\min}}=15000\,\mathrm{s}.
$$

$$
u_s+\sum_{i=1}^{N}u_i=30+1000\times0.3=330\,\mathrm{Mbit/s}.
$$

$$
\frac{NF}{u_s+\sum_i u_i}=\frac{1000\times30\times10^9}{330\times10^6}\approx90909.09\,\mathrm{s}.
$$

$$
D_{\mathrm{P2P}}=\max\left\{\frac{F}{u_s},\frac{F}{d_{\min}},\frac{NF}{u_s+\sum_i u_i}\right\}\approx90909.1\,\mathrm{s}\approx25.25\,\mathrm{h}.
$$

The aggregate upload bound dominates. These bounds are attainable in the stated ideal fluid model; real packet scheduling, protocol overhead and peers leaving can increase the time. Add upload capacities in the denominator; each peer’s download rate gives a separate bound.

Week5-Application.pdf, physical PDF pp. 33–37: file-distribution bounds.

#### Q6 — Empty-cache DNS followed by one HTTP object

In scope

**50 ms.** The three external DNS exchanges are sequential, costing $3\times10=30\,\mathrm{ms}$. A new Transmission Control Protocol (TCP) connection costs one web RTT; the HTTP request and object response cost one more web RTT under the stated negligible-transmission model.

| Stage | Duration | Completion from click |
| --- | --- | --- |
| Root query | 10 ms | 10 ms |
| .com TLD query | 10 ms | 20 ms |
| Authoritative query | 10 ms | 30 ms |
| TCP connection setup | 10 ms | 40 ms |
| HTTP request and object response | 10 ms | 50 ms |

$$
T=T_{\mathrm{DNS}}+T_{\mathrm{HTTP}}=3(10)+2(10)=50\,\mathrm{ms}.
$$

The local recursive request does not add another RTT here because local-LAN delay is explicitly ignored. “Recursive from H” and “iterative from the resolver” describe different legs. No embedded objects require extra exchanges. A DNS cache hit or an already open connection would change the initial conditions.

Week3-Application(1).pdf, physical PDF pp. 50–53: HTTP timing; Week4-Application(1).pdf, physical PDF pp. 57, 61–64: DNS hierarchy and queries.

#### Q7 — Historical extension: simplified TCP Reno growth

Beyond section 3.4

**Optional reference only.** (1) Slow-start growth is rounds 1–6 and 23–26: the plotted values are $1,2,4,8,16,32$ and $1,2,4,8$. (2) Congestion-avoidance growth is rounds 6–16 and 17–22, adding 1 per round. Round 6 is a shared endpoint of growth intervals, not two rules applied simultaneously. (3) Three duplicate ACKs follow round 16, because the window drops from 42 to 21 rather than to 1. (4) $ssthresh=42/2=21\,\mathrm{MSS}$ during round 18.

The later drop from 26 to 1 follows a timeout after round 22; its new threshold is $26/2=13$. These statements use the normalized curve in this completed practice edition. Keep the detailed Reno model in the backup material.

#### Q8 — Full GBN and SR timelines with periodic ACK loss

In scope

#### GBN: cumulative ACKs cover lost ACKs

In the following tables, Dk means data packet k; R marks a retransmission; * marks a lost ACK. Times are the abstract units in the question.

| Time | ACK arrives at A | A sends data | B sends ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | D6 | ACK5* |
| 7 | — | — | ACK6 |
| 8 | ACK6 | — | — |

ACK2 sent at 3 is lost, but ACK3 arriving at 5 cumulatively confirms packets 0–3. ACK5 sent at 6 is lost, but ACK6 arriving at 8 covers it. Advancing ACKs keep restarting the timer before expiry. B receives all data at 7; A confirms completion at $t=8$. There are **7 data transmissions, 7 ACK transmissions and 0 retransmissions**, counting lost ACKs as transmissions.

#### SR: individually lost ACKs require individually timed retries

| Time | ACK arrives at A | A sends data | B sends ACK |
| --- | --- | --- | --- |
| 0 | — | D0 | — |
| 1 | — | D1 | ACK0 |
| 2 | ACK0 | D2 | ACK1 |
| 3 | ACK1 | D3 | ACK2* |
| 4 | — | D4 | ACK3 |
| 5 | ACK3 | D5 | ACK4 |
| 6 | ACK4 | — | ACK5* |
| 7 | — | D2R | — |
| 8 | — | — | ACK2 |
| 9 | ACK2 | D6 | — |
| 10 | — | D5R | ACK6 |
| 11 | ACK6 | — | ACK5 |
| 12 | ACK5 | — | — |

At 6, A has individual ACKs for 0, 1, 3 and 4, but not 2. Its base remains 2 and its sender window is [2,5], so packet 6 cannot be sent. Packet 2, first sent at 2, times out at $2+5=7$. B receives the duplicate at 8 and re-ACKs it without another delivery. ACK2 reaches A at 9, allowing its base to advance past already ACKed 3 and 4, and A sends packet 6.

Packet 5, first sent at 5, times out at $5+5=10$. A retransmits 5 at 10. ACK6 arrives at 11 but does not acknowledge 5; A waits until ACK5 arrives at 12. B receives all original data by 10; A confirms completion at $t=12$. There are **9 data transmissions, 9 ACK transmissions and 2 retransmissions (2 and 5)**.

SR receiver windows accept the original packets in order. The later duplicates 2 and 5 fall in the preceding receive window and are re-ACKed. Never replace SR’s missing ACK2 with ACK3, and never treat the time B receives all data as the time A knows completion. Loss time and event priority follow this question’s explicit conventions.

Week7-Transport(1).pdf, physical PDF pp. 38–41 (GBN) and 44–49 (SR and comparison).
