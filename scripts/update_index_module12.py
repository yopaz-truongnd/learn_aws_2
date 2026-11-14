with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">12</span> Architecture</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="12-Architecture-Patterns/README.md" data-title="Module 12: Architecture Patterns"><span class="icon" style="background:rgba(124,58,237,0.18);">12</span> Architecture <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 12 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 12 links
old_m12_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/architecture.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m12_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/architecture.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="12-Architecture-Patterns/ULTRA-FAST-LEARN.md" data-title="Module 12: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="12-Architecture-Patterns/ULTRA-FAST-LEARN.vi.md" data-title="Module 12: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="12-Architecture-Patterns/FAST-LEARN.md" data-title="Module 12: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="12-Architecture-Patterns/FAST-LEARN.vi.md" data-title="Module 12: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="12-Architecture-Patterns/README.md" data-title="Module 12: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="12-Architecture-Patterns/DIAGRAMS.md" data-title="Module 12: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="12-Architecture-Patterns/PRACTICE-QUESTIONS.md" data-title="Module 12: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="12-Architecture-Patterns/PRACTICE-QUESTIONS.vi.md" data-title="Module 12: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (20 câu)</a>
          </div>"""

assert old_m12_links in content, "Old Module 12 links not found"
content = content.replace(old_m12_links, new_m12_links)

# 3. Search array
old_search = "{ label: 'Module 12 — Architecture Patterns', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/12-Architecture-Patterns/README.md', icon: 'fas fa-project-diagram' },"
new_search = """{ label: 'Module 12 — Architecture Patterns (Tiếng Việt)', href: '#', dataMd: '12-Architecture-Patterns/FAST-LEARN.vi.md', icon: 'fas fa-project-diagram' },
    { label: 'Module 12 — Architecture Patterns (English)', href: '#', dataMd: '12-Architecture-Patterns/README.md', icon: 'fas fa-project-diagram' },"""

assert old_search in content, "Old search entry for Module 12 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('11-Analytics/')"
new_lang_check = "filePath.startsWith('11-Analytics/') || filePath.startsWith('12-Architecture-Patterns/')"

assert old_lang_check in content, "Lang check for Module 11 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 12!")
