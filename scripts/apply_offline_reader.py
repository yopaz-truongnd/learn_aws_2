import os

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. CSS
css_addon = """
    /* ── MARKDOWN OFFLINE READER ── */
    .md-reader-overlay {
      position: fixed;
      inset: 0;
      background: rgba(9, 9, 15, 0.96);
      backdrop-filter: blur(10px);
      z-index: 9999;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      animation: fadeIn 0.2s ease-out;
    }
    @keyframes fadeIn { from { opacity: 0; transform: scale(0.99); } to { opacity: 1; transform: scale(1); } }
    .md-reader-container {
      display: flex;
      flex-direction: column;
      height: 100vh;
      width: 100%;
      max-width: 1100px;
      margin: 0 auto;
      background: var(--bg-secondary);
      border-left: 1px solid var(--border);
      border-right: 1px solid var(--border);
      box-shadow: 0 0 50px rgba(0,0,0,0.8);
    }
    .md-reader-header {
      height: 64px;
      min-height: 64px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 1.5rem;
      border-bottom: 1px solid var(--border);
      background: var(--bg-primary);
    }
    .md-reader-title-box {
      display: flex;
      align-items: center;
      gap: 0.85rem;
      overflow: hidden;
    }
    .md-reader-btn {
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      background: var(--accent);
      color: #fff;
      border: none;
      border-radius: 8px;
      padding: 0.45rem 0.9rem;
      font-size: 0.85rem;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s;
    }
    .md-reader-btn:hover {
      background: #6d28d9;
      transform: translateY(-1px);
    }
    .md-reader-title-text {
      font-weight: 700;
      font-size: 1rem;
      color: var(--text-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 320px;
    }
    .md-reader-path {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.75rem;
      color: var(--accent-light);
      background: rgba(124, 58, 237, 0.15);
      padding: 3px 8px;
      border-radius: 5px;
      border: 1px solid rgba(124, 58, 237, 0.3);
      white-space: nowrap;
    }
    .md-reader-actions {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }
    .md-reader-btn-secondary {
      color: var(--text-secondary);
      font-size: 0.82rem;
      text-decoration: none;
      padding: 5px 10px;
      border: 1px solid var(--border);
      border-radius: 6px;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      cursor: pointer;
      background: transparent;
      transition: all 0.2s;
    }
    .md-reader-btn-secondary:hover {
      color: var(--text-primary);
      border-color: var(--accent);
    }
    .md-reader-close-btn {
      background: transparent;
      border: none;
      color: var(--text-muted);
      font-size: 1.8rem;
      cursor: pointer;
      line-height: 1;
      padding: 2px 6px;
      transition: color 0.2s;
    }
    .md-reader-close-btn:hover {
      color: var(--danger);
    }
    .md-reader-body {
      flex: 1;
      overflow-y: auto;
      padding: 2.5rem 3rem 6rem 3rem;
      line-height: 1.8;
      color: var(--text-primary);
    }
    /* Markdown Elements Styling */
    .markdown-body h1, .markdown-body h2, .markdown-body h3, .markdown-body h4 {
      color: #fff;
      margin-top: 2.2rem;
      margin-bottom: 1rem;
      font-weight: 700;
    }
    .markdown-body h1 { font-size: 2.1rem; border-bottom: 2px solid var(--border); padding-bottom: 0.6rem; }
    .markdown-body h2 { font-size: 1.5rem; border-bottom: 1px solid var(--border); padding-bottom: 0.4rem; color: var(--accent-light); }
    .markdown-body h3 { font-size: 1.25rem; color: #e0e7ff; }
    .markdown-body p, .markdown-body ul, .markdown-body ol {
      margin-bottom: 1.2rem;
    }
    .markdown-body ul, .markdown-body ol {
      padding-left: 2rem;
    }
    .markdown-body li {
      margin-bottom: 0.4rem;
    }
    .markdown-body a {
      color: var(--accent-light);
      text-decoration: underline;
    }
    .markdown-body code {
      font-family: 'JetBrains Mono', monospace;
      background: rgba(124, 58, 237, 0.18);
      color: #f3e8ff;
      padding: 0.2em 0.45em;
      border-radius: 4px;
      font-size: 0.88em;
    }
    .markdown-body pre {
      background: #09090f !important;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.2rem;
      overflow-x: auto;
      margin-bottom: 1.5rem;
    }
    .markdown-body pre code {
      background: transparent !important;
      padding: 0;
      font-size: 0.9em;
      color: #c4b5fd;
    }
    .markdown-body table {
      width: 100%;
      border-collapse: collapse;
      margin-bottom: 1.5rem;
      overflow-x: auto;
      display: block;
    }
    .markdown-body th, .markdown-body td {
      border: 1px solid var(--border);
      padding: 0.75rem 1rem;
      text-align: left;
    }
    .markdown-body th {
      background: rgba(124, 58, 237, 0.18);
      font-weight: 600;
      color: #fff;
    }
    .markdown-body tr:nth-child(even) {
      background: rgba(255, 255, 255, 0.02);
    }
    .markdown-body blockquote {
      border-left: 4px solid var(--accent);
      padding-left: 1.2rem;
      color: var(--text-secondary);
      background: rgba(124, 58, 237, 0.06);
      padding-top: 0.6rem;
      padding-bottom: 0.6rem;
      margin-bottom: 1.5rem;
      border-radius: 0 8px 8px 0;
    }
    .markdown-body hr {
      border: 0;
      height: 1px;
      background: var(--border);
      margin: 2.5rem 0;
    }
    .markdown-body .mermaid {
      background: #09090f;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.5rem;
      margin: 1.8rem 0;
      display: flex;
      justify-content: center;
      overflow-x: auto;
    }
"""

if '/* ── MARKDOWN OFFLINE READER ── */' not in content:
    content = content.replace('  </style>', css_addon + '\n  </style>', 1)

# 2. Sidebar link for Module 01
old_sidebar_link = '<a class="sidebar-link" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/README.md" target="_blank"><span class="icon" style="background:rgba(124,58,237,0.18);">01</span> AWS Fundamentals</a>'
new_sidebar_link = '<a class="sidebar-link" href="#" data-md="01-AWS-Fundamentals/README.md" data-title="Module 01: AWS Fundamentals"><span class="icon" style="background:rgba(124,58,237,0.18);">01</span> AWS Fundamentals <span style="font-size:0.65rem;color:var(--success);margin-left:auto;font-weight:700;">🇻🇳 + 🇬🇧</span></a>'
if old_sidebar_link in content:
    content = content.replace(old_sidebar_link, new_sidebar_link, 1)

# 3. Module 01 card links (Both EN and VI buttons)
old_card_links = """            <a class="module-link ml-ultra" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/ULTRA-FAST-LEARN.md" target="_blank">🚀 Ultra</a>
            <a class="module-link ml-fast" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/FAST-LEARN.md" target="_blank">⚡ Fast</a>
            <a class="module-link ml-full" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/README.md" target="_blank">📄 Full</a>
            <a class="module-link ml-diagrams" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/DIAGRAMS.md" target="_blank">📊 Diagrams</a>
            <a class="module-link ml-practice" href="https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/PRACTICE-QUESTIONS.md" target="_blank">❓ Practice</a>"""

new_card_links = """            <a class="module-link ml-ultra" href="#" data-md="01-AWS-Fundamentals/ULTRA-FAST-LEARN.md" data-title="Module 01: Ultra-Fast Learn">🚀 Ultra (EN)</a>
            <a class="module-link ml-ultra" href="#" data-md="01-AWS-Fundamentals/ULTRA-FAST-LEARN.vi.md" data-title="Module 01: Tóm Tắt Siêu Tốc (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Siêu Tốc</a>
            <a class="module-link ml-fast" href="#" data-md="01-AWS-Fundamentals/FAST-LEARN.md" data-title="Module 01: Fast-Learn">⚡ Fast (EN)</a>
            <a class="module-link ml-fast" href="#" data-md="01-AWS-Fundamentals/FAST-LEARN.vi.md" data-title="Module 01: Học Nhanh (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Học Nhanh</a>
            <a class="module-link ml-full" href="#" data-md="01-AWS-Fundamentals/README.md" data-title="Module 01: Full Guide">📄 Full</a>
            <a class="module-link ml-diagrams" href="#" data-md="01-AWS-Fundamentals/DIAGRAMS.md" data-title="Module 01: Diagrams">📊 Diagrams</a>
            <a class="module-link ml-practice" href="#" data-md="01-AWS-Fundamentals/PRACTICE-QUESTIONS.md" data-title="Module 01: Practice Questions">❓ Test (EN)</a>
            <a class="module-link ml-practice" href="#" data-md="01-AWS-Fundamentals/PRACTICE-QUESTIONS.vi.md" data-title="Module 01: Bộ Đề Ôn Luyện (Tiếng Việt)" style="border-color:rgba(52,211,153,0.5);color:var(--success);">🇻🇳 Đề Thi (27 câu)</a>"""

if old_card_links in content:
    content = content.replace(old_card_links, new_card_links, 1)

# 4. Search Data for Module 01
old_search_item = "{ label: 'Module 01 — AWS Fundamentals', href: 'https://github.com/ChathurangaVKD/AWS-Certified-Solutions-Architect-Associate-SAA-C03/blob/main/01-AWS-Fundamentals/README.md', icon: 'fas fa-cloud' }"
new_search_item = """{ label: 'Module 01 — AWS Fundamentals (Tiếng Việt)', href: '#', dataMd: '01-AWS-Fundamentals/FAST-LEARN.vi.md', icon: 'fas fa-cloud' },
    { label: 'Module 01 — AWS Fundamentals (English)', href: '#', dataMd: '01-AWS-Fundamentals/README.md', icon: 'fas fa-cloud' }"""
if old_search_item in content:
    content = content.replace(old_search_item, new_search_item, 1)

# 5. Search results renderer replacement
old_search_render = """    searchResults.innerHTML = matches.map(m =>
      `<a class="search-item" href="${m.href}"><i class="${m.icon}"></i>${m.label}</a>`
    ).join('');"""

new_search_render = """    searchResults.innerHTML = matches.map(m =>
      m.dataMd
        ? `<a class="search-item" href="#" data-md="${m.dataMd}" data-title="${m.label}"><i class="${m.icon}"></i>${m.label} <span style="font-size:0.7rem;color:var(--success);margin-left:auto;font-weight:600;">(Offline)</span></a>`
        : `<a class="search-item" href="${m.href}"><i class="${m.icon}"></i>${m.label}</a>`
    ).join('');"""

if old_search_render in content:
    content = content.replace(old_search_render, new_search_render, 1)

# 6. Modal and reader scripts before </body>
modal_and_scripts = """
<!-- ── MARKDOWN OFFLINE READER MODAL ── -->
<div id="md-reader" class="md-reader-overlay" style="display:none;">
  <div class="md-reader-container">
    <div class="md-reader-header">
      <div class="md-reader-title-box">
        <button class="md-reader-btn" onclick="closeReader()"><i class="fas fa-arrow-left"></i> Quay lại</button>
        <span id="md-reader-title" class="md-reader-title-text"></span>
        <span id="md-reader-filename" class="md-reader-path"></span>
      </div>
      <div class="md-reader-actions">
        <button id="md-reader-lang-btn" class="md-reader-btn-secondary" style="display:none;" onclick="toggleDocLang()"><i class="fas fa-language"></i> <span id="md-reader-lang-text">Bản Tiếng Việt</span></button>
        <a id="md-reader-github-link" href="#" target="_blank" class="md-reader-btn-secondary" title="Xem trên GitHub"><i class="fab fa-github"></i> GitHub</a>
        <button class="md-reader-close-btn" onclick="closeReader()" title="Đóng (Esc)">&times;</button>
      </div>
    </div>
    <div id="md-reader-body" class="md-reader-body markdown-body">
      <div id="md-reader-content"></div>
    </div>
  </div>
</div>

<script src="marked.min.js"></script>
<script src="mermaid.min.js"></script>
<script>
  // ── OFFLINE MARKDOWN READER LOGIC ──
  const mdReader = document.getElementById('md-reader');
  const mdContent = document.getElementById('md-reader-content');
  const mdBody = document.getElementById('md-reader-body');
  const mdTitle = document.getElementById('md-reader-title');
  const mdFilename = document.getElementById('md-reader-filename');
  const mdGithubLink = document.getElementById('md-reader-github-link');
  const mdLangBtn = document.getElementById('md-reader-lang-btn');
  const mdLangText = document.getElementById('md-reader-lang-text');

  let currentDocPath = '';
  let currentDocTitle = '';

  if (window.mermaid) {
    mermaid.initialize({
      startOnLoad: false,
      theme: 'dark',
      securityLevel: 'loose',
      themeVariables: {
        darkMode: true,
        background: '#09090f',
        primaryColor: '#7c3aed',
        primaryTextColor: '#e9e7ff',
        primaryBorderColor: '#6366f1',
        lineColor: '#a78bfa'
      }
    });
  }

  function updateLangSwitchButton(filePath) {
    if (filePath.endsWith('.vi.md')) {
      const enPath = filePath.replace('.vi.md', '.md');
      mdLangBtn.style.display = 'inline-flex';
      mdLangText.textContent = '🇬🇧 English Version';
      mdLangBtn.onclick = () => openReader(enPath, currentDocTitle.replace('(Tiếng Việt)', '(English)'));
    } else if (filePath.endsWith('.md')) {
      const viPath = filePath.replace('.md', '.vi.md');
      // Show VI button for modules that have VI translation
      if (filePath.startsWith('01-AWS-Fundamentals/')) {
        mdLangBtn.style.display = 'inline-flex';
        mdLangText.textContent = '🇻🇳 Bản Tiếng Việt';
        mdLangBtn.onclick = () => openReader(viPath, currentDocTitle + ' (Tiếng Việt)');
      } else {
        mdLangBtn.style.display = 'none';
      }
    } else {
      mdLangBtn.style.display = 'none';
    }
  }

  async function openReader(filePath, title) {
    if (!filePath) return;
    currentDocPath = filePath;
    currentDocTitle = title || filePath;
    mdReader.style.display = 'flex';
    document.body.style.overflow = 'hidden';
    mdTitle.textContent = currentDocTitle;
    mdFilename.textContent = filePath;
    mdGithubLink.href = 'https://github.com/yopaz-truongnd/learn_aws_2/blob/main/' + filePath;
    updateLangSwitchButton(filePath);

    mdContent.innerHTML = '<div style="text-align:center;padding:5rem 0;color:var(--text-secondary);"><i class="fas fa-spinner fa-spin fa-2x"></i><p style="margin-top:1rem;">Đang tải tài liệu offline...</p></div>';

    try {
      const res = await fetch(filePath);
      if (!res.ok) throw new Error('Không thể tải file: ' + res.status + ' ' + res.statusText);
      const text = await res.text();

      if (window.marked) {
        mdContent.innerHTML = marked.parse(text);
      } else {
        mdContent.innerHTML = '<pre>' + text.replace(/</g, '&lt;').replace(/>/g, '&gt;') + '</pre>';
      }

      // Convert mermaid code blocks for rendering
      const mermaidBlocks = mdContent.querySelectorAll('pre code.language-mermaid');
      mermaidBlocks.forEach(block => {
        const pre = block.parentElement;
        pre.className = 'mermaid';
        pre.textContent = block.textContent;
      });

      // Render mermaid diagrams
      if (window.mermaid && mdContent.querySelectorAll('.mermaid').length > 0) {
        try {
          await mermaid.run({
            nodes: mdContent.querySelectorAll('.mermaid')
          });
        } catch (mErr) {
          console.warn('Mermaid render error:', mErr);
        }
      }

      mdBody.scrollTop = 0;
    } catch (err) {
      mdContent.innerHTML = `
        <div style="background:rgba(248,113,113,0.1);border:1px solid var(--danger);border-radius:8px;padding:1.5rem;margin:2rem 0;color:#fca5a5;">
          <h3><i class="fas fa-exclamation-triangle"></i> Lỗi khi mở tài liệu offline</h3>
          <p style="margin-top:0.5rem;">${err.message}</p>
          <p style="margin-top:0.5rem;font-size:0.85rem;color:var(--text-secondary);">Gợi ý: Trình duyệt không cho đọc file khi mở trực tiếp <code>index.html</code>. Hãy chạy <code>run_study.bat</code> (hoặc <code>python -m http.server 8000</code> trong thư mục dự án) rồi mở <code>http://127.0.0.1:8000</code>.</p>
          <a href="${mdGithubLink.href}" target="_blank" class="nav-btn primary" style="display:inline-block;margin-top:1rem;color:#fff;">Mở online trên GitHub</a>
        </div>
      `;
    }
  }

  function closeReader() {
    mdReader.style.display = 'none';
    document.body.style.overflow = '';
  }

  // Intercept anchor clicks inside markdown for smooth scrolling
  mdBody.addEventListener('click', (e) => {
    const a = e.target.closest('a');
    if (!a) return;
    const href = a.getAttribute('href');
    if (!href) return;
    if (href.startsWith('#')) {
      e.preventDefault();
      const targetId = href.slice(1);
      const targetEl = document.getElementById(targetId) || document.querySelector(`[name="${targetId}"]`);
      if (targetEl) targetEl.scrollIntoView({ behavior: 'smooth' });
    }
  });

  // Global escape key to close reader
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && mdReader.style.display === 'flex') {
      closeReader();
    }
  });

  // Event delegation for links pointing to local markdown
  document.addEventListener('click', (e) => {
    const link = e.target.closest('a[data-md]');
    if (link) {
      e.preventDefault();
      const mdPath = link.getAttribute('data-md');
      const title = link.getAttribute('data-title') || link.textContent.trim();
      openReader(mdPath, title);
    }
  });
</script>
"""

if '<!-- ── MARKDOWN OFFLINE READER MODAL ── -->' not in content:
    content = content.replace('</body>', modal_and_scripts + '\n</body>', 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated index.html successfully with VI & EN support!')
