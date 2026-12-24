# Computer Networking - 2026Fall - Assignment - II

**Name:** ***

**Student ID:** ***

**Date:** Oct 27, 2026

---

## 1.

![Question 1](./assets/cs305-homework2-q1.png)

Sol:

User Datagram Protocol (UDP) and Transmission Control Protocol (TCP) use a one's-complement checksum. Here, use $8$-bit sums as requested.

Add the first two bytes:

```text
  01010011
+ 01100110
----------
  10111001
```

Then add the third byte:

```text
  10111001
+ 01110100
----------
1 00101101
```

Add the carry bit back to the low $8$ bits:

```text
  00101101
+ 00000001
----------
  00101110
```

Flip every bit to get the one's complement:

```text
Sum:       00101110
Checksum:  11010001
```

Therefore, the checksum is `11010001`.

The sum and its complement add to all $1$'s. This gives the receiver a fixed value to check. The receiver adds the received bytes and the checksum, using the same end-around carry. The expected result is `11111111`; any other result indicates an error.

Using the plain sum would also allow a check by recomputing and comparing sums. The one's complement makes the combined sum equal to the same fixed value for every correct message.

A one-bit error is always detected because it changes the sum by a nonzero bit value.

A two-bit error can go undetected when the changes cancel. For example:

```text
First byte:   01010011 -> 01010010   (decreases by 1)
Second byte:  01100110 -> 01100111   (increases by 1)
```

These two changes leave the sum unchanged, so the same checksum still passes.

---

## 2.

![Question 2](./assets/cs305-homework2-q2.png)

Sol:

### (a)

Use packet sequence numbers $1,2,3,4,5$ for Go-Back-N (GBN) and Selective Repeat (SR). Assume segment $2$ is the only lost message and all acknowledgments (ACKs) arrive correctly.

For GBN, ACK $k$ acknowledges all packets through $k$. For SR, ACK $k$ acknowledges packet $k$ individually.

TCP uses byte sequence numbers. Let $S_i$ be the first byte number of segment $i$, and let $S_6$ be the byte number immediately after segment $5$. A TCP acknowledgment gives the next byte expected by B.

The data transmissions from A are:

| Protocol | Total data transmissions | Sequence numbers, in sending order |
| --- | --- | --- |
| GBN | $9$ | $1,2,3,4,5,2,3,4,5$ |
| SR | $6$ | $1,2,3,4,5,2$ |
| TCP | $6$ | $S_1,S_2,S_3,S_4,S_5,S_2$ |

The acknowledgments from B are:

| Protocol | Total ACKs | Acknowledgment numbers, in sending order |
| --- | --- | --- |
| GBN | $8$ | $1,1,1,1,2,3,4,5$ |
| SR | $5$ | $1,3,4,5,2$ |
| TCP | $5$ | $S_2,S_2,S_2,S_2,S_6$ |

For GBN, B receives packet $1$ and sends ACK $1$. It discards packets $3,4,5$ because packet $2$ is missing, sending ACK $1$ each time. After the timeout, A retransmits packets $2,3,4,5$. B then sends ACKs $2,3,4,5$.

For SR, B buffers packets $3,4,5$ and acknowledges each one. Only packet $2$ needs retransmission after its timeout. B sends ACK $2$ when it arrives.

For TCP, B buffers segments $3,4,5$. Each produces a duplicate ACK for $S_2$, the first missing byte. The third duplicate ACK triggers fast retransmit of segment $2$. Once it arrives, B has all five segments and sends cumulative ACK $S_6$.

For example, if the first TCP byte number is $s$ and every segment carries $L$ bytes, then $S_i=s+(i-1)L$. The TCP ACK numbers are $s+L,s+L,s+L,s+L,s+5L$.

### (b)

TCP delivers all five segments first.

Its three duplicate ACKs trigger retransmission before the timeout. GBN and SR wait for a timeout to recover packet $2$. When the timeout is much longer than five round-trip times (RTTs), this wait dominates their recovery time.

---

## 3.

![Question 3](./assets/cs305-homework2-q3.png)

Sol:

Timeout backoff controls the spacing between timeout-driven retries. After another timeout, TCP waits longer before trying again. This reduces repeated retransmissions when the network is heavily congested.

The congestion window controls how much unacknowledged data the sender can have in the network. It also controls the normal sending rate: a larger window allows more data to be sent during each round trip. TCP reduces the window after congestion signals and increases it as acknowledgments arrive.

During normal transmission, acknowledgments can keep arriving while the sender adds too much new data to the network. Timeout backoff alone leaves the amount of data in flight uncontrolled, and it only takes effect after a timeout. TCP therefore uses window-based control to adjust ordinary data transmission, together with backoff to space out retries.

---

## 4.

![Question 4](./assets/cs305-homework2-q4.png)

Sol:

### (i)

#### (a)

A TCP sequence number identifies the first data byte in the segment. The first segment starts at byte $90$, and the second starts at byte $110$.

Therefore, the first segment contains:

$$
110-90=20\ \text{bytes}.
$$

#### (b)

B is still waiting for byte $90$. Receiving the segment that starts at $110$ leaves this gap open.

Therefore, the acknowledgment number is $90$.

### (ii)

Let $R$ be the next byte B expects in order. A cumulative ACK reports this value.

The ACKs received by A can lag behind B's current state, so:

$$
\mathrm{SendBase}\le R.
$$

Also, the next byte expected in order is at most one beyond the highest received byte:

$$
R\le\mathrm{LastByteRcvd}+1.
$$

Therefore, during data transfer:

$$
\mathrm{SendBase}\le R\le\mathrm{LastByteRcvd}+1,
$$

which gives:

$$
\mathrm{SendBase}\le\mathrm{LastByteRcvd}+1.
$$

Equality between SendBase and LastByteRcvd is not guaranteed. If B has received a complete block and its latest ACK has reached A, then SendBase is one greater than LastByteRcvd.

For example, after B receives bytes $90$ through $109$ and ACK $110$ reaches A, SendBase is $110$ and LastByteRcvd is $109$. While that ACK is still traveling, SendBase can remain $90$.

Gaps can make the difference larger. If bytes $110$ through $129$ are missing but bytes $130$ through $149$ have arrived, B still sends ACK $110$. Even after that ACK reaches A, SendBase is $110$ while LastByteRcvd is $149$.

---

## 5.

![Question 5](./assets/cs305-homework2-q5.png)

Sol:

Additive Increase, Multiplicative Decrease (AIMD) increases the congestion window by one Maximum Segment Size (MSS) per round-trip time (RTT) under the given batch-ACK model. Here, only additive increase applies because there is no loss.

### (a)

The window needs $12-6=6$ increases. Each increase takes one RTT, so:

$$
T=(12-6)RTT=6RTT.
$$

### (b)

The first six rounds use the following windows:

| Round | Data sent |
| --- | --- |
| $1$ | $6\ \text{MSS}$ |
| $2$ | $7\ \text{MSS}$ |
| $3$ | $8\ \text{MSS}$ |
| $4$ | $9\ \text{MSS}$ |
| $5$ | $10\ \text{MSS}$ |
| $6$ | $11\ \text{MSS}$ |

At $t=6RTT$, the window has just increased to $12$ MSS. That window starts the next round.

The total data sent in the first six RTTs is:

$$
(6+7+8+9+10+11)\,\mathrm{MSS}=51\,\mathrm{MSS}.
$$

Therefore, the average throughput is:

$$
\frac{51\,\mathrm{MSS}}{6RTT}
=\frac{8.5\,\mathrm{MSS}}{RTT}.
$$

---

## 6.

![Question 6](./assets/cs305-homework2-q6.png)

Sol:

### (a)

A valid five-entry forwarding table is:

| Address prefix | Prefix bits | Prefix length | Link interface |
| --- | --- | --- | --- |
| `224.64.0.0/16` | `11100000 01000000` | $16$ | $1$ |
| `224.0.0.0/10` | `11100000 00` | $10$ | $0$ |
| `225.128.0.0/9` | `11100001 1` | $9$ | $3$ |
| `224.0.0.0/7` | `1110000` | $7$ | $2$ |
| `0.0.0.0/0` | default | $0$ | $3$ |

The number after `/` is the number of leading bits to match. When several entries match, use the longest prefix.

The `/10` entry sends `224.0.0.0` through `224.63.255.255` to interface $0$. The `/16` entry sends `224.64.0.0` through `224.64.255.255` to interface $1$.

The `/7` entry covers all addresses starting with `224` or `225`. The longer entries override it where needed. In particular, the `/9` entry sends `225.128.0.0` through `225.255.255.255` to interface $3$.

Thus, the addresses left for interface $2$ are exactly `224.65.0.0` through `225.127.255.255`. All remaining addresses use the default entry and interface $3$.

### (b)

Convert the three addresses to dotted decimal and apply the table:

| Destination address | Matching entries | Longest match | Link interface |
| --- | --- | --- | --- |
| `200.145.81.85` | default | `/0` | $3$ |
| `225.64.195.60` | `/7`, default | `/7` | $2$ |
| `225.128.17.119` | `/9`, `/7`, default | `/9` | $3$ |

The third address matches both the `/7` and `/9` entries. The `/9` entry is longer, so interface $3$ is selected.

Therefore, the three interfaces are $3$, $2$, and $3$, respectively.
