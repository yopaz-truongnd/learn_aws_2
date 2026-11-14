with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">07</span> Security</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="07-Security/README.md" data-title="Module 07: Security"><span class="icon" style="background:rgba(124,58,237,0.18);">07</span> Security <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 07 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 07 links
old_m07_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/security.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m07_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/security.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="07-Security/ULTRA-FAST-LEARN.md" data-title="Module 07: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="07-Security/ULTRA-FAST-LEARN.vi.md" data-title="Module 07: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="07-Security/FAST-LEARN.md" data-title="Module 07: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="07-Security/FAST-LEARN.vi.md" data-title="Module 07: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="07-Security/README.md" data-title="Module 07: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="07-Security/DIAGRAMS.md" data-title="Module 07: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="07-Security/PRACTICE-QUESTIONS.md" data-title="Module 07: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="07-Security/PRACTICE-QUESTIONS.vi.md" data-title="Module 07: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (25 câu)</a>
          </div>"""

assert old_m07_links in content, "Old Module 07 links not found"
content = content.replace(old_m07_links, new_m07_links)

# 3. Search array
old_search = "{ label: 'Module 07 — Security', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/07-Security/README.md', icon: 'fas fa-shield-alt' },"
new_search = """{ label: 'Module 07 — Security (Tiếng Việt)', href: '#', dataMd: '07-Security/FAST-LEARN.vi.md', icon: 'fas fa-shield-alt' },
    { label: 'Module 07 — Security (English)', href: '#', dataMd: '07-Security/README.md', icon: 'fas fa-shield-alt' },"""

assert old_search in content, "Old search entry for Module 07 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('06-Networking/')"
new_lang_check = "filePath.startsWith('06-Networking/') || filePath.startsWith('07-Security/')"

assert old_lang_check in content, "Lang check for Module 06 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 07!")
