# Adaptive Multi-CDN Content Delivery

[Group 18, CS305 Computer Networks, Fall 2026](CS305_slides.pdf)

***, *** and ***

The 570 spoken words take about 5 minutes 20 seconds at 115 words per minute. This estimate covers the opening question through the final sentence and includes 23 seconds for pauses and slide changes. That leaves 40 seconds for handoffs or slower delivery. At 110 words per minute, allow 5 minutes 34 seconds. At 105, allow 5 minutes 49 seconds. Questions follow the talk.

| Slide | Topic | Words | Start | Finish |
|---|---|---:|---:|---:|
| 1 | Adaptive Multi-CDN Content Delivery | 25 | 0:00 | 0:15 |
| 2 | System architecture | 75 | 0:15 | 0:58 |
| 3 | CDN and cache | 84 | 0:58 | 1:46 |
| 4 | Measurement and load | 113 | 1:46 | 2:49 |
| 5 | Scheduling and concurrency | 131 | 2:49 | 4:02 |
| 6 | Integrity and recovery | 142 | 4:02 | 5:20 |

## 1. Adaptive Multi-CDN Content Delivery

What if the fastest server slows down halfway through a download? Dividing the file into pieces called chunks lets us switch servers without starting over.

## 2. System architecture

A content delivery network, or CDN, lets several servers deliver one file. The course provides the origin on the left. We built the edge servers and the client.

Follow the green line. The client gets a manifest from the origin. It lists the size and hash of each chunk. The hash is a digital fingerprint. The blue arrows carry the chunks themselves. Whichever edge sends the data, the client checks it against the same manifest.

## 3. CDN and cache

Each edge has one cache for all files. We count capacity in chunks and identify each chunk by its file identifier and chunk number. A hit or a write marks that chunk as the most recently used. When the cache overflows, we evict the least recently used chunk.

One lock protects lookup and ordering. On a miss, we release it before contacting the origin. Other requests can still hit the cache. We verify length and hash before insertion. Concurrent misses may trigger duplicate fetches.

## 4. Measurement and load

We measure probe time from connection start to the last byte. That includes connection setup and server processing as well as the network round trip.

To measure goodput, we divide verified bits by the full request time in seconds. Waiting for the origin on a cache miss lowers the measured rate.

Our exponentially weighted moving average smooths ordinary fluctuations. We give more weight to slowdowns and strong recoveries so the scheduler can respond quickly.

We subtract our own share of server slots from the smoothed occupancy. The scheduler already accounts for our transfers separately. Once other clients occupy more than half the slots, the penalty rises faster because new requests face more competition.

## 5. Scheduling and concurrency

Each request needs a global slot and a server slot. Each chunk gets one active request. We choose the eligible server with the lowest cost.

Starting on the left, we estimate time from chunk size and smoothed goodput. Our transfers compete for bandwidth, so each adds fifty-five percent of the transfer time. Fixed delay stays unchanged. We apply the external load penalty. A probe failure can be temporary, so we raise the cost by thirty-five percent and keep the server eligible.

We periodically try idle servers. Fresh measurements bring traffic back when they recover. With one slot and at least two chunks left, a drop below sixty-five percent of our previous estimate triggers an early trial elsewhere.

Independent paths can add bandwidth. Here, the shared green link limits their combined rate.

## 6. Integrity and recovery

We limit connection time and gaps between reads. A trickle of bytes can keep resetting the idle timer, so we give the entire response body a deadline too. A final deadline covers the download.

A busy server enters cooldown. Its retry delay applies only to that server. Afterward, one verified trial restores normal use. If a transfer stalls or ends early, we retry the whole chunk after a short wait, preferably elsewhere. If a complete reply fails verification, we quarantine that server for this download.

Chunks can arrive out of order. The byte offset equals the chunk number times the standard chunk size. Correct chunks can still land in the wrong place, so we check the full length and hash of the temporary file. Only then do we replace the original in one step. If we fail, the old file stays intact.
