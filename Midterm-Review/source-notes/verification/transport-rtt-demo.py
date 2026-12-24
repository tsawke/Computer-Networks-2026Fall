from pathlib import Path

path = Path(__file__).resolve().parents[2] / 'interactive' / 'transport_content.py'
text = path.read_text(encoding='utf-8')
old = 'When both limits apply, a sender must respect the smaller of the congestion window and receive window; details of congestion-window dynamics depend on the specified TCP variant.'
new = 'When both limits apply, the usable sending window is based on the smaller of the congestion window and receive window; outstanding data already sent can temporarily exceed a newly reduced congestion window. Details of congestion-window dynamics depend on the specified TCP variant.'
assert text.count(old) == 1
text = text.replace(old, new)
anchor = 'After a timeout the lecture describes doubling the next timeout interval; its example increases 0.75 s to 1.5 s, then 3.0 s after another expiration.</p>'
demo = '''<div class="interactive"><h3>Try an EstimatedRTT update</h3><p>Updated estimate = (1 − α) × previous estimate + α × sample. Enter the times in milliseconds and use 0 ≤ α ≤ 1.</p><label for="rtt-old">Previous EstimatedRTT (ms)</label><input id="rtt-old" type="number" min="0" step="any" value="100"><label for="rtt-sample">SampleRTT (ms)</label><input id="rtt-sample" type="number" min="0" step="any" value="140"><label for="rtt-alpha">α</label><input id="rtt-alpha" type="number" min="0" max="1" step="any" value="0.125"><button type="button" id="rtt-calc">Update estimate</button><p id="rtt-output" aria-live="polite">With these values the updated estimate is 105 ms.</p></div>'''
assert text.count(anchor) == 1
text = text.replace(anchor, anchor + demo)
path.write_text(text, encoding='utf-8')
print('Added RTT calculator markup and clarified shrinking-window behavior.')
