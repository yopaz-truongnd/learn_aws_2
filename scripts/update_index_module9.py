with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">09</span> Monitoring</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="09-Monitoring/README.md" data-title="Module 09: Monitoring"><span class="icon" style="background:rgba(124,58,237,0.18);">09</span> Monitoring <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 09 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 09 links
old_m09_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/monitoring.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
          </div>"""

new_m09_links = """          <div class="module-links">
            <a class="module-link ml-play" href="playbooks/monitoring.html">🎮 Playbook</a>
            <a class="module-link ml-ultra" href="#" data-md="09-Monitoring/ULTRA-FAST-LEARN.md" data-title="Module 09: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="09-Monitoring/ULTRA-FAST-LEARN.vi.md" data-title="Module 09: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="09-Monitoring/FAST-LEARN.md" data-title="Module 09: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="09-Monitoring/FAST-LEARN.vi.md" data-title="Module 09: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="09-Monitoring/README.md" data-title="Module 09: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="09-Monitoring/DIAGRAMS.md" data-title="Module 09: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="09-Monitoring/PRACTICE-QUESTIONS.md" data-title="Module 09: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="09-Monitoring/PRACTICE-QUESTIONS.vi.md" data-title="Module 09: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (20 câu)</a>
          </div>"""

assert old_m09_links in content, "Old Module 09 links not found"
content = content.replace(old_m09_links, new_m09_links)

# 3. Search array
old_search = "{ label: 'Module 09 — Monitoring', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/09-Monitoring/README.md', icon: 'fas fa-chart-bar' },"
new_search = """{ label: 'Module 09 — Monitoring (Tiếng Việt)', href: '#', dataMd: '09-Monitoring/FAST-LEARN.vi.md', icon: 'fas fa-chart-bar' },
    { label: 'Module 09 — Monitoring (English)', href: '#', dataMd: '09-Monitoring/README.md', icon: 'fas fa-chart-bar' },"""

assert old_search in content, "Old search entry for Module 09 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('08-Application-Integration/')"
new_lang_check = "filePath.startsWith('08-Application-Integration/') || filePath.startsWith('09-Monitoring/')"

assert old_lang_check in content, "Lang check for Module 08 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 09!")
