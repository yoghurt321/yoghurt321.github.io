/* ============================================================
   Yoghurt321 · notes
   Vanilla JS. Hash-routed, markdown-driven, no dependencies
   beyond marked (loaded before this file).
   ============================================================ */
(() => {
  'use strict';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const state = {
    articles: [],
    categories: [],
    filtered: [],
    activeTag: '全部',
    activeCategory: 'all',
    query: '',
    view: 'home',
    postPath: null,
    homeScroll: 0,
    pendingScroll: null,
    postToken: 0,
    tocButtons: [],
    headings: [],
    headingTops: [],
    postStart: 0,
    postTotal: 1,
    activeToc: -2,
  };

  const dom = {
    nav: $('#nav'),
    grid: $('#articleGrid'),
    empty: $('#emptyState'),
    filters: $('#tagFilters'),
    filterInput: $('#filterInput'),
    topicGrid: $('#topicGrid'),
    dirGrid: $('#dirGrid'),
    dirReset: $('#dirReset'),
    home: $('#view-home'),
    post: $('#view-post'),
    postTitle: $('#postTitle'),
    postCat: $('#postCat'),
    postDate: $('#postDate'),
    postTime: $('#postTime'),
    postExcerpt: $('#postExcerpt'),
    postTags: $('#postTags'),
    postContent: $('#postContent'),
    postStatus: $('#postStatus'),
    postSwitcher: $('#postSwitcher'),
    toc: $('#toc'),
    tocList: $('#tocList'),
    readBar: $('#readBar'),
    progress: $('.read-progress'),
    searchDialog: $('#searchDialog'),
    searchInput: $('#searchInput'),
    searchResults: $('#searchResults'),
    searchCount: $('#searchCount'),
    lightbox: $('#lightbox'),
    lightboxImg: $('#lightboxImg'),
    toast: $('#toast'),
    toTop: $('#toTop'),
  };

  const GLYPHS = {
    Linux: '>_', '网络': '⇄', '安全': '##', Docker: '▣', '开发': '</>',
    Android: 'ADB', Windows: '▤', '脚本': './', '系统': 'sys', '笔记': 'N',
  };

  const TINTS = {
    Linux: ['rgba(155,203,255,.18)', 'rgba(128,213,217,.1)'],
    '网络': ['rgba(155,203,255,.16)', 'rgba(183,201,217,.1)'],
    '安全': ['rgba(255,180,171,.1)', 'rgba(183,201,217,.08)'],
    Docker: ['rgba(155,203,255,.15)', 'rgba(128,213,217,.09)'],
    '开发': ['rgba(128,213,217,.13)', 'rgba(155,203,255,.1)'],
    Android: ['rgba(128,213,217,.15)', 'rgba(109,213,140,.08)'],
    Windows: ['rgba(155,203,255,.13)', 'rgba(183,201,217,.08)'],
    '脚本': ['rgba(183,201,217,.1)', 'rgba(155,203,255,.1)'],
    '系统': ['rgba(128,213,217,.12)', 'rgba(155,203,255,.08)'],
    '笔记': ['rgba(183,201,217,.1)', 'rgba(155,203,255,.06)'],
  };

  // Homepage directory: only broad groups, not every fine-grained tag.
  const DIRECTORY_GROUPS = [
    { key: 'system', name: '系统', code: 'SYS', tags: ['系统', 'Linux', 'Windows'], desc: 'Linux · Windows · 内核与进程' },
    { key: 'network', name: '网络', code: 'NET', tags: ['网络'], desc: '协议 · DNS · 端口与代理' },
    { key: 'security', name: '安全', code: 'SEC', tags: ['安全'], desc: '加密 · OpenSSL · POC' },
    { key: 'dev', name: '开发与脚本', code: 'DEV', tags: ['开发', '脚本'], desc: 'Git · 编译 · Shell 与脚本' },
    { key: 'android', name: 'Android', code: 'ADB', tags: ['Android'], desc: 'ADB · 模拟器 · 云真机' },
    { key: 'container', name: '容器', code: 'OCI', tags: ['Docker'], desc: 'Docker · Compose · 镜像' },
  ];

  const esc = (str = '') => String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');

  const encodePath = (path) => path.split('/').map(encodeURIComponent).join('/');
  const postHash = (path) => '#/p/' + path.split('/').map(encodeURIComponent).join('/');
  const fmtDate = (iso) => (iso || '').replace(/-/g, '.');
  const fmtNum = (n) => new Intl.NumberFormat('zh-CN').format(n);
  const catLabel = (cat) => (cat || '笔记').replace(/^0x[0-9a-f]+\s*/i, '') || '笔记';

  function decodePostPath(hash) {
    try {
      return hash.slice(4).split('/').map(decodeURIComponent).join('/');
    } catch (e) {
      return '';
    }
  }

  /* ---------------- theme ---------------- */
  function setTheme(theme, announce = false) {
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem('theme-m3', theme); } catch (e) { /* ignore */ }
    if (announce) toast(theme === 'light' ? '已切换到亮色模式' : '已切换到暗色模式');
  }

  $('#themeBtn')?.addEventListener('click', () => {
    setTheme(document.documentElement.dataset.theme === 'light' ? 'dark' : 'light', true);
  });

  /* ---------------- toast ---------------- */
  let toastTimer = 0;
  function toast(message, ms = 2200) {
    if (!dom.toast) return;
    dom.toast.textContent = message;
    dom.toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => dom.toast.classList.remove('show'), ms);
  }

  /* ---------------- load ---------------- */
  async function load() {
    try {
      const res = await fetch('articles.json', { cache: 'no-cache' });
      if (!res.ok) throw new Error('HTTP ' + res.status);
      const data = await res.json();
      state.articles = Array.isArray(data.articles) ? data.articles : [];
      state.categories = buildCategories();
      renderDirectory();
      initHome();
      renderTopics();
      route();
    } catch (err) {
      console.error(err);
      dom.grid.innerHTML = '';
      dom.empty.hidden = false;
      dom.empty.querySelector('p').textContent = '笔记索引加载失败，请刷新重试。';
      $('#resetFilter')?.remove();
    }
  }

  function initHome() {
    const totalChars = state.articles.reduce((sum, a) => sum + (a.chars || 0), 0);
    const counts = tagCounts();
    const setCount = (key, value) => {
      const el = $(`[data-count="${key}"]`);
      if (el) el.textContent = fmtNum(value);
    };
    setCount('articles', state.articles.length);
    setCount('chars', Math.round(totalChars / 1000));
    setCount('tags', counts.size);
    const heroCount = $('#heroCount');
    if (heroCount) heroCount.textContent = state.articles.length;
    renderFilters(counts);
    applyFilter(false);
  }

  /* ---------------- directory ---------------- */
  function categoryKey(article) {
    for (const tag of article.tags || []) {
      const group = DIRECTORY_GROUPS.find((item) => item.tags.includes(tag));
      if (group) return group.key;
    }
    return 'other';
  }

  function buildCategories() {
    return DIRECTORY_GROUPS.map((group) => {
      const count = state.articles.filter((article) => categoryKey(article) === group.key).length;
      return { ...group, count };
    }).filter((group) => group.count > 0);
  }

  function updateDirectoryUI() {
    if (!dom.dirGrid) return;
    $$('.dir-item', dom.dirGrid).forEach((item) => {
      const active = item.dataset.category === state.activeCategory;
      item.classList.toggle('active', active);
      item.setAttribute('aria-pressed', String(active));
    });
    if (dom.dirReset) dom.dirReset.hidden = state.activeCategory === 'all';

    if (!dom.filters) return;
    let chip = dom.filters.querySelector('.dir-chip');
    if (state.activeCategory === 'all') {
      if (chip) {
        chip.hidden = true;
        chip.classList.remove('active');
        chip.setAttribute('aria-pressed', 'false');
      }
      return;
    }
    const group = state.categories.find((item) => item.key === state.activeCategory);
    if (!group) return;
    if (!chip) {
      chip = document.createElement('button');
      chip.type = 'button';
      chip.className = 'chip-btn dir-chip active';
      chip.setAttribute('aria-label', '清除大类筛选');
      chip.addEventListener('click', (e) => {
        e.stopPropagation();
        state.activeCategory = 'all';
        applyFilter();
      });
    }
    chip.textContent = `${group.name} ×`;
    chip.hidden = false;
    chip.setAttribute('aria-pressed', 'true');
    dom.filters.prepend(chip);
  }

  function renderDirectory() {
    if (!dom.dirGrid) return;
    dom.dirGrid.innerHTML = state.categories.map((group) => `
      <button class="dir-item" type="button" data-category="${esc(group.key)}" aria-pressed="false">
        <span class="dir-code">${esc(group.code)}</span>
        <span class="dir-main">
          <strong>${esc(group.name)}</strong>
          <span>${group.count} 篇 · ${esc(group.desc)}</span>
        </span>
        <span class="dir-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span>
      </button>`).join('');
  }

  function selectCategory(key) {
    state.activeCategory = state.activeCategory === key ? 'all' : key;
    state.activeTag = '全部';
    state.query = '';
    if (dom.filterInput) dom.filterInput.value = '';
    applyFilter(true);
  }

  /* ---------------- tags / filters ---------------- */
  function tagCounts() {
    const map = new Map();
    state.articles.forEach((a) => (a.tags || []).forEach((t) => map.set(t, (map.get(t) || 0) + 1)));
    return new Map([...map.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'zh')));
  }

  function renderFilters(counts) {
    if (!dom.filters) return;
    const tags = [...counts.entries()].slice(0, 10);
    const items = [['全部', state.articles.length], ...tags];
    dom.filters.innerHTML = items.map(([tag, n]) => `
      <button class="chip-btn${tag === state.activeTag ? ' active' : ''}" type="button" data-tag="${esc(tag)}" aria-pressed="${tag === state.activeTag}">
        ${esc(tag)}<span class="n">${n}</span>
      </button>`).join('');
  }

  function matches(article) {
    if (state.activeCategory !== 'all' && categoryKey(article) !== state.activeCategory) return false;
    if (state.activeTag !== '全部' && !(article.tags || []).includes(state.activeTag)) return false;
    if (!state.query) return true;
    const q = state.query.toLowerCase();
    return [article.title, article.excerpt, article.category, ...(article.tags || [])]
      .join(' ').toLowerCase().includes(q);
  }

  function applyFilter(scroll = false) {
    state.filtered = state.articles.filter(matches);
    renderCards(state.filtered);
    dom.empty.hidden = state.filtered.length > 0;
    $$('.chip-btn', dom.filters).forEach((btn) => {
      if (btn.classList.contains('dir-chip')) return;
      const active = state.activeCategory === 'all' && btn.dataset.tag === state.activeTag;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-pressed', String(active));
    });
    updateDirectoryUI();
    if (scroll) {
      const notes = $('#notes');
      if (notes) notes.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
    }
  }

  function coverMarkup(article, index) {
    const no = String(index + 1).padStart(2, '0');
    const cat = esc(catLabel(article.category));
    // Keep covers tonal and consistent: screenshots inside notes stay in the note itself.
    const tag = (article.tags || [])[0];
    const glyph = GLYPHS[tag] || 'N';
    const tint = TINTS[tag] || TINTS['笔记'];
    return `<div class="card-cover placeholder" style="--c1:${tint[0]};--c2:${tint[1]}">
      <span class="glyph">${esc(glyph)}</span>
      <span class="card-no">${no}</span>
      <span class="card-cat">${cat}</span>
    </div>`;
  }

  function renderCards(list) {
    if (!dom.grid) return;
    dom.grid.innerHTML = list.map((article, i) => `
      <a class="card" href="${postHash(article.path)}">
        ${coverMarkup(article, i)}
        <div class="card-body">
          <h3>${esc(article.title)}</h3>
          <p class="card-excerpt">${esc(article.excerpt)}</p>
          <div class="card-foot">
            <span>${fmtDate(article.date)}</span>
            <span class="sep">/</span>
            <span>${article.minutes} min</span>
            <span class="arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span>
          </div>
        </div>
      </a>`).join('');
  }

  /* ---------------- topics ---------------- */
  function renderTopics() {
    if (!dom.topicGrid) return;
    const counts = tagCounts();
    const topics = [...counts.entries()].slice(0, 6);
    dom.topicGrid.innerHTML = topics.map(([tag, n]) => `
      <button class="topic" type="button" data-tag="${esc(tag)}">
        <span class="topic-icon">${esc(GLYPHS[tag] || tag.slice(0, 2))}</span>
        <span class="topic-info">
          <strong>${esc(tag)}</strong>
          <span>${n} 篇笔记</span>
        </span>
        <span class="topic-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 17 17 7M9 7h8v8"></path></svg></span>
      </button>`).join('');

    dom.topicGrid.addEventListener('click', (e) => {
      const btn = e.target.closest('.topic');
      if (!btn) return;
      state.activeCategory = 'all';
      state.activeTag = btn.dataset.tag;
      state.query = '';
      if (dom.filterInput) dom.filterInput.value = '';
      applyFilter(true);
    });

    dom.topicGrid.addEventListener('mousemove', (e) => {
      const btn = e.target.closest('.topic');
      if (!btn) return;
      const rect = btn.getBoundingClientRect();
      btn.style.setProperty('--mx', `${e.clientX - rect.left}px`);
      btn.style.setProperty('--my', `${e.clientY - rect.top}px`);
    });
  }

  /* ---------------- routing ---------------- */
  function route() {
    const hash = location.hash;
    if (hash.startsWith('#/p/')) {
      const path = decodePostPath(hash);
      if (path) { openPost(path); return; }
    }
    if (state.view === 'post') closePost();
  }

  function swapView(apply) {
    if (document.startViewTransition && !reduceMotion) {
      try {
        const transition = document.startViewTransition(apply);
        return transition.updateCallbackDone || Promise.resolve();
      } catch (e) { /* fall through */ }
    }
    apply();
    return Promise.resolve();
  }

  async function openPost(path, { replace = false } = {}) {
    if (dom.searchDialog?.open) closeSearch();
    const article = state.articles.find((a) => a.path === path);
    if (!article) {
      toast('没有找到这篇笔记');
      if (state.view === 'post') closePost();
      return;
    }
    if (state.view !== 'post') state.homeScroll = window.scrollY;
    state.view = 'post';
    state.postPath = path;
    state.pendingScroll = null;

    const shown = swapView(() => {
      dom.home.hidden = true;
      dom.post.hidden = false;
    });
    dom.progress.classList.add('on');
    dom.readBar.style.transform = 'scaleX(0)';
    state.headings = [];
    state.headingTops = [];
    state.activeToc = -2;
    state.postStart = 0;
    state.postTotal = 1;
    window.scrollTo({ top: 0, behavior: 'auto' });
    document.title = `${article.title} · Yoghurt321`;

    dom.postTitle.textContent = article.title;
    dom.postCat.textContent = catLabel(article.category);
    dom.postDate.textContent = fmtDate(article.date);
    dom.postTime.textContent = `约 ${article.minutes} 分钟`;
    dom.postExcerpt.textContent = article.excerpt || '';
    dom.postTags.innerHTML = (article.tags || []).map((t) => `<span class="chip">${esc(t)}</span>`).join('');
    dom.postContent.innerHTML = '';
    dom.tocList.innerHTML = '';
    dom.toc.hidden = true;
    dom.postStatus.hidden = false;
    dom.postStatus.innerHTML = '<span class="loader" aria-hidden="true"></span> 正在读取笔记…';
    dom.postSwitcher.innerHTML = '';

    renderSwitcher(article);

    const token = ++state.postToken;
    try {
      const res = await fetch(encodePath(path));
      if (!res.ok) throw new Error('HTTP ' + res.status);
      const markdown = await res.text();
      await shown;
      if (token !== state.postToken) return;
      dom.postStatus.hidden = true;
      renderPost(markdown, article);
    } catch (err) {
      if (token !== state.postToken) return;
      console.error(err);
      dom.postStatus.innerHTML = '<span style="color:var(--danger)">笔记加载失败</span> · 请返回列表重试，或检查文件是否存在。';
    }
  }

  function closePost() {
    if (dom.searchDialog?.open) closeSearch();
    state.view = 'home';
    state.postPath = null;
    state.postToken += 1;
    dom.progress.classList.remove('on');
    document.title = 'Yoghurt321 · 折腾笔记';
    const target = state.pendingScroll;
    state.pendingScroll = null;
    const updated = swapView(() => {
      dom.post.hidden = true;
      dom.home.hidden = false;
    });
    const restore = () => {
      if (target) {
        const el = document.getElementById(target);
        if (el) el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
      } else {
        window.scrollTo({ top: state.homeScroll || 0, behavior: 'auto' });
      }
    };
    Promise.resolve(updated).then(() => requestAnimationFrame(() => requestAnimationFrame(restore)));
  }

  function renderSwitcher(article) {
    const idx = state.articles.findIndex((a) => a.path === article.path);
    const newer = idx > 0 ? state.articles[idx - 1] : null;
    const older = idx >= 0 && idx < state.articles.length - 1 ? state.articles[idx + 1] : null;
    const parts = [];
    if (newer) parts.push(`<a class="switch-card" href="${postHash(newer.path)}"><small>← 上一篇</small><strong>${esc(newer.title)}</strong></a>`);
    if (older) parts.push(`<a class="switch-card next" href="${postHash(older.path)}"><small>下一篇 →</small><strong>${esc(older.title)}</strong></a>`);
    dom.postSwitcher.innerHTML = parts.join('');
  }

  /* ---------------- markdown ---------------- */
  function slugify(text, seen) {
    let base = text.toLowerCase()
      .replace(/[^\w\u4e00-\u9fff\- ]+/g, '')
      .trim()
      .replace(/\s+/g, '-')
      .replace(/-+/g, '-');
    if (!base) base = 'section';
    let slug = base;
    let n = 2;
    while (seen.has(slug)) slug = `${base}-${n++}`;
    seen.add(slug);
    return slug;
  }

  function renderPost(markdown, article) {
    if (!window.marked) {
      dom.postContent.innerHTML = '<p>Markdown 解析器未加载。</p>';
      dom.postStatus.hidden = true;
      return;
    }
    marked.use({ gfm: true, breaks: false });
    const content = dom.postContent;
    content.innerHTML = marked.parse(markdown);
    const baseDir = article.path.slice(0, article.path.lastIndexOf('/') + 1);

    fixAssets(content, baseDir);
    decorateCallouts(content);
    decorateCode(content);
    decorateTables(content);
    decorateImages(content);
    buildToc(content);

    if (!content.textContent.trim()) {
      content.innerHTML = '<p class="post-excerpt">这篇笔记还没有内容。</p>';
    }
    maybeTypesetMath(markdown, content);
    measurePost();
    updateReadingProgress();
  }

  let mathLoader = null;

  function loadMathJax() {
    if (window.MathJax && typeof window.MathJax.typesetPromise === 'function') return Promise.resolve();
    if (mathLoader) return mathLoader;
    mathLoader = new Promise((resolve, reject) => {
      window.MathJax = {
        tex: {
          inlineMath: [['$', '$'], ['\\(', '\\)']],
          displayMath: [['$$', '$$'], ['\\[', '\\]']],
          processEscapes: true,
        },
        options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] },
        startup: { typeset: false },
      };
      const script = document.createElement('script');
      script.src = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js';
      script.async = true;
      script.onload = () => {
        window.MathJax.startup.promise.then(resolve).catch(reject);
      };
      script.onerror = () => reject(new Error('MathJax failed to load'));
      document.head.appendChild(script);
    });
    return mathLoader;
  }

  function hasMath(markdown) {
    const prose = markdown.replace(/```[\s\S]*?```/g, '').replace(/~~~[\s\S]*?~~~/g, '');
    return /(?:^|\n)\s*\$\$[\s\S]+?\$\$\s*(?:\n|$)/.test(prose)
      || /\\\([\s\S]+?\\\)/.test(prose)
      || /\\\[[\s\S]+?\\\]/.test(prose);
  }

  function maybeTypesetMath(markdown, content) {
    if (!hasMath(markdown)) return;
    loadMathJax()
      .then(() => window.MathJax.typesetPromise([content]))
      .then(() => scheduleMeasure())
      .catch((err) => console.warn('MathJax:', err.message));
  }

  function fixAssets(content, baseDir) {
    $$('img', content).forEach((img) => {
      const raw = img.getAttribute('src') || '';
      if (!raw || /^(?:[a-z]+:|\/\/|\/|#)/i.test(raw)) return;
      // marked already percent-encodes URLs; only the local directory needs encoding.
      img.setAttribute('src', encodePath(baseDir) + raw);
      img.setAttribute('loading', 'lazy');
      img.setAttribute('decoding', 'async');
    });
    $$('a', content).forEach((a) => {
      const href = a.getAttribute('href') || '';
      if (!href) return;
      if (/^(?:[a-z]+:|\/\/)/i.test(href)) {
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener');
        return;
      }
      if (href.startsWith('#')) {
        a.addEventListener('click', (e) => {
          e.preventDefault();
          const el = document.getElementById(href.slice(1));
          if (el) el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
        });
        return;
      }
      if (/\.md(?:#.*)?$/i.test(href)) {
        const clean = href.replace(/#.*$/, '');
        let decoded = clean;
        try { decoded = decodeURIComponent(clean); } catch (err) { /* keep encoded */ }
        a.setAttribute('href', postHash(baseDir + decoded));
        return;
      }
      if (!/^\//.test(href)) {
        a.setAttribute('href', encodePath(baseDir) + href);
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener');
      }
    });
  }

  function decorateCallouts(content) {
    $$('blockquote', content).forEach((bq) => {
      const first = bq.querySelector('p');
      if (!first) return;
      const match = first.textContent.match(/^\s*\[!(NOTE|INFO|TIP|WARNING|IMPORTANT|CAUTION)\]\s*/i);
      if (!match) return;
      const kindRaw = match[1].toLowerCase();
      const kind = kindRaw === 'info' ? 'note' : kindRaw;
      first.textContent = first.textContent.slice(match[0].length);
      if (!first.textContent.trim()) first.remove();
      bq.classList.add(`callout-${kind}`);
      const label = document.createElement('div');
      label.className = 'callout-label';
      const names = { note: 'NOTE', tip: 'TIP', warning: 'WARNING', important: 'IMPORTANT', caution: 'CAUTION' };
      label.textContent = names[kind] || 'NOTE';
      bq.prepend(label);
    });
  }

  const copyIcon = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"></rect><path d="M5 15V5a2 2 0 0 1 2-2h10"></path></svg>';

  function decorateCode(content) {
    $$('pre', content).forEach((pre) => {
      if (pre.parentElement?.classList.contains('code-block')) return;
      const code = pre.querySelector('code');
      const langClass = code?.className.match(/language-([\w+-]+)/);
      const lang = (langClass ? langClass[1] : 'code').toLowerCase();
      const wrap = document.createElement('div');
      wrap.className = 'code-block';
      const head = document.createElement('div');
      head.className = 'code-head';
      head.innerHTML = `<span class="code-lang">${esc(lang)}</span><button class="copy-btn" type="button" aria-label="复制代码">${copyIcon}<span>复制</span></button>`;
      pre.replaceWith(wrap);
      wrap.append(head, pre);
      const btn = head.querySelector('.copy-btn');
      btn.addEventListener('click', async () => {
        const ok = await copyText(pre.innerText.replace(/\n$/, ''));
        const label = btn.querySelector('span');
        if (ok) {
          btn.classList.add('copied');
          label.textContent = '已复制';
          setTimeout(() => { btn.classList.remove('copied'); label.textContent = '复制'; }, 1600);
        } else {
          toast('复制失败，请手动选择');
        }
      });
    });
  }

  function decorateTables(content) {
    $$('table', content).forEach((table) => {
      if (table.parentElement?.classList.contains('table-wrap')) return;
      const wrap = document.createElement('div');
      wrap.className = 'table-wrap';
      table.replaceWith(wrap);
      wrap.appendChild(table);
    });
  }

  function decorateImages(content) {
    $$('img', content).forEach((img) => {
      if (!img.complete) img.addEventListener('load', scheduleMeasure, { once: true });
      const alt = (img.getAttribute('alt') || '').trim();
      if (alt && !/^image[-_\d]/i.test(alt)) {
        const figure = document.createElement('figure');
        img.replaceWith(figure);
        figure.appendChild(img);
        const cap = document.createElement('figcaption');
        cap.textContent = alt;
        figure.appendChild(cap);
      }
    });
  }

  function buildToc(content) {
    const seen = new Set();
    state.headings = [];
    state.tocButtons = [];
    const heads = $$('h2, h3', content);
    dom.tocList.innerHTML = '';
    heads.forEach((h) => {
      const id = slugify(h.textContent, seen);
      h.id = id;
      state.headings.push(h);
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = h.tagName === 'H3' ? 'lvl-3' : 'lvl-2';
      btn.textContent = h.textContent;
      btn.dataset.target = id;
      btn.addEventListener('click', () => {
        h.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
      });
      dom.tocList.appendChild(btn);
      state.tocButtons.push(btn);
    });
    dom.toc.hidden = heads.length === 0;
  }

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      const area = document.createElement('textarea');
      area.value = text;
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      let ok = false;
      try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
      area.remove();
      return ok;
    }
  }

  /* ---------------- search palette ---------------- */
  let searchActive = 0;
  let searchHits = [];

  function searchArticles(query) {
    const q = query.trim().toLowerCase();
    const pool = state.articles;
    if (!q) return pool.slice(0, 8);
    return pool.filter((a) => [a.title, a.excerpt, a.category, ...(a.tags || [])]
      .join(' ').toLowerCase().includes(q)).slice(0, 30);
  }

  function highlight(text, query) {
    const q = query.trim();
    if (!q) return esc(text);
    const lower = text.toLowerCase();
    const ql = q.toLowerCase();
    let index = lower.indexOf(ql);
    let out = '';
    let cursor = 0;
    while (index !== -1) {
      out += esc(text.slice(cursor, index));
      out += `<mark>${esc(text.slice(index, index + q.length))}</mark>`;
      cursor = index + q.length;
      index = lower.indexOf(ql, cursor);
    }
    return out + esc(text.slice(cursor));
  }

  function renderSearch(query) {
    searchHits = searchArticles(query);
    searchActive = 0;
    if (!searchHits.length) {
      dom.searchResults.innerHTML = '<div class="palette-empty">没有找到相关笔记</div>';
      dom.searchCount.textContent = '0 条结果';
      return;
    }
    dom.searchResults.innerHTML = searchHits.map((a, i) => `
      <div class="palette-item" role="option" aria-selected="${i === 0}" data-path="${esc(a.path)}">
        <span class="p-icon">${esc(GLYPHS[(a.tags || [])[0]] || 'N')}</span>
        <span class="p-main">
          <strong>${highlight(a.title, query)}</strong>
          <span>${esc(catLabel(a.category))} · ${(a.tags || []).join(' / ')} · ${a.minutes} min</span>
        </span>
      </div>`).join('');
    dom.searchCount.textContent = `${searchHits.length} 条结果`;
    dom.searchResults.scrollTop = 0;
  }

  function moveSearch(delta) {
    if (!searchHits.length) return;
    searchActive = (searchActive + delta + searchHits.length) % searchHits.length;
    $$('.palette-item', dom.searchResults).forEach((el, i) => {
      el.setAttribute('aria-selected', String(i === searchActive));
    });
    const active = $$('.palette-item', dom.searchResults)[searchActive];
    active?.scrollIntoView({ block: 'nearest' });
  }

  function openSearch() {
    if (!dom.searchDialog) return;
    renderSearch('');
    dom.searchInput.value = '';
    if (!dom.searchDialog.open) dom.searchDialog.showModal();
    setTimeout(() => dom.searchInput.focus(), 30);
  }

  function closeSearch() {
    if (dom.searchDialog?.open) dom.searchDialog.close();
  }

  $('#searchBtn')?.addEventListener('click', openSearch);
  dom.searchInput?.addEventListener('input', (e) => renderSearch(e.target.value));
  dom.searchInput?.addEventListener('keydown', (e) => {
    if (e.isComposing) return;
    if (e.key === 'ArrowDown') { e.preventDefault(); moveSearch(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); moveSearch(-1); }
    else if (e.key === 'Enter') {
      e.preventDefault();
      const hit = searchHits[searchActive];
      if (hit) { closeSearch(); location.hash = postHash(hit.path); }
    }
  });
  dom.searchResults?.addEventListener('mousemove', (e) => {
    const item = e.target.closest('.palette-item');
    if (!item) return;
    const items = $$('.palette-item', dom.searchResults);
    const idx = items.indexOf(item);
    if (idx !== searchActive) {
      searchActive = idx;
      items.forEach((el, i) => el.setAttribute('aria-selected', String(i === idx)));
    }
  });
  dom.searchResults?.addEventListener('click', (e) => {
    const item = e.target.closest('.palette-item');
    if (!item) return;
    closeSearch();
    location.hash = postHash(item.dataset.path);
  });
  dom.searchDialog?.addEventListener('click', (e) => {
    if (e.target === dom.searchDialog) closeSearch();
  });

  document.addEventListener('keydown', (e) => {
    const tag = (e.target.tagName || '').toLowerCase();
    const typing = tag === 'input' || tag === 'textarea' || e.target.isContentEditable;
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    } else if (e.key === '/' && !typing && !dom.searchDialog?.open) {
      e.preventDefault();
      openSearch();
    }
  });

  /* ---------------- lightbox ---------------- */
  dom.postContent?.addEventListener('click', (e) => {
    const img = e.target.closest('img');
    if (!img) return;
    dom.lightboxImg.src = img.currentSrc || img.src;
    dom.lightboxImg.alt = img.alt || '';
    dom.lightbox.hidden = false;
    document.body.style.overflow = 'hidden';
  });
  function closeLightbox() {
    dom.lightbox.hidden = true;
    document.body.style.overflow = '';
  }
  $('#lightboxClose')?.addEventListener('click', closeLightbox);
  dom.lightbox?.addEventListener('click', (e) => {
    if (e.target === dom.lightbox) closeLightbox();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !dom.lightbox.hidden) closeLightbox();
  });

  /* ---------------- filters ui ---------------- */
  let filterTimer = 0;
  dom.filterInput?.addEventListener('input', (e) => {
    clearTimeout(filterTimer);
    const value = e.target.value;
    filterTimer = setTimeout(() => {
      state.query = value.trim();
      applyFilter();
    }, 110);
  });
  dom.filters?.addEventListener('click', (e) => {
    const btn = e.target.closest('.chip-btn');
    if (!btn || btn.classList.contains('dir-chip')) return;
    state.activeCategory = 'all';
    state.activeTag = btn.dataset.tag;
    applyFilter();
  });
  $('#resetFilter')?.addEventListener('click', () => {
    state.activeCategory = 'all';
    state.activeTag = '全部';
    state.query = '';
    if (dom.filterInput) dom.filterInput.value = '';
    applyFilter();
  });
  dom.dirGrid?.addEventListener('click', (e) => {
    const item = e.target.closest('.dir-item');
    if (item) selectCategory(item.dataset.category);
  });
  dom.dirReset?.addEventListener('click', () => {
    state.activeCategory = 'all';
    state.activeTag = '全部';
    state.query = '';
    if (dom.filterInput) dom.filterInput.value = '';
    applyFilter(true);
  });

  /* ---------------- navigation ---------------- */
  function scrollToId(id) {
    if (id === 'top') {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
      return;
    }
    const el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
  }

  document.addEventListener('click', (e) => {
    const goto = e.target.closest('[data-goto]');
    if (goto) {
      e.preventDefault();
      const id = goto.dataset.goto;
      if (state.view === 'post') {
        state.pendingScroll = id;
        if (location.hash === '#/' || location.hash === '') closePost();
        else location.hash = '#/';
      } else {
        scrollToId(id);
      }
      return;
    }
    const home = e.target.closest('[data-home]');
    if (home) {
      if (state.view === 'home') {
        e.preventDefault();
        state.pendingScroll = 'top';
        closePost();
      }
      // otherwise the hash change is handled by the router
    }
  });

  /* ---------------- scroll effects ---------------- */
  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const y = window.scrollY;
      dom.nav?.classList.toggle('scrolled', y > 8);
      dom.toTop?.classList.toggle('show', y > 640);
      if (state.view === 'post') updateReadingProgress();
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });

  let measureTimer = 0;
  function scheduleMeasure() {
    clearTimeout(measureTimer);
    measureTimer = setTimeout(measurePost, 120);
  }

  function measurePost() {
    if (state.view !== 'post' || !dom.postContent) return;
    if (dom.post.hidden || !dom.postContent.offsetHeight) return;
    const top = dom.postContent.getBoundingClientRect().top + window.scrollY;
    state.postStart = top - 120;
    state.postTotal = Math.max(1, dom.postContent.offsetHeight - window.innerHeight + 260);
    state.headingTops = state.headings.map((h) => h.getBoundingClientRect().top + window.scrollY);
    state.activeToc = -2;
    updateReadingProgress();
  }

  function updateReadingProgress() {
    if (state.view !== 'post') return;
    const y = window.scrollY;
    const progress = Math.max(0, Math.min(1, (y - state.postStart) / state.postTotal));
    dom.readBar.style.transform = `scaleX(${progress})`;
    const offset = 150;
    let current = -1;
    for (let i = 0; i < state.headingTops.length; i += 1) {
      if (state.headingTops[i] <= y + offset) current = i;
      else break;
    }
    if (current === state.activeToc) return;
    state.activeToc = current;
    state.tocButtons.forEach((btn, i) => btn.classList.toggle('active', i === current));
  }

  window.addEventListener('resize', scheduleMeasure, { passive: true });

  dom.toTop?.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
  });

  /* ---------------- misc ---------------- */
  $('#year') && ($('#year').textContent = new Date().getFullYear());
  window.addEventListener('hashchange', route);
  onScroll();
  load();
})();
