from pathlib import Path
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

root = Path(__file__).resolve().parents[2]
for filename in ('Week6-Transport.pdf', 'Week7-Transport(1).pdf'):
    source = root / 'lecs' / filename
    text = subprocess.run(['pdftotext', '-layout', str(source), '-'], check=True, capture_output=True).stdout.decode('utf-8', errors='replace')
    pages = text.split('\f')
    if not pages[-1].strip():
        pages.pop()
    print(f'\n{filename} ({len(pages)} pages)')
    for number, page in enumerate(pages, 1):
        lines = [re.sub(r'\s+', ' ', l.strip()) for l in page.splitlines() if l.strip()]
        print(f'{number:>3}: {" | ".join(lines[:3])[:220]}')
