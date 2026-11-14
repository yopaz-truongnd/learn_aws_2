with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">10</span> Migration</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="10-Migration/README.md" data-title="Module 10: Migration"><span class="icon" style="background:rgba(124,58,237,0.18);">10</span> Migration <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 10 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 10 links
old_m10_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/migration.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m10_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/migration.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="10-Migration/ULTRA-FAST-LEARN.md" data-title="Module 10: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="10-Migration/ULTRA-FAST-LEARN.vi.md" data-title="Module 10: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="10-Migration/FAST-LEARN.md" data-title="Module 10: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="10-Migration/FAST-LEARN.vi.md" data-title="Module 10: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="10-Migration/README.md" data-title="Module 10: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="10-Migration/DIAGRAMS.md" data-title="Module 10: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="10-Migration/PRACTICE-QUESTIONS.md" data-title="Module 10: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="10-Migration/PRACTICE-QUESTIONS.vi.md" data-title="Module 10: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (20 câu)</a>
          </div>"""

assert old_m10_links in content, "Old Module 10 links not found"
content = content.replace(old_m10_links, new_m10_links)

# 3. Search array
old_search = "{ label: 'Module 10 — Migration & Transfer', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/10-Migration/README.md', icon: 'fas fa-exchange-alt' },"
new_search = """{ label: 'Module 10 — Migration & Transfer (Tiếng Việt)', href: '#', dataMd: '10-Migration/FAST-LEARN.vi.md', icon: 'fas fa-exchange-alt' },
    { label: 'Module 10 — Migration & Transfer (English)', href: '#', dataMd: '10-Migration/README.md', icon: 'fas fa-exchange-alt' },"""

assert old_search in content, "Old search entry for Module 10 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('09-Monitoring/')"
new_lang_check = "filePath.startsWith('09-Monitoring/') || filePath.startsWith('10-Migration/')"

assert old_lang_check in content, "Lang check for Module 09 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 10!")
