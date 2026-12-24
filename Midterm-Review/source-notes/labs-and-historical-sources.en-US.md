# Lab and historical-material review (en-US)

Updated 2026-10-30. The latest notice supplied by the user sets the boundary at “up to and include section 3.4 principles of reliable data transfer.” It supersedes the earlier broader “up to and include Transport layer” wording. Section 3.5 TCP, section 3.6 congestion-control principles and section 3.7 TCP congestion control fall beyond the boundary. TCP/UDP service comparisons, TCP socket demultiplexing and application-layer socket background already taught before the boundary remain relevant; do not exclude every mention of TCP. The notice does not settle the status of lab operations or implementation details. Page numbers are physical PDF pages; printed lab slide numbers are unverified unless noted.

## Boundary in the available slides

In `lecs/Week7-Transport(1).pdf`, physical pp.3–49 cover material through the reliable-transfer discussion; p.49 compares Go-Back-N (GBN) and Selective Repeat (SR). Page 50 is the outline highlighting section 3.5; p.51 starts the TCP-specific material. Week 6 pp.11–21 cover socket interactions, pp.24–53 transport services and demultiplexing, and pp.55–68 UDP and checksums. Week 6 pp.46 and 50–51 already teach UDP demultiplexing and the TCP four-tuple, so retain those earlier concepts.

## Lab evidence and review priorities

| Source and physical pages | Treatment under the updated boundary |
| --- | --- |
| `labs/lab1_commands for network detection(1).pdf` pp.13–14, 19–20 | Name resolution and basic connection concepts provide background. Detailed TCP states belong to later material; whether command execution is assessed remains unconfirmed. |
| `labs/lab2_Wireshark_Python.pdf` pp.4–17 | Useful for observing protocol fields; filter syntax, interface operation and the Python tutorial on pp.18–40 remain unconfirmed requirements. |
| `labs/lab3_http.pdf` pp.12–29 | HTTP request/response, methods, statuses and headers support the application-layer lectures. Exam assessment of lab operations and coding is unconfirmed. |
| `labs/lab4_http2_socket1.pdf` pp.4–18, 22–23 | Persistent HTTP, cookies and basic sockets reinforce earlier application material. Lab-specific Range and chunked-encoding details remain unconfirmed. |
| `labs/lab5_DNS_socket2.pdf` pp.3–8, 12–15, 23–25 | DNS queries, records and UDP/TCP sockets supplement earlier application and demultiplexing concepts; DNS packet coding, EDNS and command syntax remain unconfirmed. |
| `labs/lab6_cdn_websocket.pdf` pp.2–4, 10–19 | CDN overlaps application-layer lectures; WebSocket frame details and code are lab material with unconfirmed exam status. |
| `labs/lab7_udp_tcp.pdf` pp.3–6, 21–22 | UDP structure and behavior and general GBN/SR retransmission support Week 6 and Week 7 sections 3.3–3.4. |
| `labs/lab7_udp_tcp.pdf` pp.8–20, 23–31 | TCP-specific headers, byte sequence/ACK numbers, TCP windows, SACK, timers and fast retransmit mainly belong to section 3.5 and are beyond the boundary. A general sliding-window explanation can be checked against section 3.4. |
| `labs/Wireshark_TCP_v8.0.pdf`, Lab 7 pp.32–37 | TCP trace and interface exercises are supplementary; do not make 3.5 field calculations or packet-capture procedures required midterm content without a separate instruction. |
| `Assignments/Lab - Assignments/HTTP_Server_2026/assignment.md` | Useful for HTTP request/response understanding; no evidence establishes a requirement to write the project code. |

## Supplied midterm practice editions

`CS305_期中回忆版_双语完整试卷.pdf` identifies itself as “Recalled Midterm: Completed Practice” and labels starred material completed or adapted. Its companion answers are a prepared set requiring checking. The English version occupies physical pp.1–10 and Chinese pp.11–20. Retain relevant application-layer and section 3.4 material, including protocol and DNS questions, store-and-forward delay, distribution, DNS/HTTP delay, and Q8 GBN/SR timelines. The TCP four-tuple in Q3 overlaps Week 6 demultiplexing; Q3's flow/congestion-control detail and Q7's Reno problem fall beyond the boundary. Q8 is starred: apply its specified conditions and do not present it as an authenticated original.

`21fall_双语完整试卷.pdf` calls itself “2021 Fall-based Midterm Practice” and similarly marks completed/adapted material. English physical pp.1–11 and Chinese pp.12–22 provide practice; fidelity to an original 2021 paper is unverified. English p.3 multiple-choice Q4 on the SR window and Q6 on stop-and-wait utilization fit section 3.4. Q5 on TCP byte sequence numbers and the Reno problem on English p.9 fall beyond this boundary. Check answers against the course and the stated model.

## 2023 final archive

`2023fall_network_Final(1).zip` contains eight photographs and `Final/sol.md`; all eight images were viewed, but provenance and authenticity are unverified. `Final/1.jpg` Problem I Q2 on reliable transfer and error detection can supplement general principles. Q5's socket four-tuple overlaps the earlier Week 6 p.50 demultiplexing lesson, but the complete item also asks about TCP header fields and crosses the boundary; TCP sequence/ACK Q7 falls in section 3.5. Exclude `Final/2.jpg` Problem II Q2 on SYN/FIN byte counting, `Final/4.jpg` Problem III Q4 on congestion avoidance and `Final/6.jpg` Problem III Q13 on TCP flow control. Network- and link-layer questions also fall outside the boundary. The separate `sol.md` is not a verified official answer key.

## Evidence limits

The earlier recommendation to include all TCP and congestion-control detail under a broad transport-layer cutoff has been superseded by the latest section 3.4 boundary. Labs and historical materials support understanding rather than change the scope; their presence does not establish that packet capture, Python code or a full lab assignment will be examined. Verify questions and answers against the current slides and each problem's conditions.


2026-10-31 clarification: Week 3 PDF p.35 already states the network-overload throttling overview, and Week 6 p.32 names flow/congestion control. Retain those previously taught service-level concepts while excluding later TCP window algorithms and Reno. The new question-level maps in `../work/exam-focus/` supersede any blanket exclusion of all control-related terminology above.


## Question-bank completion, 2 November 2026

Both supplied midterm editions are now organized question by question in the [historical bank](../interactive/historical-midterms.html) and [Markdown questions and answers](../historical-midterms.en-US.md). All 58 original numbered prompts are mapped, with 46 in scope, two mixed and ten outside the cutoff. The full Q8 GBN/SR models and timelines are retained. Question PDFs use distinct English/Chinese physical pages; the bilingual answer PDFs do not use a language-page offset. Source authenticity remains as qualified above.
