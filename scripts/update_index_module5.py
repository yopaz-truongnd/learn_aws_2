with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">05</span> Databases</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="05-Database/README.md" data-title="Module 05: Databases"><span class="icon" style="background:rgba(124,58,237,0.18);">05</span> Databases <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 05 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 05 links
old_m05_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/database.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m05_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/database.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="05-Database/ULTRA-FAST-LEARN.md" data-title="Module 05: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="05-Database/ULTRA-FAST-LEARN.vi.md" data-title="Module 05: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="05-Database/FAST-LEARN.md" data-title="Module 05: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="05-Database/FAST-LEARN.vi.md" data-title="Module 05: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="05-Database/README.md" data-title="Module 05: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="05-Database/DIAGRAMS.md" data-title="Module 05: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="05-Database/PRACTICE-QUESTIONS.md" data-title="Module 05: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="05-Database/PRACTICE-QUESTIONS.vi.md" data-title="Module 05: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (22 câu)</a>
          </div>"""

assert old_m05_links in content, "Old Module 05 links not found"
content = content.replace(old_m05_links, new_m05_links)

# 3. Search array
old_search = "{ label: 'Module 05 — Databases', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/05-Database/README.md', icon: 'fas fa-table' },"
new_search = """{ label: 'Module 05 — Databases (Tiếng Việt)', href: '#', dataMd: '05-Database/FAST-LEARN.vi.md', icon: 'fas fa-table' },
    { label: 'Module 05 — Databases (English)', href: '#', dataMd: '05-Database/README.md', icon: 'fas fa-table' },"""

assert old_search in content, "Old search entry for Module 05 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('04-Storage/')"
new_lang_check = "filePath.startsWith('04-Storage/') || filePath.startsWith('05-Database/')"

assert old_lang_check in content, "Lang check for Module 04 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 05!")
