# Computer Networking - 2026Fall - Assignment - I

**Name:** ***

**Student ID:** ***

**Date:** Sep 29, 2026

---

## 1.

![Question 1](./assets/cs305-homework1-q1.png)

Sol:

| Layer | Principal responsibilities |
| --- | --- |
| Application | Supports applications such as the Web and email. Defines the messages they exchange. |
| Transport | Transfers data between processes on different hosts. May also provide reliable delivery, flow control, and congestion control. |
| Network | Moves datagrams from the source host to the destination host. Handles addressing, routing, and forwarding. |
| Link | Moves frames between neighboring nodes. Handles access to the link and may provide error detection or recovery. |
| Physical | Sends individual bits over the medium using electrical, optical, or radio signals. |

The key difference is: transport is process-to-process, network is host-to-host, and link is between neighboring nodes.

---

## 2.

![Question 2](./assets/cs305-homework1-q2.png)

Sol:

### (i)

A circuit-switched network reserves bandwidth for each connection. After setup, the connection gets a guaranteed rate. Its data does not wait in queues because of other users' traffic. In a packet-switched network, users share the links, so queuing delay can change with the traffic load.

Time-Division Multiplexing (TDM) gives each circuit time slots. Frequency-Division Multiplexing (FDM) gives each circuit a frequency band.

With TDM, a circuit uses the full link rate during its slot. TDM also avoids the frequency guard bands needed in FDM and works well with digital data. The circuit only uses part of the time, so its average rate is still a share of the link rate.

### (ii)

I disagree.

In a Peer-to-Peer (P2P) application, the peer asking for a file is the client. The peer sending the file is the server.

These roles are not fixed. A peer can download from one peer and upload to another at the same time. So there are still client and server sides in each exchange.

---

## 3.

![Question 3](./assets/cs305-homework1-q3.png)

Sol:

The four broad service classes are reliable data transfer, throughput, timing, and security.

Transmission Control Protocol (TCP) and User Datagram Protocol (UDP) provide the following services:

| Service class | Meaning | TCP | UDP |
| --- | --- | --- | --- |
| Reliable data transfer | Delivers data without loss or errors. | Yes. Retransmits lost data and delivers data in order. | No. |
| Throughput | Guarantees a minimum transfer rate. | No. | No. |
| Timing | Guarantees delivery within a time limit. | No. | No. |
| Security | Keeps data private, checks who sent it, and detects tampering. | No, not by itself. | No, not by itself. |

TCP provides reliable delivery, but it does not guarantee a rate or a deadline. Neither TCP nor UDP provides security by itself.

---

## 4.

![Question 4](./assets/cs305-homework1-q4.png)

Sol:

### (i)

Assume store-and-forward switching: each switch receives the whole packet before forwarding it.

On link $i$, the transmission delay is $L/R_i$, and the propagation delay is $d_i/s_i$. There are three links and two switches, so:

$$
d_{\text{end-end}}
=\sum_{i=1}^{3}\left(\frac{L}{R_i}+\frac{d_i}{s_i}\right)+2d_{\text{proc}}.
$$

Convert the packet length to bits first:

$$
L=1500\times8=12000\ \text{bits}.
$$

The transmission delay on each link is:

$$
\frac{L}{R_i}=\frac{12000}{2\times10^6}
=0.006\ \text{s}=6\ \text{ms}.
$$

The three propagation delays are:

$$
\begin{aligned}
\frac{d_1}{s_1}&=\frac{5\times10^6}{2.5\times10^8}=20\ \text{ms},\\
\frac{d_2}{s_2}&=\frac{4\times10^6}{2.5\times10^8}=16\ \text{ms},\\
\frac{d_3}{s_3}&=\frac{1\times10^6}{2.5\times10^8}=4\ \text{ms}.
\end{aligned}
$$

Therefore:

$$
d_{\text{end-end}}
=3\times6+(20+16+4)+2\times3
=64\ \text{ms}.
$$

### (ii)

Use the same assumptions as $d_{\text{end-end}}=NL/R$: store-and-forward switching, with only transmission delays counted.

The first packet reaches the destination after:

$$
N\frac{L}{R}.
$$

After that, one more packet arrives every $L/R$ seconds. Different links can send different packets at the same time. So the remaining $P-1$ packets take another $(P-1)L/R$ seconds.

So the total time to deliver all $P$ packets is:

$$
T=N\frac{L}{R}+(P-1)\frac{L}{R}
=(N+P-1)\frac{L}{R}.
$$

---

## 5.

![Question 5](./assets/cs305-homework1-q5.png)

Sol:

### (a)

Number the packets in the order they are sent. The first packet does not wait. Packet $k$ waits for $k-1$ packets, so:

$$
d_{q,k}=(k-1)\frac{L}{R}.
$$

Average over all $N$ packets:

$$
\begin{aligned}
\overline{d_q}
&=\frac{1}{N}\sum_{k=1}^{N}(k-1)\frac{L}{R}\\
&=\frac{L}{NR}\cdot\frac{N(N-1)}{2}\\
&=\frac{(N-1)L}{2R}.
\end{aligned}
$$

This does not include the packet's own transmission time.

### (b)

One batch takes exactly:

$$
N\frac{L}{R}=\frac{LN}{R}
$$

seconds to transmit. The next batch arrives exactly when this batch finishes. So every batch starts with an empty queue and has the same waiting times:

$$
0,\quad\frac{L}{R},\quad\frac{2L}{R},\quad\ldots,\quad\frac{(N-1)L}{R}.
$$

Therefore, the average queuing delay is still:

$$
\overline{d_q}=\frac{(N-1)L}{2R}.
$$

---

## 6.

![Question 6](./assets/cs305-homework1-q6.png)

Sol:

### (i)

#### (a)

The Uniform Resource Locator (URL) is:

```text
http://gaia.cs.umass.edu/cs453/index.html
```

The request line gives the path:

```http
GET /cs453/index.html HTTP/1.1
```

The `Host` header gives the server name:

```http
Host: gaia.cs.umass.edu
```

Put the host name and path together to get the URL above.

#### (b)

Hypertext Transfer Protocol (HTTP) version **1.1**. The request line ends with `HTTP/1.1`.

#### (c)

The browser requests a **persistent connection**, shown by:

```http
Connection: keep-alive
```

The browser wants to keep the connection open for later requests.

#### (d)

We **cannot tell** the browser host's Internet Protocol (IP) address from this message.

The `Host` field gives the server name. The client's IP address is not shown here. We need the source address in the IP packet header.

#### (e)

**Netscape 7.2**. The `User-Agent` header contains `Netscape/7.2 (ax)`:

```http
User-Agent: Mozilla/5.0 (Windows;U; Windows NT 5.1; en-US; rv:1.7.2) Gecko/20040804 Netscape/7.2 (ax)
```

Different browsers may support different features. The server can use the browser type to send a suitable version of the page.

### (ii)

On the first visit, the site gives the customer a unique ID, such as `customer_id=12345`. It creates a database record for this ID and sends a cookie to the browser:

```http
Set-Cookie: customer_id=12345; Path=/
```

The browser stores the cookie and includes it in later requests to the site:

```http
Cookie: customer_id=12345
```

The server uses the ID to find the customer's record. When the customer buys something, the server adds the purchase to that record. On later visits, the cookie lets the server find the same purchase history.

The cookie stores the ID. The actual purchase history stays in the server's database.

---

## 7.

![Question 7](./assets/cs305-homework1-q7.png)

Sol:

The access link in Figure 2.12 has rate $R=15\times10^6$ bits/s. Use the question's object size and request rate:

$$
L=850000\ \text{bits},\qquad
\beta=16\ \text{requests/s},\qquad
d_{\text{Internet}}=3\ \text{s}.
$$

The average time to transmit one object over the access link is:

$$
\Delta=\frac{L}{R}
=\frac{850000}{15\times10^6}
\approx0.056667\ \text{s}.
$$

Ignore the local-area network (LAN) delay and the small request messages, as in the given model.

### (a)

Without a cache, every requested object crosses the access link. The traffic intensity is:

$$
\Delta\beta=\frac{850000\times16}{15\times10^6}
\approx0.906667<1.
$$

Using the given formula, the average access delay is:

$$
d_{\text{access}}
=\frac{\Delta}{1-\Delta\beta}
=\frac{850000/(15\times10^6)}{1-850000\times16/(15\times10^6)}
\approx0.607143\ \text{s}.
$$

Therefore:

$$
T_{\text{no cache}}
=d_{\text{Internet}}+d_{\text{access}}
=3+0.607143
\approx3.607\ \text{s}.
$$

### (b)

The miss rate is $0.4$. Only $40\%$ of requests need to fetch an object from the Internet, so:

$$
\beta_{\text{miss}}=0.4\times16=6.4\ \text{objects/s}.
$$

The object size does not change, so $\Delta$ stays the same. The new average access delay for a miss is:

$$
d_{\text{access,miss}}
=\frac{\Delta}{1-\Delta\beta_{\text{miss}}}
=\frac{850000/(15\times10^6)}{1-850000\times6.4/(15\times10^6)}
\approx0.088912\ \text{s}.
$$

A miss therefore takes:

$$
T_{\text{miss}}=3+0.088912=3.088912\ \text{s}.
$$

A hit is served by the local cache. Ignore this small delay and average over all requests:

$$
\begin{aligned}
T_{\text{cache}}
&=0.6T_{\text{hit}}+0.4T_{\text{miss}}\\
&\approx0.6\times0+0.4\times3.088912\\
&\approx1.236\ \text{s}.
\end{aligned}
$$

---

## 8.

![Question 8](./assets/cs305-homework1-q8.png)

Sol:

### (i)

The Domain Name System (DNS) lookup visits $n$ servers one by one. Add their delays:

$$
T_{\text{DNS}}=\sum_{i=1}^{n}RTT_i,
$$

where $RTT$ means round-trip time.

After DNS, setting up the TCP connection takes one $RTT_0$. The request and response take another $RTT_0$. Ignore the object's transmission time as given.

Therefore:

$$
T=\sum_{i=1}^{n}RTT_i+2RTT_0.
$$

### (ii)

There are $9$ objects: one Hypertext Markup Language (HTML) file and $8$ referenced objects. Get the HTML file first, then request the other $8$ objects. All are on the same server, so DNS is needed only once.

#### (a)

Each object needs a new TCP connection. One round trip sets it up, and another gets the object. Fetch all $9$ objects one by one:

$$
T=T_{\text{DNS}}+9\times2RTT_0
=\sum_{i=1}^{n}RTT_i+18RTT_0.
$$

#### (b)

The HTML file takes $2RTT_0$ after DNS. Then get $5$ objects at the same time, followed by the remaining $3$.

Each group takes $2RTT_0$, so:

$$
\begin{aligned}
T
&=T_{\text{DNS}}+2RTT_0+2\times2RTT_0\\
&=\sum_{i=1}^{n}RTT_i+6RTT_0.
\end{aligned}
$$

#### (c)

Assume persistent HTTP **with pipelining** on one connection. Setup and the HTML file take $2RTT_0$. Then send all $8$ requests on the same connection without waiting for each response. Since transmission times are ignored, this takes one more $RTT_0$.

Thus:

$$
T=T_{\text{DNS}}+2RTT_0+RTT_0
=\sum_{i=1}^{n}RTT_i+3RTT_0.
$$

**Without pipelining**, get the $8$ objects one by one on the same connection. Each takes one $RTT_0$, with no new connection setup:

$$
T=T_{\text{DNS}}+2RTT_0+8RTT_0
=\sum_{i=1}^{n}RTT_i+10RTT_0.
$$

---

## 9.

![Question 9](./assets/cs305-homework1-q9.png)

Sol:

$d_{\min}$ is the slowest peer's download rate. The server's upload rate is $u_s$, and every peer needs $F$ bits.

### (a)

Suppose:

$$
\frac{u_s}{N}\le d_{\min}.
$$

Send to all $N$ peers at the same time, each at rate $u_s/N$.

The total upload rate is $N(u_s/N)=u_s$. Even the slowest peer can keep up, since:

$$
\frac{u_s}{N}\le d_{\min}.
$$

All peers finish after:

$$
T=\frac{F}{u_s/N}=\frac{NF}{u_s}.
$$

### (b)

Suppose:

$$
\frac{u_s}{N}\ge d_{\min}.
$$

Send to all $N$ peers at rate $d_{\min}$ each. Every peer can keep up, and the server has enough upload capacity because:

$$
Nd_{\min}\le u_s.
$$

All peers finish after:

$$
T=\frac{F}{d_{\min}}.
$$

### (c)

There are two lower bounds.

First, the server must upload one copy to each peer, or $NF$ bits in total. Therefore:

$$
T\ge\frac{NF}{u_s}.
$$

Second, the slowest peer needs $F$ bits and can receive at most $d_{\min}$ bits/s. So:

$$
T\ge\frac{F}{d_{\min}}.
$$

Combining them:

$$
T\ge\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}.
$$

If $u_s/N\le d_{\min}$, the larger term is $NF/u_s$. Part (a) gives a way to finish in exactly this time.

If $u_s/N\ge d_{\min}$, the larger term is $F/d_{\min}$. Part (b) gives a way to finish in exactly this time.

So in both cases, the minimum distribution time is:

$$
T_{\min}=\max\left\{\frac{NF}{u_s},\frac{F}{d_{\min}}\right\}.
$$
