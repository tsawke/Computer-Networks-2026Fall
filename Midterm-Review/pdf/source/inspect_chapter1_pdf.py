from pathlib import Path
import json
import pypdfium2 as pdfium
from PIL import Image, ImageOps, ImageDraw

root = Path(__file__).resolve().parent
path = root.parent / 'Chapter1-Web-Preview.zh-CN.pdf'
target = root / 'qa'
target.mkdir(exist_ok=True)
pdf = pdfium.PdfDocument(str(path))
texts = []
thumbs = []
for index, page in enumerate(pdf):
    text_page = page.get_textpage()
    text = text_page.get_text_range()
    texts.append(text)
    thumbnail = page.render(scale=.45).to_pil().convert('RGB')
    thumbnail = ImageOps.expand(thumbnail,border=(8,24,8,8),fill='white')
    ImageDraw.Draw(thumbnail).text((8,6),f'Page {index+1}',fill='black')
    thumbs.append(thumbnail)
    if index in (0,1,2,5,8,len(pdf)-1):
        page.render(scale=1.2).to_pil().save(target / f'page-{index+1:02}.png')
for start in range(0,len(thumbs),9):
    subset = thumbs[start:start+9]
    w,h = max(i.width for i in subset),max(i.height for i in subset)
    sheet = Image.new('RGB',(w*3,h*3),'#d5d5d5')
    for offset,item in enumerate(subset): sheet.paste(item,((offset%3)*w,(offset//3)*h))
    sheet.save(target / f'contact-{start+1:02}.png')
(target/'page-text.txt').write_text('\n\n'.join(f'PAGE {i+1}\n{text}' for i,text in enumerate(texts)),encoding='utf-8')
report = {'pages':len(pdf),'characters_per_page':[len(t) for t in texts],'file_bytes':path.stat().st_size,'missing_glyph_characters':sum(t.count('\ufffd') for t in texts)}
(target/'inspection.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report))
