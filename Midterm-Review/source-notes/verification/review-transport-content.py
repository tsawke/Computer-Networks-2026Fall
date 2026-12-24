from pathlib import Path

path = Path(__file__).resolve().parents[2] / 'interactive' / 'transport_content.py'
text = path.read_text(encoding='utf-8')
changes = {
    "('rdt','03',": "('rdt','04',",
    "('windows','04',": "('windows','05',",
    "('tcp','05',": "('tcp','06',",
    "('timeout','06',": "('timeout','07',",
    "('flow','07',": "('flow','08',",
    "('congestion','08',": "('congestion','09',",
    'For stop-and-wait with negligible acknowledgment transmission time and no loss, let L be packet bits, R link rate, and RTT the round-trip propagation time.': 'For stop-and-wait with no loss and negligible acknowledgment transmission, processing, and queueing delays, let L be packet bits, R link rate, and RTT the round-trip propagation time.',
    'in the lecture\'s model, rwnd = RcvBuffer − (LastByteRcvd − LastByteRead), and the sender limits LastByteSent − LastByteAcked ≤ rwnd. Congestion control instead responds to network capacity; preserve that distinction.': 'in the lecture\'s simplified receive-buffer model, rwnd = RcvBuffer − (LastByteRcvd − LastByteRead), and the sender limits LastByteSent − LastByteAcked ≤ rwnd. Congestion control instead responds to network capacity. When both limits apply, a sender must respect the smaller of the congestion window and receive window; details of congestion-window dynamics depend on the specified TCP variant.',
    'TCP connection setup uses three messages. If the client initial sequence is x and the server initial sequence is y:': 'In the illustrated setup without data in the handshake, TCP connection setup uses three messages. If the client initial sequence is x and the server initial sequence is y:',
    'Either endpoint can close its sending side with FIN; an ACK of a FIN normally advances by one. A four-message close allows the other side to finish sending. TIME_WAIT helps the closing endpoint retransmit its final ACK if needed.': 'Either endpoint can close its sending side with FIN; FIN consumes one sequence number in addition to any payload bytes. A four-message close allows the other side to finish sending. TIME_WAIT helps the active closer retransmit the final ACK if the peer retransmits its FIN, and gives old duplicate segments time to expire.',
}
for old, new in changes.items():
    count = text.count(old)
    assert count == 1, f'Expected exactly one occurrence ({count}): {old}'
    text = text.replace(old, new)
path.write_text(text, encoding='utf-8')
print(f'Updated {len(changes)} reviewed passages in {path}')
