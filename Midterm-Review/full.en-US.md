# CS305 midterm: detailed review

**Terminology for this document.** Internet Protocol (IP); Transmission Control Protocol (TCP); User Datagram Protocol (UDP); Hypertext Transfer Protocol (HTTP); Domain Name System (DNS); Round-Trip Time (RTT); acknowledgment (ACK); negative acknowledgment (NAK); reliable data transfer (rdt); peer-to-peer (P2P); Frequency Division Multiplexing (FDM); Time Division Multiplexing (TDM); Content Distribution Network (CDN); Portable Document Format (PDF).

**Further terms.** Go-Back-N (GBN); Selective Repeat (SR); Simple Mail Transfer Protocol (SMTP); Post Office Protocol version 3 (POP3); Internet Message Access Protocol (IMAP); Dynamic Adaptive Streaming over HTTP (DASH); Open Systems Interconnection (OSI); carriage return and line feed (CRLF); time to live (TTL); Transport Layer Security (TLS). DNS record labels include A (address), NS (name server), CNAME (canonical name) and MX (mail exchange). GET and HEAD are HTTP method names; A1 and A2 refer to this semester's written assignments 1 and 2.

**QUIC naming.** Week 4 PDF p.19 calls it “Quick UDP Internet Connections”, a historical expansion. In the current [RFC 9000, Section 1.2](https://www.rfc-editor.org/rfc/rfc9000.html#section-1.2), QUIC is the protocol's name rather than an acronym; use the lecture wording when identifying its course terminology.

The latest exam notice specifies Monday of Week 9 during course time, covering **up to and including Section 3.4, principles of reliable data transfer**. Week 7 PDF physical pp.5–49 contain the reliable-transfer material; p.50 is a chapter roadmap and p.51 begins the Section 3.5 TCP details. Sections 3.5–3.7 and later chapters are outside the stated cutoff. TCP versus UDP service comparisons and TCP socket/demultiplexing concepts already taught in the application layer and Section 3.2 remain relevant. Assignment 2 Q1 and the GBN/SR portions of Q2 fall within this boundary; the TCP-specific portion of Q2 and Q3–Q6 are outside it.

## 1. Introduction

### Internet and protocol

The Internet is a **network of networks**, interconnecting end systems through access networks and a core of packet switches. Both clients and application servers are end systems; a Web server is therefore an end system (Week1-Introduction.pdf, PDF physical pp.33 and 43). A protocol defines the syntax and order of messages and the actions on send, receipt or other events. A service view asks what the infrastructure offers an application; a structural view asks how hosts, links and switches realize it (Week 1 pp.28–38). Routing selects paths; forwarding moves a packet from an incoming to an appropriate outgoing interface (Week 1 pp.60–63). The layered overview introduces functions of lower layers without implying the full lower-layer chapters are examinable.

### Sharing and performance

Packet switching allocates capacity on demand; store-and-forward requires a switch to receive the full packet before retransmission. Circuit switching reserves resources on each link for a connection. Frequency Division Multiplexing (FDM) partitions frequency bands; Time Division Multiplexing (TDM) assigns repeating slots. A circuit's slot rate and its long-term average rate need not match (Week 1 pp.59–69; Week 2 pp.3–8; A1 Q2).

**Packet-switching overhead.** Each packet’s header consumes link capacity, and devices process packets individually. These are packet-switching overheads. This follows from encapsulation and nodal processing (Week2-Introduction 3.pdf, PDF physical pp.21 and 41) and answers the supplied recalled Q2(1) / 21fall Q2(2).

For packet length L bits, rate R bits/s, distance d and propagation speed s, d_trans=L/R and d_prop=d/s. Processing and queueing add to these. For one packet across N equal-rate store-and-forward links with zero other delays, total is NL/R. For P equal-size packets continuously sent, the first takes N transmission intervals and each subsequent packet adds one: (N+P−1)L/R. Different rates, propagation or spacing require a separate timeline (Week 1 p.64; Week 2 pp.21–28; A1 Q4).

**Unequal-rate store-and-forward method.** For each packet on each outgoing link, let $t_{\mathrm{ready}}$ be when the whole packet has arrived and all required processing has completed, and let $t_{\mathrm{prev\ end}}$ be the previous packet’s transmission end on that same outgoing link. Then $t_{\mathrm{start}}=\max(t_{\mathrm{ready}},t_{\mathrm{prev\ end}})$. Add $L/R$ for this transmission and the link’s propagation delay to obtain the next whole-packet arrival. If processing starts immediately after whole-packet arrival and may overlap an earlier packet’s transmission, then $t_{\mathrm{ready}}=t_{\mathrm{arrival}}+d_{\mathrm{proc}}$. Follow the question’s processing model. This retains pipeline overlap and works when the equal-rate shortcut does not apply (Week2-Introduction 3.pdf, PDF physical pp.21–28; supplied [recalled Q4](interactive/midterm-recalled.html#recall-q4-1-question) and [21fall Q4](interactive/midterm-21fall.html#21fall-q4-1-question)).

**Adapted from A1 Q4(i):** three links each transmit in 6 ms, propagation times are 20, 16, and 4 ms, and two switches together process for 6 ms. With store-and-forward and no queueing, add 3×6+20+16+4+6=64 ms. Packet transmission and propagation are distinct; do not use link rate as propagation speed.

**Adapted from A1 Q5:** N equal packets arrive simultaneously to an idle link. The first waits zero and packet k waits (k−1)L/R, so mean queueing is (N−1)L/(2R). It excludes the packet's own transmission. If identical batches arrive exactly one batch-service time apart, the queue empties at each boundary and the same mean applies. Altered arrival spacing can change the result. Finite buffers can cause loss; throughput is constrained by the bottleneck and shared capacity (Week 2 pp.25–33).

### Layers and security

The five-layer Internet stack is application → transport → network → link → physical. Counting upward from the bottom gives **physical (1), link (2), network (3), transport (4), application (5)**. Network-layer logical communication is host-to-host, transport-layer logical communication is process-to-process, and link-layer transfer is between neighboring nodes (Week2-Introduction 3.pdf, PDF physical p.40; Week6-Transport.pdf, PDF physical pp.26–32). A message is wrapped with a transport header as a segment, then a network header as a datagram, then link header as a frame; at the destination headers are interpreted and removed. Link headers change hop by hop, while end-to-end headers follow their protocol's scope. The Open Systems Interconnection (OSI) reference model adds presentation and session layers relative to this five-layer model (Week 2 pp.35–47; A1 Q1). Security concepts include malware, denial of service, sniffing, spoofing and authentication (Week 2 pp.49–55).

## 2. Application layer

### Application architecture and service selection

Client-server architecture uses a server that provides service to clients; peer-to-peer (P2P) peers can provide and request service, even in different roles in a single system. A socket is the application/transport interface. Address and port identify a destination process. Match application requirements for reliable transfer, throughput, timing and security to offered transport services. TCP supplies a reliable ordered byte stream; UDP supplies connectionless datagrams without such delivery guarantees. TCP alone does not encrypt or guarantee latency or throughput (Week 3 pp.23–37; A1 Q2(ii), Q3).

### HTTP and caching

A Web page comprises a base object and potentially embedded objects. HTTP request and response lines carry method, target, version or status; headers contain metadata, and a blank CRLF-separated line precedes an optional body. HTTP is stateless at the basic request level; cookies link requests to server-side state. The HTTP Host field names the target server and is not evidence of the client's address (Week 3 pp.43–47, 55–73; A1 Q6).

**Response bodies are conditional.** The diagram shows where a response body belongs when present. A HEAD response returns headers without a body, and `304 Not Modified` carries no object body because the cached copy can be reused. Thus “every HTTP response contains a body” is false (Week3-Application(1).pdf, PDF physical p.57; Week4-Application(1).pdf, PDF physical pp.9–10).

For nonpersistent HTTP, one connection per object incurs one RTT to establish TCP and one RTT for request/first response, plus object transmission and DNS time. Persistent HTTP reuses the connection. For A1 Q8 let D=ΣRTT_i for DNS and R=RTT₀. A single object needs D+2R; base plus eight objects serially with nonpersistent connections needs D+18R; five parallel object connections in two waves give D+6R. For persistent HTTP the answer is D+3R with pipelining, versus D+10R with serial request/response. The question does not specify pipelining: both require labeled assumptions. All ignore object transmission and other delays as stated (Week 3 pp.49–53; A1 Q8).

A cache hit avoids origin retrieval; a conditional GET validates a stored object and 304 permits reuse. Let request rate β and service time Δ=S/R for S bits at R bits/s. A1 Q7 supplies access delay Δ/(1−Δβ), valid when Δβ<1. With cache hit ratio h, model origin-bound rate as β(1−h); weight the miss path by 1−h when calculating mean response and account for hit delay if nonzero. In that problem S=850,000 bits, β=16/s, R=15 Mbit/s, origin delay 3 s and h=0.6; the simplified model yields about 3.607 s without cache and 1.236 s with cache, with local delay negligible. These values use the question's numbers over outdated diagram labels (Week 4 pp.3–10; A1 Q7).

HTTP/2 divides objects into frames and can interleave streams, reducing application-level head-of-line blocking; a lost TCP segment can still hold back byte delivery for multiple streams. HTTP/3 uses QUIC over UDP, with transport-like reliability and encryption handled in QUIC. These are lecture-level distinctions, not an assumption that UDP itself provides reliability (Week 4 pp.11–23).

### Mail and DNS

A sender's user agent submits mail to a server; SMTP transfers mail between servers. A receiving user accesses mail using POP3, IMAP or a Web interface. Distinguish sending/pushing from retrieval/pulling. IMAP can maintain server-side folders and state; POP3's download/delete policy depends on client mode (Week 4 pp.27–47).

**Identify the two communicating entities.** In the traditional-client model, submission from the sender’s user agent to its mail service and relay between mail servers use SMTP, which pushes mail over TCP. Retrieval by the recipient uses POP3 or IMAP. In webmail, both submission and access use HTTP between the browser and the mail service; mail-server-to-mail-server relay still uses SMTP. This is why SMTP is a push protocol, rather than the recipient’s mailbox-access protocol (Week4-Application(1).pdf, PDF physical pp.28, 31, 43–44 and 47).

DNS maps names and provides aliases and mail-server information through a distributed hierarchy. A resolver may ask a root server, then a top-level-domain server, then an authoritative server, depending on whether the request is iterative or recursive and whether cache entries are available. A maps host name to IPv4 address, NS identifies authoritative name server, CNAME points an alias to a canonical name, and MX identifies a mail server. TTL bounds cache lifetime under the model. DNS timing sums the RTTs specified for the actual query path; caching may remove lookups, and query concurrency cannot be assumed (Week 4 pp.49–74; Week 5 pp.3–29; A1 Q8).

**First server and usual transport.** The host normally asks its configured local DNS resolver first. A valid cache entry may answer the query there; on a miss, the resolver continues through the hierarchy. A small conventional DNS query normally uses UDP, with destination port 53; DNS also supports TCP. SMTP uses TCP. Keep the ordinary-small-query condition when answering the supplied transport-protocol fill-in (Week4-Application(1).pdf, PDF physical pp.28, 52 and 61–64).

### Distribution and streaming

For N clients and a file of F bits, the server must upload NF bits, so D≥NF/u_s; the slowest client must receive F bits, so D≥F/d_min. Under an ideal divisible-fluid model with adequate simultaneous upload allocation, D_CS=max(NF/u_s,F/d_min). For P2P the server must upload at least one copy, each client must download a copy, and total uploads must supply NF bits; D_P2P=max(F/u_s,F/d_min,NF/(u_s+Σu_i)) under ideal assumptions. A1 Q9 asks the client-server case only (Week 5 pp.33–36). BitTorrent divides files into chunks and uses rarest-first requests and upload reciprocity plus optimistic unchoking (Week 5 pp.39–42).

Streaming buffers content to absorb variable delay; DASH lets a client select segment representations based on observed conditions. CDNs keep replicated content across clusters and select where the client should retrieve it; closest in geography alone does not guarantee the lowest delay (Week 5 pp.44–62).

### CDN server placement: enter deep and bring home

A Content Distribution Network (CDN) stores and serves multiple copies of content at geographically distributed sites so that many users can retrieve it from distributed servers. The course asks two separate questions: where to place the servers, and which server a particular client should use. The following names answer the placement question (`Week5-Application.pdf`, PDF physical p.57; repeated in `Week6-Transport.pdf`, PDF physical p.4).

| Strategy | Server location | Deployment pattern |
| --- | --- | --- |
| **Enter deep** | Inside many access networks of Internet Service Providers (ISPs), close to users | Many distributed server locations |
| **Bring home** | At Internet Exchange Points (IXPs), outside ISPs in the lecture's comparison | Fewer, larger clusters |

**How to answer the supplied question.** “Name the two CDN server-placement strategies taught in the lectures.” Answer: **enter deep and bring home**. To explain the difference: enter deep places many CDN servers inside access networks near users; bring home places fewer, larger clusters at IXPs. The [recalled study edition Q3(4), PDF physical p.3](interactive/midterm-recalled.html#recall-q3-4-question) and [21fall-based edition Q3(7), PDF physical p.5](interactive/midterm-21fall.html#21fall-q3-7-question) ask this directly. They are completed/adapted practice editions, with original-exam authenticity unverified.

**Keep the decisions distinct.** Placement determines where replicas and servers are installed. DNS-assisted server selection directs a client to an appropriate server; caching stores or reuses a copy. For this question, give the two placement names and their locations. The number of historical example sites and company names on the slide are examples rather than part of the two strategy names.

## 3. Transport through reliable data transfer

Transport offers process-to-process delivery; multiplexing collects application data and demultiplexing uses addresses and ports to deliver to sockets. In the lecture model, UDP uses destination IP and port; a TCP connection uses source and destination IP addresses and ports (Week 6 pp.26–53). UDP is connectionless; its 8-byte header carries source port, destination port, length and checksum (pp.55–61). The application-layer comparison of TCP's reliable ordered stream and UDP's datagram service remains relevant.

**Socket counts in the lecture server model.** One UDP server socket bound to one local IP address and port can receive from $n$ clients. A TCP server with $n$ accepted connections and one welcoming/listening socket has $n+1$ sockets. Count accepted connection sockets and the listener separately; the statement assumes the specified single local UDP endpoint (Week6-Transport.pdf, PDF physical pp.20, 46 and 50; supplied [21fall Q3(8)](interactive/midterm-21fall.html#21fall-q3-8-question)).

**Control-service overview and cutoff.** TCP is connection-oriented and provides flow and congestion control; UDP is connectionless and itself provides neither control. Congestion control throttles the sender when the network is overloaded; flow control limits the sender to protect the receiver’s receive buffer. The first concerns the network, the second the receiving endpoint. Week3-Application(1).pdf physical p.35 gives the congestion-control service goal, and Week6-Transport.pdf physical p.32 lists both services. Retain this short overview for the mixed historical fill-ins. Detailed advertised receive-window operation, TCP window calculations and Reno algorithms remain beyond the Section 3.4 cutoff.

One's-complement checksum sums fixed-width words with end-around carry and complements the result; the receiver sums data and checksum, expecting all ones. Some multi-bit errors cancel. Week 6 pp.62–67 use 16-bit words; A2 Q1 specifies 8-bit words, yielding `11010001`.

Reliable transfer uses checksums, sequence numbers, ACK/NAK, timers and retransmission. rdt1.0 assumes a reliable channel; rdt2.0 handles corruption; rdt2.1 handles corrupted feedback using sequence numbers; rdt2.2 uses ACKs without NAKs; rdt3.0 adds timeouts for loss (Week 7 pp.11–32). In the slide model with negligible ACK transmission and processing, stop-and-wait utilization is U=(L/R)/(RTT+L/R) (pp.33–34).

**Stop-and-wait assumptions and inverse calculation.** Assume no loss, a sender that always has data and sends the next packet immediately on ACK receipt, an immediate receiver ACK, and negligible ACK transmission, processing and queueing delays. Then $U=(L/R)/(\mathrm{RTT}+L/R)$, with RTT excluding the data serialization already counted separately. If $d$ is the one-way propagation delay, $\mathrm{RTT}=2d$. Rearranging for a target utilization gives $L=\frac{U}{1-U}R\,\mathrm{RTT}$, for $0<U<1$. With $R$ in bit/s and RTT in seconds, $L$ is in bits; divide by 8 to obtain bytes. For the supplied completed exercise, $R=800000\,\mathrm{bit/s}$, $d=3\,\mathrm{ms}$ and $U=0.4$ give 3200 bits, or 400 bytes (Week7-Transport(1).pdf, PDF physical pp.33–36; recalled Q2(3) / 21fall Q2(6)).

GBN accepts the next expected packet, uses cumulative ACKs and a timer for the oldest unacknowledged packet, and retransmits the outstanding window on timeout. SR individually acknowledges and buffers acceptable out-of-order packets and retransmits timed-out packets; for sequence space K and equal sender/receiver windows W, W≤K/2 (Week 7 pp.35–49; A2 Q2 GBN/SR portions). State window size, ACK conventions, losses and timing before counting transmissions.

**Complete historical timelines.** The [full recalled Q8 and solutions](interactive/midterm-recalled.html#recall-q8-question) and [full 21fall Q8 and solutions](interactive/midterm-21fall.html#21fall-q8-question) retain all seven-packet window, timer, ACK-loss and simultaneous-event rules, with complete GBN/SR timelines. Work under each question’s stated model.

## 4. Labs and examination boundary

The HTTP lab assignment exercises request parsing, status lines, CRLF, Content-Length and stream reads, which reinforce lecture concepts. Its one-request-per-connection rule is specific to that lab, not a general HTTP/1.1 rule. Exact Python code and tool commands are unconfirmed examination requirements. Assignment 2 Q2's TCP-specific part and Q3–Q6 are outside the Section 3.4 cutoff. Past papers can suggest useful conceptual practice but do not establish this semester's rules or range.


## 5. Additional worked examples and checks

The following examples are newly constructed explanations unless explicitly described as adapted. They illustrate the cited topic; their numbers are not quoted from a lecture or assignment. Physical page ranges identify the supporting course material.

### Packet forwarding, bottlenecks and queue load

**Intuition.** The source puts a packet's bits onto a link over time; the leading bits simultaneously propagate. A store-and-forward router waits for the last bit before transmitting that packet onward. A queue forms only when work waits for service. A route determines where to send; a forwarding table implements a local choice (Week 1 pp.60–66; Week 2 pp.20–28).

**Example.** One 12,000-bit packet crosses two 3 Mbit/s links, each 600 km long at 2×10⁸ m/s propagation speed. With store-and-forward, negligible processing and queueing, each transmission takes 4 ms, each propagation takes 3 ms, total 14 ms. A 3 Mbit/s path is the upper bound on steady throughput for this flow if no other bottleneck or sharing applies. Convert 600 km to 600,000 m; 12,000/(3×10⁶) gives seconds.

**Check.** On a single 10 Mbit/s link, 1,000-byte packets arriving on average at 1,000/s offer 8 Mbit/s, hence traffic intensity 0.8. Actual queueing requires an arrival/service model and cannot be derived from utilization alone. When sustained offered load exceeds capacity, an ideal infinite queue grows without bound; at exactly 1 the behavior depends on arrival and service assumptions. Burstiness may cause loss even below 1 with finite buffers (Week 2 pp.25–27).

### Circuit, multiplexing and layers

**Example.** A 12 Mbit/s link divided into four equal TDM slots allocates each active circuit a long-run average of 3 Mbit/s if there is no overhead. During its slot the link itself transmits at 12 Mbit/s; an unused slot is reserved but wasted. An FDM scheme allocates nonoverlapping frequency bands; converting bandwidth in hertz to bit rate requires a specified modulation/coding relationship and cannot be inferred merely from the number of hertz (Week 1 pp.68–69; Week 2 pp.3–8; A1 Q2).

**Layer check.** A browser message may become a TCP segment, IP datagram and link frame. At a router, the incoming link frame is processed, the IP datagram is forwarded, and a new outgoing link frame is formed. Port numbers belong to transport, not the IP address; the physical layer carries bits. A router's forwarding operation is not the same as an application endpoint consuming the message (Week 2 pp.40–46; A1 Q1).

### HTTP message reading and persistent connections

**Example.** For `GET /index.html HTTP/1.1` and `Host: example.org`, the target is `http://example.org/index.html` if the request uses plain HTTP and no alternative port is specified; the request line gives method, path and version. `Host` is the destination name, not the client address. A `200 OK` status indicates a successful response; `304 Not Modified` indicates a conditional request can use its cached representation; `404 Not Found` indicates the requested resource was not found. The message's body begins after the empty line. The precise body length depends on the framing rules and headers; a TCP read need not correspond to one complete HTTP message (Week 3 pp.55–62; Week 4 pp.9–10; HTTP lab assignment).

**Timing check.** An isolated object over a new nonpersistent TCP connection has 1 RTT for TCP setup + 1 RTT for request and first response + object transmission. For N independent objects on one server, no parallel connections, and no reuse, the RTT part is 2N RTT; add DNS lookup only once if the same resolved address is reused. This model omits DNS caching differences, TLS setup, server processing, packet loss and overlapping transmissions. Persistent HTTP can reuse a connection; whether multiple requests are pipelined changes the result (Week 3 pp.49–53; A1 Q8).

### Cache and conditional requests

**Example.** Suppose 100 requests/s, a 30% hit ratio, and each miss downloads an 80,000-bit object through a 10 Mbit/s access link. Under the fixed-size model, miss rate is 70/s, service time Δ=0.008 s, and access utilization 0.56. If the problem supplies Δ/(1−Δβ), the mean access time of a miss is 0.008/(1−0.56)≈0.0182 s. Multiply by the 70% miss fraction only when averaging across all requests, and add hit and origin delays as specified. For βΔ≥1 this formula is outside its stable domain. Cache hit means serve from cache; conditional GET is a validation request and may still consume network time (Week 4 pp.3–10; A1 Q7).

### Mail and DNS traces

**Example.** Alice composes email in a user agent, which submits it to her mail server; SMTP transfers it to Bob's mail server. Bob retrieves or views it through IMAP, POP3 or Web mail. The mail-server-to-mail-server transfer is a push; retrieving from a mailbox is a pull. Message header fields such as `To:` are part of mail format, distinct from the SMTP envelope command `RCPT TO:` (Week 4 pp.27–46).

**Example.** With no cached records, a local resolver obtains a referral from a root server to a top-level-domain server, then a referral to the authoritative server, then an A record. In an iterative trace, each contacted server can return a referral for the resolver to follow. In a recursive trace, the contacted server is asked to resolve on the requester's behalf; practical recursion policy may restrict which servers perform it. If the three sequential exchanges cost 8, 12 and 20 ms, the DNS portion is 40 ms; add subsequent HTTP timing separately. If cache supplies the answer, the path and duration change. A CNAME target may itself require further resolution; an NS record identifies a name server and may require an address record to contact it (Week 4 pp.55–70; Week 5 pp.9–25; A1 Q8).

### Peer distribution, DASH and CDN

**Example.** A server sends a 120 Mbit file to four clients. Its upload is 40 Mbit/s and every client can download at least 20 Mbit/s. The server must supply 480 Mbit, requiring at least 12 s; each client requires at least 6 s. The ideal client-server distribution time is max(12,6)=12 s if the server can divide capacity among clients and the network has no other bottleneck. Do not count peer uploads for this client-server question (Week 5 pp.33–36; A1 Q9).

**Interpretation.** Video playback consumes buffered data over time. The buffer shrinks when playback consumes faster than download and can underflow; DASH lets the client select a lower or higher bitrate representation for future segments. A CDN places replicas in multiple clusters, while a selection mechanism directs clients to a cluster. Client-to-cluster throughput, load and placement influence selection; caching is not equivalent to infinitely fast delivery (Week 5 pp.44–62).

### Error detection and reliability

**Checksum example.** For 8-bit words `11110000` and `00110011`, ordinary addition gives `1 00100011`. Wrap the carry to obtain `00100100`; complement gives checksum `11011011`. The receiver adds these three words with end-around carry and obtains `11111111`. This example uses the same 8-bit arithmetic as A2 Q1. A 16-bit protocol checksum requires 16-bit words instead; end-around carry is not discarded.

**Additional reliability example.** With sufficient sender window, send packets 0, 1, 2, 3 and assume 1 is lost and all other packets and ACKs arrive. Under a GBN model that rejects out-of-order packets, the receiver accepts 0, rejects 2 and 3, and the sender retransmits 1–3 after timeout. Under SR with buffering and individual ACKs, it retains 2 and 3 and only packet 1 needs retransmission. Packet sequence labels in this generic reliability example identify packets; state the numbering convention. State whether ACK loss, retransmission loss, duplicate ACKs, or delayed ACKs are present before counting events (A2 Q2).

## 6. Newly available transport lectures

### Application recap and sockets

Week 6 pp.3–9 continues CDN operation and cluster selection. Its pp.11–23 describe client/server socket interaction: UDP sends datagrams to an addressed socket without a connection handshake; a TCP server listens and accepts a connection and peers exchange an ordered byte stream. Stream reads can split or combine application writes, so applications need message framing. Specific programming implementation and commands are not established as examinable by the announcement.

### Services, demultiplexing and UDP

Transport communication is between application processes on hosts. Multiplexing obtains data from sockets and adds headers; demultiplexing uses destination information to select a receiver socket. In the lecture example, UDP demultiplexing uses destination IP address and destination port (Week 6 p.46). TCP uses source IP, source port, destination IP and destination port to identify a connection (p.50); different remote peers can therefore reach different connection sockets on one listening port. UDP header fields are source port, destination port, length and checksum; the header is 8 bytes. UDP itself does not guarantee delivery, ordering or congestion/flow control (Week 6 pp.26–67).

**Constructed example:** two UDP datagrams with different source addresses but the same destination IP and port reach the same receiving socket in the lecture model. Two established TCP connections with the same server endpoint but different client source endpoints have distinct four-tuples. Binding options and platform behavior can add details not specified by this model.

### Reliable-transfer design and pipeline

Week 7 pp.11–32 progresses from rdt1.0 over a reliable channel, to rdt2.0 with checksum/ACK/NAK, to rdt2.1 with sequence numbers for corrupted feedback, to NAK-free rdt2.2 and rdt3.0 with loss and a timer. A duplicate resulting from lost feedback must not be delivered twice. Stop-and-wait sends one packet and waits for acknowledgment; for the slide's model, U=(L/R)/(RTT+L/R), with negligible ACK size and processing. For L=8,000 bits, R=1 Gbit/s and RTT=30 ms, L/R=0.008 ms and U≈0.000267 (Week 7 pp.33–34). A pipeline increases utilization until the sender/link or other limit saturates; do not report utilization above 1 (pp.35–36).

GBN uses cumulative acknowledgment and one timer for the oldest unacknowledged packet; on timeout it retransmits the unacknowledged window, while the lecture receiver discards out-of-order arrivals (pp.37–42). SR acknowledges and buffers acceptable packets individually, using per-packet timers and retransmitting the timed-out packet; with sequence-space size K and same-size sender/receiver windows W, the slide requires W≤K/2 to avoid old/new ambiguity (pp.44–48). **Example:** K=8 allows W at most 4, not 5. Actual sequence labels and ACK conventions must follow each problem.
