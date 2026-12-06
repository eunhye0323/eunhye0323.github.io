"""Refresh IITP slide previews and their Markdown galleries.
Requires: pip install pypdfium2 Pillow
Run from the repository root: python3 scripts/render-iitp-slides.py
"""
from pathlib import Path
from urllib.parse import quote
import re
import argparse
import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'src/content/projects/mri-longitudinal-generation.md'
DECKS = [
    ('iitp-survey', 'IITP_설문조사분석.pdf', 'IITP Survey Analysis', 'IITP 설문조사 분석',
     '## 3) User Survey and Technical Report', '## 3) 활용 수요 조사 및 기술문서 작성'),
    ('iitp-outcomes', 'IITP_정량성과정리.pdf', 'IITP Quantitative Research Outcomes', 'IITP 정량성과 정리',
     '## 4) Project Reporting and Patent Searches', '## 4) 과제 성과 보고 및 선행 특허 조사'),
]
parser = argparse.ArgumentParser()
parser.add_argument('--deck', choices=[d[0] for d in DECKS])
args = parser.parse_args()
if args.deck:
    DECKS = [d for d in DECKS if d[0] == args.deck]
content = CONTENT.read_text()
for slug, filename, en, ko, en_heading, ko_heading in DECKS:
    output = ROOT / 'public/images' / slug
    output.mkdir(parents=True, exist_ok=True)
    doc = pdfium.PdfDocument(ROOT / 'public/pdf' / filename)
    sizes = []
    for i in range(len(doc)):
        page = doc[i]
        bitmap = page.render(scale=2)
        img = bitmap.to_pil()
        img.save(output / f'page-{i+1:02}.webp', 'WEBP', quality=90, method=6)
        sizes.append(img.size)
        bitmap.close()
        page.close()
    count = len(doc)
    doc.close()
    print(f'{filename}: {count} slides')
    for lang, title, heading in [('en', en, en_heading), ('ko', ko, ko_heading)]:
        previous, nxt, fullscreen, open_pdf = (
            ('Previous', 'Next', 'Full Screen', 'Open PDF') if lang == 'en' else
            ('이전', '다음', '전체 화면', 'PDF 열기'))
        url = '/pdf/' + quote(filename)
        width, height = sizes[0]
        paper_class = ' pdf-paper-deck' if height > width else ''
        parts = [f'<image-carousel class="sstdv-carousel pdf-slide-deck{paper_class}" style="--pdf-page-ratio:{width} / {height};" data-deck="{slug}" role="region" aria-label="{title}">',
                 f'  <div class="pdf-deck-header"><div class="pdf-deck-title">{title}</div><button type="button" data-fullscreen aria-pressed="false" hidden>{fullscreen}</button></div>']
        for i, (w, h) in enumerate(sizes, 1):
            alt = f'{title} — {i} / {count}'
            parts.append(f'  <figure class="sstdv-slide"><img src="/images/{slug}/page-{i:02}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy" /></figure>')
        parts += [f'''  <div class="sstdv-carousel-controls" hidden>
    <button type="button" data-prev>← {previous}</button>
    <span data-status aria-live="polite" aria-atomic="true">1 / {count}</span>
    <button type="button" data-next>{nxt} →</button>
  </div>
  <div class="technical-report-actions">
    <a href="{url}" target="_blank" rel="noopener noreferrer">{open_pdf} ↗</a>
  </div>
</image-carousel>''']
        start_marker = f'<!-- {slug}-{lang}:start -->'
        end_marker = f'<!-- {slug}-{lang}:end -->'
        block = start_marker + '\n' + '\n'.join(parts) + '\n' + end_marker
        if start_marker in content:
            content = re.sub(re.escape(start_marker) + r'.*?' + re.escape(end_marker), lambda _: block, content, flags=re.S)
        else:
            start = content.index(heading)
            end = content.find('\n## ', start + len(heading))
            if end == -1:
                end = len(content)
            content = content[:end].rstrip() + '\n\n' + block + '\n\n' + content[end:].lstrip()
CONTENT.write_text(content.rstrip() + '\n')
