with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">08</span> App Integration</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="08-Application-Integration/README.md" data-title="Module 08: App Integration"><span class="icon" style="background:rgba(124,58,237,0.18);">08</span> App Integration <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 08 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 08 links
old_m08_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/integration.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m08_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/integration.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="08-Application-Integration/ULTRA-FAST-LEARN.md" data-title="Module 08: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="08-Application-Integration/ULTRA-FAST-LEARN.vi.md" data-title="Module 08: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="08-Application-Integration/FAST-LEARN.md" data-title="Module 08: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="08-Application-Integration/FAST-LEARN.vi.md" data-title="Module 08: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="08-Application-Integration/README.md" data-title="Module 08: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="08-Application-Integration/DIAGRAMS.md" data-title="Module 08: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="08-Application-Integration/PRACTICE-QUESTIONS.md" data-title="Module 08: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="08-Application-Integration/PRACTICE-QUESTIONS.vi.md" data-title="Module 08: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (16 câu)</a>
          </div>"""

assert old_m08_links in content, "Old Module 08 links not found"
content = content.replace(old_m08_links, new_m08_links)

# 3. Search array
old_search = "{ label: 'Module 08 — Application Integration', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/08-Application-Integration/README.md', icon: 'fas fa-plug' },"
new_search = """{ label: 'Module 08 — Application Integration (Tiếng Việt)', href: '#', dataMd: '08-Application-Integration/FAST-LEARN.vi.md', icon: 'fas fa-plug' },
    { label: 'Module 08 — Application Integration (English)', href: '#', dataMd: '08-Application-Integration/README.md', icon: 'fas fa-plug' },"""

assert old_search in content, "Old search entry for Module 08 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('07-Security/')"
new_lang_check = "filePath.startsWith('07-Security/') || filePath.startsWith('08-Application-Integration/')"

assert old_lang_check in content, "Lang check for Module 07 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 08!")
