"""Public tests for byte-range requests and responses."""
import json
from pathlib import Path
from .BasicTest import BasicTest, add_case


class TestTask4(BasicTest):
    pass


def check_case(t, case):
    e = case['expected']
    headers = [] if case['range'] is None else [('Range', case['range'])]
    t.check(t.send(case['method'], case['path'], headers=headers), e['status'],
            body=bytes.fromhex(e['body_hex']), length=e['content_length'],
            ctype=e['content_type'], head=case['method'] == 'HEAD',
            content_range=e['content_range'])


for case in json.loads(Path(__file__).with_name('public_range_cases.json').read_text(encoding='utf-8'))['cases']:
    add_case(TestTask4, case['group'], case['id'], lambda t, c=case: check_case(t, c))
