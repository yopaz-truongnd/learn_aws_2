with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Sidebar
old_sb = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">04</span> Storage</a>'
new_sb = '<a class="sidebar-link" href="#" data-md="04-Storage/README.md" data-title="Module 04: Storage"><span class="icon" style="background:rgba(124,58,237,0.18);">04</span> Storage <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'
if old_sb in content:
    content = content.replace(old_sb, new_sb, 1)

# Card
old_card = """            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>"""

new_card = """            <a class="module-link ml-ultra" href="#" data-md="04-Storage/ULTRA-FAST-LEARN.md" data-title="Module 04: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="04-Storage/ULTRA-FAST-LEARN.vi.md" data-title="Module 04: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="04-Storage/FAST-LEARN.md" data-title="Module 04: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="04-Storage/FAST-LEARN.vi.md" data-title="Module 04: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="04-Storage/README.md" data-title="Module 04: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="04-Storage/DIAGRAMS.md" data-title="Module 04: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="04-Storage/PRACTICE-QUESTIONS.md" data-title="Module 04: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="04-Storage/PRACTICE-QUESTIONS.vi.md" data-title="Module 04: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (20 câu)</a>"""
if old_card in content:
    content = content.replace(old_card, new_card, 1)

# Search
old_search = "{ label: 'Module 04 — Storage (S3, EBS, EFS)', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/04-Storage/README.md', icon: 'fas fa-database' }"
new_search = """{ label: 'Module 04 — Storage (Tiếng Việt)', href: '#', dataMd: '04-Storage/FAST-LEARN.vi.md', icon: 'fas fa-database' },
    { label: 'Module 04 — Storage (English)', href: '#', dataMd: '04-Storage/README.md', icon: 'fas fa-database' }"""
if old_search in content:
    content = content.replace(old_search, new_search, 1)

# Lang switch check
content = content.replace("filePath.startsWith('03-Compute/')", "filePath.startsWith('03-Compute/') || filePath.startsWith('04-Storage/')")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated Module 04 in index.html successfully!')
