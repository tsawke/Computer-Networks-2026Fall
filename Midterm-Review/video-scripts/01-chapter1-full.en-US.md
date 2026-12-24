# Chapter 1 Narration Script: Exam-Focused Review

The prose is ready to read aloud. Bracketed source notes and preparation notes are not spoken. Page numbers refer to physical PDF pages. This version follows the current assignments and supplied historical practice; giving a topic less time does not establish that it cannot be examined. The series covers the course up to and including section 3.4, Principles of Reliable Data Transfer.

## Opening

Hello guys, here is Felix. In this video, we're going over Computer Networks.

At a basic level, this course asks: when we click Send on a computer, how does the message reach another device? What does it pass through, and which protocols allow all these devices to work together?

The next few videos will follow the midterm scope of CS305, Computer Networks, at Southern University of Science and Technology. We'll start with network fundamentals, move through the application layer, and cover the transport layer up to section 3.4, Principles of Reliable Data Transfer. The material comes mainly from the lecture and lab slides, together with the assignments.

Before we start, a quick disclaimer. This is my own understanding. Making these videos helps me review, and it gives you another option if you'd rather go through the main ideas before reading every slide. The focus is exam preparation and review, with enough explanation to understand the concepts and calculations.

I can't guarantee perfect accuracy or complete midterm coverage, so check the original slides and the instructor's guidance. If you notice an error or something missing, please point it out in the comments.

All right, here we go!

## 1. Networks and Protocols

[Sources: Week 1, pages 31 and 38; 2021 Fall-based practice, Q1(1), Q1(8) and Q3(1), physical PDF pages 1 and 4.]

Let me start with a few definitions. The Internet is a network of networks. End systems, also called hosts, run applications at the network edge. Servers are end systems too. A host reaches a router through an access network, and these networks connect to other networks. A link connects two nodes for the current hop and carries data between them. A router is an intermediate device that forwards packets onto the next link.

Connecting the devices is one part of the problem. They also need shared rules for interpreting messages and deciding what to do with them. That's what a protocol provides: the format and order of exchanged messages, and the actions taken when messages are sent or received, or when other events occur. A question may group format and order together, but keep all these parts in your answer.

Then distinguish routing from forwarding. Routing concerns the path from source to destination. Forwarding is the local action at the current router: use the forwarding table to send an arriving packet to the appropriate output interface. One concerns the path; the other concerns the current hop.

## 2. Switching

[Sources: Assignment 1 Q2(i); Week 1, pages 64–69; recalled midterm practice, Q2(1), physical PDF page 2.]

First, what problem is switching solving? Two hosts usually communicate through several links and intermediate nodes. Data has to move from one link to the next. Switching organizes that movement between incoming and outgoing links at intermediate nodes. Since many communications also share those links, we need a way to allocate their capacity.

The course compares two approaches: packet switching and circuit switching. Packet switching divides a message into packets and shares link capacity on demand. Here we use store-and-forward: an intermediate device receives the whole current packet before sending it on the next link. If the output is busy, the packet waits. If the finite buffer fills up, later packets may be dropped.

Packet switching also has overhead. Each packet carries a header, and devices process packets individually. If a question asks about its costs, include these alongside queueing.

Circuit switching reserves resources along the path before communication begins. Once the circuit is established, it has a predictable capacity share. Setup takes time, and reserved capacity can sit idle when it isn't being used.

Now let's define multiplexing. Several circuits can share one physical link, with each circuit getting part of its resources. They don't each need a separate physical cable. The course shows two ways to divide these reserved resources.

First is Frequency Division Multiplexing, or FDM. Frequency describes how quickly a signal oscillates; a frequency band is a range of frequencies. FDM assigns different bands to different circuits, allowing them to transmit simultaneously on the same medium. The receiver distinguishes the bands to recover the required signal.

Then there's Time Division Multiplexing, or TDM. It divides time into short intervals called time slots and assigns them in a fixed, repeating order. For example, A gets a slot, then B, C and D, and the sequence repeats. A circuit's long-run capacity depends on its share of that time.

[Screen: compare the frequency bands and time axis on Week 2, physical PDF page 5. FDM separates simultaneous transmissions by frequency; TDM assigns fixed turns in time.]

Suppose the link rate is R, and each circuit gets one of m equal slots in every cycle. Ignoring overhead, its long-run average allocated rate is R divided by m. During its own slot, it still sends at R.

$$
R_{\mathrm{average}}=\frac{R}{m},\qquad R_{\mathrm{slot}}=R.
$$

For example, suppose the physical link runs at twelve megabits per second, and four circuits each get one equal slot per cycle. Each has one quarter of the time, so its average allocated rate is three megabits per second. During its slot, it sends at twelve megabits per second. We're ignoring overhead. These numbers describe allocated capacity; a circuit with no data for some of its slots sends less data on average.

$$
R=12\,\mathrm{Mbit/s},\quad m=4,\qquad R_{\mathrm{average}}=\frac{12}{4}=3\,\mathrm{Mbit/s},\quad R_{\mathrm{slot}}=12\,\mathrm{Mbit/s}.
$$

[This is a supplementary example of the rate distinction, not the original assignment's parameters.]

The TDM we're discussing reserves fixed, repeating slots for circuits. A slot may sit idle when its circuit has no data. Packet switching schedules capacity according to current demand. Both can share a link over time, but the resource allocation is different.

This is the comparison in Assignment 1 Q2(i). Adjacent FDM bands usually need a small gap to reduce interference. That unused frequency interval is a frequency guard band. TDM allocates capacity by time, so it can avoid those frequency gaps between circuits and is convenient for digital multiplexing.

TDM still needs synchronization: the sender and receiver must agree on the slot boundaries. It also has framing overhead to organize and identify the slot structure. Actual efficiency therefore depends on the implementation. The question doesn't supply those parameters, so make a qualitative comparison.

## 3. Delay, Pipelining and Queueing

[Sources: Assignment 1 Q4 and Q5; Week 2, pages 21–33; 2021 Fall-based practice, Q4, physical PDF page 6.]

Now let's look at where the time goes. Checking a packet and determining its output takes processing delay. Waiting for the output takes queueing delay. Putting the whole packet onto a link takes transmission delay. The signal's journey through the medium takes propagation delay.

$$
d_{\mathrm{nodal}}=d_{\mathrm{proc}}+d_{\mathrm{queue}}+\frac{L}{R}+\frac{d}{s}.
$$

For transmission, divide packet length L by link rate R. Use bits for L and bits per second for R. For propagation, divide distance d by propagation speed s. Convert bytes to bits by multiplying by eight, convert kilometers to meters where needed, and keep seconds and milliseconds consistent. A higher link rate lets the packet finish transmission sooner. A longer link increases propagation time. Keep the two durations separate.

Let's go straight to Assignment 1 Q4. A fifteen-hundred-byte packet crosses three links and two packet switches. Every link runs at two megabits per second. Propagation speed is two point five times ten to the eighth meters per second. The link lengths are five thousand, four thousand and one thousand kilometers. Each switch adds three milliseconds of processing. We use store-and-forward and ignore queueing, as the question states.

First count the contributions on the diagram: three transmissions, three propagation intervals and two processing intervals. Fifteen hundred bytes is twelve thousand bits. Each transmission takes six milliseconds. Propagation takes twenty, sixteen and four milliseconds. Add the two processing delays, and the total is sixty-four milliseconds.

$$
T=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\mathrm{proc}},\qquad \frac{L}{R_i}=\frac{1500\times8}{2\times10^6}\,\mathrm{s}=6\,\mathrm{ms}.
$$

$$
T=[3\times6+(20+16+4)+2\times3]\,\mathrm{ms}=64\,\mathrm{ms}.
$$

If we're sending many packets, different links can transmit different packets at the same time. That's pipelining. Once the first packet has moved to the second link, the first link can start sending the second packet. Let's see how to count the time for this parallel process.

Suppose there are N equal-rate links and P equal-length packets, sent back-to-back with no competing traffic. We count transmission delay only. The first packet takes N transmission intervals; each later packet finishes one interval, L divided by R, after the previous one.

$$
T=\frac{NL}{R}+\frac{(P-1)L}{R}=\frac{(N+P-1)L}{R}.
$$

So with three links, four packets and a six-millisecond transmission interval, the last packet finishes after thirty-six milliseconds. Multiplying one packet's complete path time by four would miss the parallel transmissions on different links.

The historical practice also uses unequal-rate links and includes propagation and processing. For that case, draw a new timeline. At each output, find when the current packet has fully arrived and finished the required processing. Also find when the previous packet releases that link. Start transmission at the later of those two times, then add the transmission time on this link. In other words, the packet must be ready and the output must be free. Work out the completion intervals from that schedule, rather than applying the equal-rate formula directly. For example, if the packet is ready at six milliseconds but the output is busy until ten, transmission starts at ten milliseconds.

[The six- and ten-millisecond values illustrate the scheduling rule; they are not the historical question's parameters.]

Next is Q5: mean queueing delay. N equal-length packets arrive together at an initially idle link with no backlog. Each has L bits, and the rate is R. Assume all are accepted and sent in a fixed order, with no other traffic or additional service overhead.

The first starts immediately, so it waits zero. The second waits for one packet. Packet k waits for the k minus one packets ahead of it. The waiting-time multiples run from zero to N minus one. Their mean is the first plus the last, divided by two. Multiply that by one packet's transmission time to get the mean wait.

$$
w_k=(k-1)\frac{L}{R},\qquad \overline{w}=\frac1N\sum_{k=1}^{N}(k-1)\frac{L}{R}=\frac{(N-1)L}{2R}.
$$

We're counting time spent waiting for other packets, excluding the packet's own transmission. With just one packet, the queueing delay is zero. If the question asks for time until the packet's own transmission finishes, add L divided by R to the mean.

In part two, a batch arrives every N times L divided by R seconds. That's exactly how long a batch takes to transmit. Starting empty, one batch finishes just as the next arrives, so no unfinished work carries over. Every batch has the same mean wait. This result depends on the exact periodic arrival pattern; the average input rate alone doesn't justify applying it to other traffic.

So far, we've asked how long a packet takes. Now ask a different question: during a sustained transfer, how many bits are successfully delivered each second? That's throughput. For a single flow with no competing traffic or other limitations, every successfully delivered bit must cross the whole path, so the slowest available link limits the sustained rate. That link is the bottleneck.

On a shared link, first find the flow's allocated share. For example, if ten connections fairly share a backbone of rate R, each gets R divided by ten on that backbone. Then take the minimum of that share, the server access rate R sub s, and the client access rate R sub c.

$$
\operatorname{throughput}=\min\left\{R_s,R_c,\frac{R}{10}\right\}.
$$

Round-Trip Time, or RTT, measures the time from sending a message to receiving its reply. In the application-layer timing questions, we'll count RTT separately from transmission delay under the stated model.

## 4. Layers and Encapsulation

[Sources: Assignment 1 Q1; Week 2, pages 40–41 and 46; 2021 Fall-based practice, Q2(3) and Q3(2), physical PDF pages 2 and 4.]

One communication involves several different tasks. Layering divides those tasks by responsibility. Each layer provides a defined service, and the layers work together to complete the communication. This course organizes them into a five-layer protocol stack.

Number them from the bottom. Layer one is physical: carry bits as signals. Layer two is link: transfer frames between adjacent nodes over one hop. Layer three is network: deliver datagrams from the source host toward the destination host. Layer four is transport: provide communication between application processes. Layer five is application: support network applications and their messages.

Here, a process means a running instance of a program. A host can run several networked processes at once. Once data reaches the host, it still needs to reach the right process. Delivering to a host and delivering to an application process are therefore different tasks.

Keep the endpoints clear. Transport is process-to-process, network is host-to-host, and link is hop-by-hop. Each layer uses the service below and provides a service above. Peer entities follow the protocol for their layer.

Now follow encapsulation on the diagram. Each layer needs information for its own work, such as addressing information for delivery. That control information can go in a header. Using the course diagram's names, the application starts with a message. Transport adds a header to form a segment. Network adds its header to form a datagram. Link forms a frame, and the bits are transmitted. At the receiver, processing the data upward through the layers is decapsulation.

At a router, the link-layer frame is handled for the next link, while the network-layer datagram continues toward the destination. Distinguish the hop-by-hop frame from the host-to-host datagram. Forwarding doesn't inherently rewrite the application message.

## 5. Optional Background

[Preparation note — do not read aloud: The complete backup retains Internet Service Provider (ISP) interconnection topologies, Internet Exchange Points (IXPs), physical-media classifications, the seven-layer Open Systems Interconnection (OSI) model, traceroute and the security overview. We found no direct questions on these details in the current assignments and supplied practice. They receive less time in this version, but may still fall within the course scope. Their absence from this set is not evidence that they cannot be examined.]

## Closing

That covers the main Chapter 1 topics. Check that you can explain protocols, the switching approaches and the responsibilities of the five layers. Then work through Q4 and Q5 again. For delay, convert the units and count the links and processing points. For queueing, list the waiting times in service order. For unequal-rate links, draw a new timeline. Next time, we'll move to the application layer.

## Preparation Sources

[Do not read aloud. The course notice determines the exam scope and requirements. These study priorities do not establish which questions will appear.]

| Topic | Lecture source: physical PDF pages | Assignment 1 |
| --- | --- | --- |
| Network structure and protocols | Week 1, pages 31–38, 44–57 and 61; Week 2, pages 9–17 | Foundation concepts |
| Switching and multiplexing | Week 1, pages 64–69; Week 2, pages 4–8 | Q2(i) |
| Delay, queues and throughput | Week 2, pages 21–33 | Q4(i)(ii), Q5(a)(b) |
| Layers and encapsulation | Week 2, pages 35–47 | Q1 |
| Security and other optional background | Complete review retains Week 2, pages 49–55 and other cited sources | No direct question located in the reviewed set |

Open the [English Chapter 1 page](D:/workspace/Computer-Networks-2026Fall/Midterm-Review/interactive/introduction.html), [Week 1 slides](D:/workspace/Computer-Networks-2026Fall/lecs/Week1-Introduction.pdf), [Week 2 slides](<D:/workspace/Computer-Networks-2026Fall/lecs/Week2-Introduction 3.pdf>) or [Assignment 1](D:/workspace/Computer-Networks-2026Fall/Assignments/cs305_homework1_2026.pdf).

The question-level selection records are in `Midterm-Review/work/exam-focus/`. The recalled and 2021 Fall-based editions are completed or adapted practice, with overlapping questions; they are not counted as independent verified exams. The [preceding complete Chinese script](D:/workspace/Computer-Networks-2026Fall/Midterm-Review/video-scripts/01-chapter1-complete-backup.zh-CN.md) remains available.
