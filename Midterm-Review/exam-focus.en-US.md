# Exam-focused review: evidence, priorities and backups

Updated 2026-10-31. The current cutoff is up to and including section 3.4, Principles of Reliable Data Transfer. The focused chapters prioritize concepts and methods used by all current assignments and the supplied historical material. Reduced discussion is a study-priority decision, not evidence that an unrepresented topic cannot be examined.

| Chapter | Retained in the main explanation | Available in the complete review |
| --- | --- | --- |
| Introduction | End systems and protocols; switching and multiplexing; packet overhead; layers and encapsulation; delay components, equal-rate pipelines and unequal-rate schedules; batch queues; throughput | Detailed ISP/IXP structure, media lists, standards bodies, seven-layer details, traceroute tools, detailed malware classes and the supplementary binomial derivation |
| Application | Service requirements; HTTP parsing, statelessness, cookies and responses without bodies; DNS/HTTP timing; caching; achievable client-server schedules and P2P bounds; email; CDN/DASH; socket concepts | Programming, capture and command details; extra HTTP/2/3 and QUIC mechanisms; video-encoding and detailed BitTorrent procedures |
| Transport | Basic services and demultiplexing; UDP checksum; the purpose of each rdt mechanism and state-machine event; stop-and-wait utilization and inverse calculations; pipelines; GBN/SR; ACK/loss timelines; SR sequence space | Repeated explanations and full state-machine expansion; section 3.5 TCP mechanisms and subsequent chapters remain beyond the current cutoff |

Historical practice directly supports email, CDN/DASH, unequal-rate packet schedules and P2P distribution, so these remain even where the written assignments have no separate question. The HTTP pipelining ambiguity in A1 Q8(c), the text-over-figure parameters in Q7 and the extra loss/window assumptions in A2 Q2(a) remain explicit. TCP control-service names and the earlier overload-throttling overview can be recognized without introducing Reno, byte-sequence calculations, fast retransmit or window algorithms.

Both supplied midterm editions state that material was completed or adapted, and their questions substantially overlap. They are not counted as two independent verified exams. The 2023 final photographs and supplied solutions are not independently authenticated; only in-scope parts are used. Input-port architecture, BGP and two-dimensional parity are not added merely because their wording resembles an introductory topic. Historic formats, marks and tool rules do not establish this course's current exam rules.

The default chapters are focused versions. The parallel `*-complete.html` and `*-complete.zh-CN.html` pages retain complete explanations. Complete practice keeps all 11 assignment groups and the original 26 concept checks. Questions have source references and expandable solutions; adaptations and additional assumptions are labeled.

A complete pre-edit snapshot is stored in [Review-Backups](D:/workspace/Computer-Networks-2026Fall/Review-Backups/20261031-before-exam-focus), including 4,854 files and a SHA-256 manifest. The current Chinese narration script keeps its existing path and gives Chinese keywords their English equivalents. A convenient copy of the preceding narration is [here](D:/workspace/Computer-Networks-2026Fall/Midterm-Review/video-scripts/01-chapter1-complete-backup.zh-CN.md).

Question-level evidence is in `work/exam-focus/assignment-map.md`, `historical-midterms-map.md` and `historical-final-map.md`. Original historical PDFs and the ZIP are preserved in `reference-materials/historical-exams` inside the course workspace.


Chapter 1 now introduces each key concept with its purpose and meaning before methods and calculations. FDM/TDM sharing, fixed-slot allocation and actual delivery are explained in the main text. Sources, figures and complete-review links remain available.
