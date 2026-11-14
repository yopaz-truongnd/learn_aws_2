with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Sidebar link
old_sidebar = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">14</span> Practice</a>'
new_sidebar = '<a class="sidebar-link" href="#" data-md="14-Practice/README.md" data-title="Module 14: Practice & Exam Prep"><span class="icon" style="background:rgba(124,58,237,0.18);">14</span> Practice <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'

assert old_sidebar in content, "Old sidebar link for Module 14 not found"
content = content.replace(old_sidebar, new_sidebar)

# 2. Module 14 links
old_m14_links = """          <div class="module-links">
            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/FLASHCARDS.md" target="_blank">🃏 Flashcards</a>
          </div>"""

new_m14_links = """          <div class="module-links">
            <a class="module-link ml-ultra" href="#" data-md="14-Practice/ULTRA-FAST-LEARN.md" data-title="Module 14: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="14-Practice/ULTRA-FAST-LEARN.vi.md" data-title="Module 14: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="14-Practice/FAST-LEARN.md" data-title="Module 14: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="14-Practice/FAST-LEARN.vi.md" data-title="Module 14: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="14-Practice/README.md" data-title="Module 14: Full Guide">📄 Full</a>
            <a class="module-link ml-practice" href="#" data-md="14-Practice/PRACTICE-QUESTIONS.md" data-title="Module 14: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="14-Practice/PRACTICE-QUESTIONS.vi.md" data-title="Module 14: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (15 câu)</a>
            <a class="module-link ml-practice" href="#" data-md="14-Practice/FLASHCARDS.md" data-title="Module 14: Flashcards">🃏 Flashcards (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="14-Practice/FLASHCARDS.vi.md" data-title="Module 14: Thẻ Ghi Nhớ (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Flashcards</a>
          </div>"""

assert old_m14_links in content, "Old Module 14 links not found"
content = content.replace(old_m14_links, new_m14_links)

# 3. Search array
old_search = "{ label: 'Module 14 — Practice & Exam Prep', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/14-Practice/README.md', icon: 'fas fa-pencil-alt' },"
new_search = """{ label: 'Module 14 — Practice & Exam Prep (Tiếng Việt)', href: '#', dataMd: '14-Practice/FAST-LEARN.vi.md', icon: 'fas fa-pencil-alt' },
    { label: 'Module 14 — Practice & Exam Prep (English)', href: '#', dataMd: '14-Practice/README.md', icon: 'fas fa-pencil-alt' },"""

assert old_search in content, "Old search entry for Module 14 not found"
content = content.replace(old_search, new_search)

# 4. updateLangSwitchButton
old_lang_check = "filePath.startsWith('13-Cost-Optimization/')"
new_lang_check = "filePath.startsWith('13-Cost-Optimization/') || filePath.startsWith('14-Practice/')"

assert old_lang_check in content, "Lang check for Module 13 not found"
content = content.replace(old_lang_check, new_lang_check)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html updated for Module 14!")
