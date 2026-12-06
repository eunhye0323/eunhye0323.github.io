"""Refresh bilingual GAIA paper embeds using the browser PDF viewer.
Run: python3 scripts/render-gaia-papers.py
"""
from pathlib import Path
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'src/content/projects/game-accessibility-ai.md'
PAPERS = [
    ('gaia-hcik', 'HCI Korea_게임 접근성 향상을 위한 RAG 적용 LLM 챗봇 GAIA 개발 및 평가.pdf', '[HCIK 2025] RAG-Enhanced LLM Chatbot for Game Accessibility: Development and Evaluation of GAIA'),
    ('gaia-chi', 'CHI_LBW_Press Start to Continue.pdf', '[CHI 2025 Late Breaking Work] Press Start to Continue: A Thematic Analysis of the Iterative Process of Hardcore Players with Disabilities Adapting to Gameplay Difficulties'),
]
sections = []
for lang, heading in [('en', '6) Research Papers'), ('ko', '6) 논문 원문')]:
    sections.append(f'## {heading}\n')
    open_pdf = 'Open PDF' if lang == 'en' else 'PDF 열기'
    for slug, filename, title in PAPERS:
        if slug == "gaia-hcik" and lang == "ko":
            title = "[HCIK 2025] 게임 접근성 향상을 위한 RAG 적용 LLM 챗봇 GAIA 개발 및 평가"
        parts = [f'''<div class="technical-report-viewer" data-document="{slug}">
  <div class="pdf-deck-header"><div class="pdf-deck-title">{title}</div></div>
  <iframe src="/pdf/{quote(filename)}" title="{title}" loading="lazy"></iframe>
  <div class="technical-report-actions">
    <a href="/pdf/{quote(filename)}" target="_blank" rel="noopener noreferrer">{open_pdf} ↗</a>
  </div>
</div>''']
        sections.append('\n'.join(parts)+'\n')
start, end = '<!-- gaia-papers:start -->', '<!-- gaia-papers:end -->'
block = start + '\n\n' + '\n'.join(sections) + '\n' + end
content = CONTENT.read_text()
if start in content:
    content = re.sub(re.escape(start)+r'.*?'+re.escape(end), lambda _: block, content, flags=re.S)
else:
    marker = '## 1) Research Background'
    assert content.count(marker) == 1
    content = content.replace(marker, block+'\n\n'+marker)
CONTENT.write_text(content)
