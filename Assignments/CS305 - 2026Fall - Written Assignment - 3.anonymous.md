# Computer Networking - 2026Fall - Assignment - III

**Name:** ***

**Student ID:** ***

**Date:** Nov 20, 2026

---

## 1.

![Question 1](./assets/cs305-homework3-q1.png)

Sol:

With $h$ host bits, a subnet has $2^h-2$ usable interface addresses. The other two addresses are the network address and the broadcast address.

Start with the largest subnet. Subnet 2 needs $7$ host bits, which gives $126$ usable addresses. Subnet 1 needs $6$ host bits for $62$ addresses, and Subnet 3 needs $4$ host bits for $14$ addresses.

| Subnet | Required interfaces | Network address | Usable interface addresses | Usable count |
| --- | --- | --- | --- | --- |
| 1 | 60 | `223.1.17.128/26` | `223.1.17.129` through `223.1.17.190` | 62 |
| 2 | 90 | `223.1.17.0/25` | `223.1.17.1` through `223.1.17.126` | 126 |
| 3 | 12 | `223.1.17.192/28` | `223.1.17.193` through `223.1.17.206` | 14 |

The three blocks occupy last-octet ranges $128$–$191$, $0$–$127$, and $192$–$207$. They fit inside `223.1.17.0/24` without overlap.

---

## 2.

![Question 2](./assets/cs305-homework3-q2.png)

Sol:

### (a)

At first, $y$ goes directly to $x$ at cost $4$. Router $w$ goes through $y$ at cost $5$, and $z$ goes through $w$ at cost $6$.

With poisoned reverse, a router advertises $\infty$ to its next hop for $x$. It advertises its current distance estimate to its other neighbors.

| Sender | Distance to $x$ | Next hop | To $w$ | To $y$ | To $z$ |
| --- | --- | --- | --- | --- | --- |
| $w$ | $5$ | $y$ | — | $\infty$ | $5$ |
| $y$ | $4$ | $x$ | $4$ | — | $4$ |
| $z$ | $6$ | $w$ | $\infty$ | $6$ | — |

### (b)

Yes. After the cost of $(x,y)$ rises to $16$, $y$ can use the old advertisement of $6$ from $z$. This gives $y$ a cost of $3+6=9$ through $z$. At that point, the next hops form the loop $y\to z\to w\to y$. Each router poisons its advertisement to its next hop, but the third router in the loop can still use the finite advertisement.

Use synchronous rounds. Round $0$ is the stable state before the increase. At the start of round $1$, $y$ uses its new link cost of $16$. In each round, every router recomputes once from its current link costs and its neighbors' advertisements from the previous round. It sends its new advertisements for use in the next round. Router $x$ always advertises $0$ to $y$ and $z$.

Each entry below gives the distance and next hop after the round.

| Round | $y$ | $w$ | $z$ | Change |
| --- | --- | --- | --- | --- |
| 0 | $(4,x)$ | $(5,y)$ | $(6,w)$ | Stable before the increase |
| 1 | $(9,z)$ | $(5,y)$ | $(6,w)$ | $y$ uses $3+6$ |
| 2 | $(9,z)$ | $(10,y)$ | $(6,w)$ | $w$ uses $1+9$ |
| 3 | $(9,z)$ | $(10,y)$ | $(11,w)$ | $z$ uses $1+10$ |
| 4 | $(14,z)$ | $(10,y)$ | $(11,w)$ | $y$ uses $3+11$ |
| 5 | $(14,z)$ | $(15,y)$ | $(11,w)$ | $w$ uses $1+14$ |
| 6 | $(14,z)$ | $(15,y)$ | $(12,x)$ | $z$ takes its direct link since $12<1+15$ |
| 7 | $(15,z)$ | $(13,z)$ | $(12,x)$ | $y$ uses $3+12$ and $w$ uses $1+12$ |
| 8 | $(14,w)$ | $(13,z)$ | $(12,x)$ | $y$ uses $1+13$ |
| 9 | $(14,w)$ | $(13,z)$ | $(12,x)$ | No change |

The estimates increase by the loop cost $3+1+1=5$ each time an update goes around the loop. The direct link from $z$ to $x$ stops the increase in round $6$. The routes reach their final values in round $8$, and round $9$ confirms that they are stable. Therefore, the final distances are $14$ at $y$, $13$ at $w$, and $12$ at $z$, with next hops $w$, $z$, and $x$, respectively.

### (c)

Set $c(y,z)=20$ before the increase and let the routes stabilize. Any route that uses $(y,z)$ as its first link costs at least $20$. Router $y$ always has its direct link to $x$ at cost $4$ or $16$, and $z$ has its direct link at cost $12$. So neither router ever chooses the link $(y,z)$.

Without that link in the next-hop choices, there can be no three-router loop among $y,w,z$. Poisoned reverse prevents the repeated feedback between two routers that would be needed to count to infinity along a single link.

Under the same round schedule, $y$ switches to cost $16$ via $x$. Then $w$ increases to $17$ via $y$, $z$ switches to $12$ via $x$, and $w$ switches to $13$ via $z$. Finally, $y$ uses $w$ at cost $14$. Each of these changes takes one round.

---

## 3.

![Question 3](./assets/cs305-homework3-q3.png)

Sol:

### (a)

The Network Address Translation (NAT) router maps each internal endpoint to a different public port. Both entries are for Transmission Control Protocol (TCP).

| Connection | Private IP and port | Public IP and port |
| --- | --- | --- |
| A | `10.0.0.10:50000` | `203.0.113.9:40001` |
| B | `10.0.0.20:50000` | `203.0.113.9:40002` |

On the public side, the outgoing packets have these endpoints.

| Connection | Source IP and TCP port | Destination IP and TCP port |
| --- | --- | --- |
| A | `203.0.113.9:40001` | `198.51.100.80:443` |
| B | `203.0.113.9:40002` | `198.51.100.80:443` |

### (b)

The public destination port `40002` identifies B's mapping. After inbound translation, the source is `198.51.100.80:443` and the destination is `10.0.0.20:50000`.

### (c)

The private source IP addresses are different, so the two connections have different endpoints even though both use source port `50000`. If both used the same public port, their public source and destination endpoints would be identical. The server would see the same TCP four-tuple for both connections, and the NAT would have no way to tell which host should receive an incoming reply for that tuple.

NAT updates the Internet Protocol version 4 (IPv4) header checksum because the translated address is part of the IPv4 header. It also updates the TCP checksum because it covers the TCP ports and a pseudo-header containing the source and destination IP addresses.

---

## 4.

![Question 4](./assets/cs305-homework3-q4.png)

Sol:

### (a)

For the cyclic redundancy check (CRC), append four zeros to get `11010110110000`. In each step, align `10011` with the leftmost remaining `1` and apply bitwise exclusive OR (XOR).

| Current bits | Shifted generator | XOR result |
| --- | --- | --- |
| `11010110110000` | `10011000000000` | `01001110110000` |
| `01001110110000` | `01001100000000` | `00000010110000` |
| `00000010110000` | `00000010011000` | `00000000101000` |
| `00000000101000` | `00000000100110` | `00000000001110` |

The last four bits give the remainder `1110`. Therefore, the transmitted codeword is `11010110111110`.

### (b)

Divide the codeword by the same generator.

| Current bits | Shifted generator | XOR result |
| --- | --- | --- |
| `11010110111110` | `10011000000000` | `01001110111110` |
| `01001110111110` | `01001100000000` | `00000010111110` |
| `00000010111110` | `00000010011000` | `00000000100110` |
| `00000000100110` | `00000000100110` | `00000000000000` |

The original codeword gives remainder `0000`. Flipping its rightmost bit gives `11010110111111`. The division uses the same four shifts because the changed bit is below the generator's degree. The last XOR result then becomes `00000000000001`, giving remainder `0001`. Therefore, the receiver detects the error.

### (c)

No. For example, the nonzero error pattern `00000000010011` is $G$ aligned at the right end, so it is divisible by $G$. XORing it with the original codeword gives `11010110101101`. Both the original codeword and the error pattern have remainder `0000`, so their XOR also has remainder `0000`. This error passes the receiver's check.

---

## 5.

![Question 5](./assets/cs305-homework3-q5.png)

Sol:

### (a)

C is outside A's local area network (LAN) subnet `192.0.2.0/24`. A sends the packet to its default gateway R, so it uses Address Resolution Protocol (ARP) to find the Media Access Control (MAC) address for `192.0.2.1`.

| Field | A's ARP request | R's ARP reply |
| --- | --- | --- |
| Sender IP | `192.0.2.10` | `192.0.2.1` |
| Sender MAC | `02:00:00:00:00:0A` | `02:00:00:00:00:01` |
| Target IP | `192.0.2.1` | `192.0.2.10` |
| Target MAC | Unknown | `02:00:00:00:00:0A` |
| Ethernet destination MAC | `FF:FF:FF:FF:FF:FF` | `02:00:00:00:00:0A` |

The request goes to the Ethernet broadcast address. R sends its reply directly to A using A's MAC address from the request.

### (b)

| Header | Source | Destination |
| --- | --- | --- |
| Ethernet | `02:00:00:00:00:0A` | `02:00:00:00:00:01` |
| IPv4 | `192.0.2.10` | `198.51.100.20` |

The Ethernet destination is R because R receives the frame on this LAN. The IPv4 destination is C because C is the final destination of the packet.

### (c)

In the switch table, A stands for `02:00:00:00:00:0A`, B for `02:00:00:00:00:0B`, and R for `02:00:00:00:00:01`. The switch learns from the source MAC of each frame.

| Frame | Ingress port | Egress port(s) | Switch table after learning |
| --- | --- | --- | --- |
| A's ARP request | 1 | 2 and 3 (broadcast) | A → 1 |
| R's ARP reply | 3 | 1 | A → 1, R → 3 |
| A's data frame to C via R | 1 | 3 | A → 1, R → 3 |
| B's frame to A | 2 | 1 | A → 1, R → 3, B → 2 |

The request teaches the switch A's port before R replies. The reply then teaches it R's port before A sends the data frame.
