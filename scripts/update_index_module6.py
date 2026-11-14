with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">06</span> Networking</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="06-Networking/README.md" data-title="Module 06: Networking"><span class="icon" style="background:rgba(124,58,237,0.18);">06</span> Networking <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 06 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 06 links
old_m06_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/networking.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m06_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/networking.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="06-Networking/ULTRA-FAST-LEARN.md" data-title="Module 06: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="06-Networking/ULTRA-FAST-LEARN.vi.md" data-title="Module 06: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="06-Networking/FAST-LEARN.md" data-title="Module 06: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="06-Networking/FAST-LEARN.vi.md" data-title="Module 06: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="06-Networking/README.md" data-title="Module 06: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="06-Networking/DIAGRAMS.md" data-title="Module 06: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="06-Networking/PRACTICE-QUESTIONS.md" data-title="Module 06: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="06-Networking/PRACTICE-QUESTIONS.vi.md" data-title="Module 06: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (21 câu)</a>
          </div>"""

assert old_m06_links in content, "Old Module 06 links not found"
content = content.replace(old_m06_links, new_m06_links)

# 3. Search array
old_search = "{ label: 'Module 06 — Networking (VPC)', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/06-Networking/README.md', icon: 'fas fa-network-wired' },"
new_search = """{ label: 'Module 06 — Networking (Tiếng Việt)', href: '#', dataMd: '06-Networking/FAST-LEARN.vi.md', icon: 'fas fa-network-wired' },
    { label: 'Module 06 — Networking (English)', href: '#', dataMd: '06-Networking/README.md', icon: 'fas fa-network-wired' },"""

assert old_search in content, "Old search entry for Module 06 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('05-Database/')"
new_lang_check = "filePath.startsWith('05-Database/') || filePath.startsWith('06-Networking/')"

assert old_lang_check in content, "Lang check for Module 05 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 06!")
