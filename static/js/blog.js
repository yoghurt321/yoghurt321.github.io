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
    categoryTag: '全部',
    view: 'home',
    postPath: null,
    postOrigin: 'home',
    homeScroll: 0,
    directoryScroll: 0,
    categoryScroll: 0,
    pendingScroll: null,
    postToken: 0,
    tocButtons: [],
    tocNodes: [],
    tocPin: null,
    headings: [],
    headingTops: [],
    postStart: 0,
    postTotal: 1,
    activeToc: -2,
  };

  const dom = {
    nav: $('#nav'),
    archive: $('#archiveList'),
    home: $('#view-home'),
    directory: $('#view-directory'),
    dirSections: $('#dirSections'),
    dirTotalCats: $('#dirTotalCats'),
    dirTotalNotes: $('#dirTotalNotes'),
    categories: $('#view-categories'),
    categoryGrid: $('#categoryGrid'),
    categoryTags: $('#categoryTags'),
    categoryTotalTags: $('#categoryTotalTags'),
    categoryTotalNotes: $('#categoryTotalNotes'),
    categoryResultTitle: $('#categoryResultTitle'),
    categoryResultCount: $('#categoryResultCount'),
    post: $('#view-post'),
    postTitle: $('#postTitle'),
    postCat: $('#postCat'),
    postDate: $('#postDate'),
    postTime: $('#postTime'),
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
      const res = await fetch(`articles.json?t=${Date.now()}`, { cache: 'no-store' });
      if (!res.ok) throw new Error('HTTP ' + res.status);
      const data = await res.json();
      state.articles = Array.isArray(data.articles) ? data.articles : [];
      state.categories = buildCategories();
      renderDirectoryPage();
      renderCategoriesPage();
      initHome();
      route();
    } catch (err) {
      console.error(err);
      if (dom.archive) dom.archive.innerHTML = '<p class="archive-empty">笔记索引加载失败，请刷新重试。</p>';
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
    renderArchive();
  }

  /* ---------------- home archive ---------------- */
  function archiveGroups() {
    const sorted = [...state.articles].sort((a, b) => (b.date || '').localeCompare(a.date || ''));
    const years = new Map();
    sorted.forEach((article) => {
      const date = article.date || '';
      const year = date.slice(0, 4) || '未知';
      const month = date.slice(5, 7) || '--';
      if (!years.has(year)) years.set(year, new Map());
      const months = years.get(year);
      if (!months.has(month)) months.set(month, []);
      months.get(month).push(article);
    });
    return [...years.entries()]
      .sort((a, b) => b[0].localeCompare(a[0]))
      .map(([year, months]) => {
        const groups = [...months.entries()]
          .sort((a, b) => b[0].localeCompare(a[0]))
          .map(([month, items]) => ({
            month,
            label: month === '--' ? '日期未知' : `${Number(month)} 月`,
            items,
          }));
        return { year, count: groups.reduce((sum, group) => sum + group.items.length, 0), months: groups };
      });
  }

  function renderArchive() {
    if (!dom.archive) return;
    const groups = archiveGroups();
    if (!groups.length) {
      dom.archive.innerHTML = '<p class="archive-empty">还没有笔记。</p>';
      return;
    }
    dom.archive.innerHTML = groups.map((group, yearIndex) => {
      const open = yearIndex === 0;
      const bodyId = `archive-year-${yearIndex}`;
      const months = group.months.map((month, monthIndex) => `
        <section class="archive-month" style="--i:${Math.min(monthIndex, 10)}">
          <h4 class="archive-month-head">
            <span class="archive-month-label">${esc(month.label)}</span>
            <span class="archive-month-count">${month.items.length} 篇</span>
          </h4>
          <div class="archive-links">
            ${month.items.map((article) => {
              const day = (article.date || '').slice(8, 10) || '--';
              return `<a class="archive-link" href="${postHash(article.path)}">
                <span class="archive-day">${esc(day)}</span>
                <span class="archive-link-main">
                  <strong>${esc(article.title)}</strong>
                  <span class="archive-link-meta">${esc(catLabel(article.category))} · ${article.minutes} min</span>
                </span>
                <span class="archive-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span>
              </a>`;
            }).join('')}
          </div>
        </section>`).join('');
      return `<section class="archive-year${open ? ' open' : ''}" style="--yi:${yearIndex}">
        <h3 class="archive-year-heading">
          <button class="archive-year-toggle" type="button" aria-expanded="${open}" aria-controls="${bodyId}">
            <span class="archive-year-label">${esc(group.year)}</span>
            <span class="archive-year-count">${group.count} 篇</span>
            <span class="archive-year-chevron" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"></path></svg></span>
          </button>
        </h3>
        <div class="archive-year-body" id="${bodyId}" ${open ? '' : 'inert'}>
          <div class="archive-year-inner">
            <div class="archive-months${open ? ' archive-open' : ''}">${months}</div>
          </div>
        </div>
      </section>`;
    }).join('');
    observeArchive();
  }

  function observeArchive() {
    if (!dom.archive || dom.archive.classList.contains('archive-visible')) return;
    if (reduceMotion || !('IntersectionObserver' in window)) {
      dom.archive.classList.add('archive-visible');
      return;
    }
    dom.archive.classList.add('archive-pending');
    const observer = new IntersectionObserver((entries) => {
      if (!entries.some((entry) => entry.isIntersecting)) return;
      dom.archive.classList.remove('archive-pending');
      dom.archive.classList.add('archive-visible');
      observer.disconnect();
    }, { threshold: 0.08 });
    observer.observe(dom.archive);
  }

  function setArchiveYear(section, open) {
    const toggle = section.querySelector('.archive-year-toggle');
    const body = toggle ? document.getElementById(toggle.getAttribute('aria-controls')) : null;
    if (!toggle || !body) return;
    section.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', String(open));
    body.inert = !open;
    const months = body.querySelector('.archive-months');
    if (!months) return;
    if (open) {
      Array.from(months.children).forEach((month, i) => {
        month.style.setProperty('--i', String(Math.min(i, 10)));
      });
      months.classList.remove('archive-open');
      void months.offsetWidth;
      months.classList.add('archive-open');
    } else {
      months.classList.remove('archive-open');
    }
  }

  dom.archive?.addEventListener('click', (e) => {
    const toggle = e.target.closest('.archive-year-toggle');
    if (!toggle) return;
    const section = toggle.closest('.archive-year');
    if (!section) return;
    const open = !section.classList.contains('open');
    if (open) {
      $$('.archive-year.open', dom.archive).forEach((other) => setArchiveYear(other, false));
    }
    setArchiveYear(section, open);
  });

  /* ---------------- directory ---------------- */
  function buildCategories() {
    const groups = new Map();
    state.articles.forEach((article) => {
      const key = article.category || '未分类';
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(article);
    });
    return [...groups.entries()]
      .sort((a, b) => a[0].localeCompare(b[0], 'zh', { numeric: true }))
      .map(([key, items]) => {
        const match = key.match(/^(0x[0-9a-f]+)\s*(.*)$/i);
        return {
          key,
          code: match ? match[1] : 'DIR',
          name: match ? (match[2] || key) : key,
          items,
        };
      });
  }

  function renderDirectoryPage() {
    if (!dom.dirSections) return;
    if (dom.dirTotalCats) dom.dirTotalCats.textContent = state.categories.length;
    if (dom.dirTotalNotes) dom.dirTotalNotes.textContent = state.articles.length;
    dom.dirSections.innerHTML = state.categories.map((category, index) => {
      const links = category.items.map((article, itemIndex) => `
        <a class="dir-link" href="${postHash(article.path)}" style="--i:${Math.min(itemIndex, 10)}">
          <span class="dir-link-main">
            <strong>${esc(article.title)}</strong>
          </span>
          <span class="dir-link-meta">${fmtDate(article.date)} · ${article.minutes} min</span>
          <span class="dir-link-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span>
        </a>`).join('');
      return `<section class="dir-section">
        <h2 class="dir-heading">
          <button class="dir-toggle" type="button" aria-expanded="false" aria-controls="dir-body-${index}">
            <span class="dir-code">${esc(category.code)}</span>
            <span class="dir-heading-text">
              <span class="dir-name">${esc(category.name)}</span>
              <span class="dir-path">article/${esc(category.key)}</span>
            </span>
            <span class="dir-count">${category.items.length} 篇</span>
            <span class="dir-chevron" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"></path></svg></span>
          </button>
        </h2>
        <div class="dir-section-body" id="dir-body-${index}" inert>
          <div class="dir-section-inner">
            <div class="dir-links">${links}</div>
          </div>
        </div>
      </section>`;
    }).join('');
  }

  function setDirectorySection(section, open) {
    const toggle = section.querySelector('.dir-toggle');
    const body = document.getElementById(toggle.getAttribute('aria-controls'));
    section.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', String(open));
    if (body) body.inert = !open;
  }

  dom.dirSections?.addEventListener('click', (e) => {
    const toggle = e.target.closest('.dir-toggle');
    if (!toggle) return;
    const section = toggle.closest('.dir-section');
    const open = !section.classList.contains('open');
    if (open) {
      $$('.dir-section.open', dom.dirSections).forEach((other) => setDirectorySection(other, false));
    }
    setDirectorySection(section, open);
  });

  function updateBackLinks() {
    const toDirectory = state.postOrigin === 'directory';
    const toCategories = state.postOrigin === 'categories';
    $$('[data-back]').forEach((link) => {
      const bottom = link.classList.contains('bottom');
      link.setAttribute('href', toDirectory ? '#/dir' : (toCategories ? '#/categories' : '#/'));
      const label = link.querySelector('.back-label');
      if (!label) return;
      if (toDirectory) label.textContent = '返回目录';
      else if (toCategories) label.textContent = bottom ? '返回全部分类' : '返回分类';
      else label.textContent = bottom ? '返回全部笔记' : '返回笔记';
    });
  }

  /* ---------------- tags / filters ---------------- */
  function tagCounts() {
    const map = new Map();
    state.articles.forEach((a) => (a.tags || []).forEach((t) => map.set(t, (map.get(t) || 0) + 1)));
    return new Map([...map.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'zh')));
  }

  function renderCategoriesPage() {
    if (!dom.categoryTags || !dom.categoryGrid) return;
    const counts = tagCounts();
    if (state.categoryTag !== '全部' && !counts.has(state.categoryTag)) state.categoryTag = '全部';
    if (dom.categoryTotalTags) dom.categoryTotalTags.textContent = counts.size;
    if (dom.categoryTotalNotes) dom.categoryTotalNotes.textContent = state.articles.length;
    const items = [['全部', state.articles.length], ...counts.entries()];
    dom.categoryTags.innerHTML = items.map(([tag, n]) => `
      <button class="chip-btn${tag === state.categoryTag ? ' active' : ''}" type="button" data-tag="${esc(tag)}" aria-pressed="${tag === state.categoryTag}">
        ${esc(tag)}<span class="n">${n}</span>
      </button>`).join('');
    selectCategoryTag(state.categoryTag);
  }

  function selectCategoryTag(tag) {
    if (!dom.categoryGrid) return;
    state.categoryTag = tag;
    const list = tag === '全部'
      ? state.articles
      : state.articles.filter((article) => (article.tags || []).includes(tag));
    $$('.chip-btn', dom.categoryTags).forEach((btn) => {
      const active = btn.dataset.tag === tag;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-pressed', String(active));
    });
    if (dom.categoryResultTitle) {
      dom.categoryResultTitle.textContent = tag === '全部' ? '全部笔记' : `${tag} 相关笔记`;
    }
    if (dom.categoryResultCount) dom.categoryResultCount.textContent = `${list.length} 篇`;
    renderCards(list, dom.categoryGrid);
  }

  dom.categoryTags?.addEventListener('click', (e) => {
    const btn = e.target.closest('.chip-btn');
    if (!btn) return;
    selectCategoryTag(btn.dataset.tag);
  });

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

  function renderCards(list, target) {
    if (!target) return;
    target.innerHTML = list.map((article, i) => `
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

  /* ---------------- routing ---------------- */
  function route() {
    const hash = location.hash;
    if (hash.startsWith('#/p/')) {
      const path = decodePostPath(hash);
      if (path) { openPost(path); return; }
    }
    if (hash === '#/dir' || hash === '#/directory') {
      openDirectory();
      return;
    }
    if (hash === '#/categories' || hash === '#/category') {
      openCategories();
      return;
    }
    if (state.view !== 'home') goHome();
  }

  function activateView(view) {
    dom.home.hidden = view !== 'home';
    dom.post.hidden = view !== 'post';
    dom.directory.hidden = view !== 'directory';
    dom.categories.hidden = view !== 'categories';
    ['directory', 'categories'].forEach((routeName) => {
      const active = view === routeName;
      $$(`[data-route="${routeName}"]`).forEach((link) => {
        link.classList.toggle('active', active);
        if (active) link.setAttribute('aria-current', 'page');
        else link.removeAttribute('aria-current');
      });
    });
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
      if (state.view === 'post') goHome();
      return;
    }
    if (state.view === 'home') state.homeScroll = window.scrollY;
    else if (state.view === 'directory') state.directoryScroll = window.scrollY;
    else if (state.view === 'categories') state.categoryScroll = window.scrollY;
    if (state.view !== 'post') {
      state.postOrigin = ['directory', 'categories'].includes(state.view) ? state.view : 'home';
    }
    state.view = 'post';
    state.postPath = path;
    state.pendingScroll = null;

    const shown = swapView(() => activateView('post'));
    dom.progress.classList.add('on');
    dom.readBar.style.transform = 'scaleX(0)';
    state.headings = [];
    state.headingTops = [];
    state.tocNodes = [];
    state.tocButtons = [];
    state.activeToc = -2;
    state.tocPin = null;
    state.postStart = 0;
    state.postTotal = 1;
    window.scrollTo({ top: 0, behavior: 'auto' });
    document.title = `${article.title} · Yoghurt321`;

    dom.postTitle.textContent = article.title;
    dom.postCat.textContent = catLabel(article.category);
    dom.postDate.textContent = fmtDate(article.date);
    dom.postTime.textContent = `约 ${article.minutes} 分钟`;
    dom.postTags.innerHTML = (article.tags || []).map((t) => `<span class="chip">${esc(t)}</span>`).join('');
    dom.postContent.innerHTML = '';
    dom.tocList.innerHTML = '';
    dom.toc.hidden = true;
    dom.postStatus.hidden = false;
    dom.postStatus.innerHTML = '<span class="loader" aria-hidden="true"></span> 正在读取笔记…';
    dom.postSwitcher.innerHTML = '';

    updateBackLinks();
    renderSwitcher(article);

    const token = ++state.postToken;
    try {
      const version = article.hash || Date.now().toString(36);
      const res = await fetch(`${encodePath(path)}?v=${encodeURIComponent(version)}`, { cache: 'no-cache' });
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

  function openDirectory() {
    if (state.view === 'directory') return;
    state.tocPin = null;
    if (dom.searchDialog?.open) closeSearch();
    if (dom.lightbox && !dom.lightbox.hidden) closeLightbox();
    const fromPost = state.view === 'post';
    if (state.view === 'home') state.homeScroll = window.scrollY;
    if (fromPost) state.postToken += 1;
    const restore = fromPost && state.postOrigin === 'directory' ? state.directoryScroll : 0;
    state.view = 'directory';
    state.postPath = null;
    state.pendingScroll = null;
    dom.progress.classList.remove('on');
    document.title = '目录 · Yoghurt321';
    const updated = swapView(() => activateView('directory'));
    Promise.resolve(updated).then(() => requestAnimationFrame(() => {
      window.scrollTo({ top: restore || 0, behavior: 'auto' });
    }));
  }

  function openCategories() {
    if (state.view === 'categories') {
      selectCategoryTag(state.categoryTag);
      return;
    }
    state.tocPin = null;
    if (dom.searchDialog?.open) closeSearch();
    if (dom.lightbox && !dom.lightbox.hidden) closeLightbox();
    const fromPost = state.view === 'post';
    const returningToCategory = fromPost && state.postOrigin === 'categories';
    if (state.view === 'home') state.homeScroll = window.scrollY;
    if (fromPost) state.postToken += 1;
    if (!returningToCategory) state.categoryTag = '全部';
    const restore = returningToCategory ? state.categoryScroll : 0;
    state.view = 'categories';
    state.postPath = null;
    state.pendingScroll = null;
    dom.progress.classList.remove('on');
    document.title = '分类 · Yoghurt321';
    selectCategoryTag(state.categoryTag);
    const updated = swapView(() => activateView('categories'));
    Promise.resolve(updated).then(() => requestAnimationFrame(() => {
      window.scrollTo({ top: restore || 0, behavior: 'auto' });
    }));
  }

  function goHome() {
    if (dom.searchDialog?.open) closeSearch();
    state.tocPin = null;
    if (dom.lightbox && !dom.lightbox.hidden) closeLightbox();
    state.view = 'home';
    state.postPath = null;
    state.postToken += 1;
    dom.progress.classList.remove('on');
    document.title = 'Yoghurt321 · 折腾笔记';
    const target = state.pendingScroll;
    state.pendingScroll = null;
    const updated = swapView(() => activateView('home'));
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

    fixAssets(content, baseDir, article.hash);
    decorateCallouts(content);
    decorateCode(content);
    decorateTables(content);
    decorateImages(content);
    buildToc(content);

    if (!content.textContent.trim()) {
      content.innerHTML = '<p class="post-empty">这篇笔记还没有内容。</p>';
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

  function fixAssets(content, baseDir, version) {
    $$('img', content).forEach((img) => {
      const raw = img.getAttribute('src') || '';
      if (!raw || /^(?:[a-z]+:|\/\/|\/|#)/i.test(raw)) return;
      // marked already percent-encodes URLs; only the local directory needs encoding.
      const joiner = raw.includes('?') ? '&' : '?';
      img.setAttribute('src', encodePath(baseDir) + raw + (version ? `${joiner}v=${encodeURIComponent(version)}` : ''));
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

  function setTocNodeOpen(node, open) {
    node.open = open;
    if (node.list) {
      if (open) {
        Array.from(node.list.children).forEach((child, i) => {
          child.style.setProperty('--i', String(Math.min(i, 10)));
        });
      }
      node.list.hidden = !open;
      node.list.classList.toggle('toc-open', open);
    }
    if (node.toggle) {
      node.toggle.setAttribute('aria-expanded', String(open));
      node.toggle.setAttribute('aria-label', `${open ? '收起' : '展开'} ${node.full} 的子目录`);
    }
  }

  function refreshTocContext() {
    if (!state.tocButtons.length) return null;
    state.tocButtons.forEach((btn) => {
      btn.classList.remove('context');
      btn.closest('.toc-row')?.classList.remove('context');
    });
    if (state.activeToc < 0) return null;
    const node = state.tocNodes[state.activeToc];
    if (!node) return null;
    let visible = node;
    while (visible && visible.button.offsetParent === null) visible = visible.parent;
    if (!visible) return null;
    if (visible !== node) {
      visible.button.classList.add('context');
      visible.button.closest('.toc-row')?.classList.add('context');
    }
    return visible.button;
  }

  function renderTocNode(node) {
    const item = document.createElement('li');
    item.className = 'toc-node';
    const row = document.createElement('div');
    row.className = 'toc-row';
    row.dataset.depth = String(node.depth);

    const link = document.createElement('button');
    link.type = 'button';
    link.className = 'toc-link';
    link.dataset.target = node.target.id;
    link.textContent = node.label;
    link.title = node.full;
    link.addEventListener('click', () => {
      if (node.children.length && !node.open) setTocNodeOpen(node, true);
      state.tocPin = node.index;
      updateReadingProgress();
      node.target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
    });
    node.button = link;
    row.appendChild(link);

    if (node.children.length) {
      const list = document.createElement('ul');
      list.className = 'toc-children';
      list.id = `toc-children-${node.index}`;
      list.hidden = true;

      const toggle = document.createElement('button');
      toggle.type = 'button';
      toggle.className = 'toc-toggle';
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-controls', list.id);
      toggle.setAttribute('aria-label', `展开 ${node.full} 的子目录`);
      toggle.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 6 6 6-6 6"></path></svg>';
      toggle.addEventListener('click', (e) => {
        e.stopPropagation();
        setTocNodeOpen(node, !node.open);
        refreshTocContext();
      });
      row.appendChild(toggle);
      node.list = list;
      node.toggle = toggle;

      item.append(row, list);
      node.children.forEach((child) => list.appendChild(renderTocNode(child)));
    } else {
      item.appendChild(row);
    }
    return item;
  }

  function buildToc(content) {
    const seen = new Set();
    state.headings = [];
    state.tocButtons = [];
    state.tocNodes = [];
    dom.tocList.innerHTML = '';

    let targets = $$('h1, h2, h3, h4, h5, h6', content);
    const paragraphFallback = targets.length === 0;
    if (paragraphFallback) {
      targets = $$('p', content).filter((p) =>
        p.parentElement === content && p.textContent.trim().length >= 2);
    }

    const roots = [];
    const levelStack = [];
    const nodeStack = [];
    targets.forEach((target) => {
      const full = target.textContent.replace(/\s+/g, ' ').trim();
      if (!full) return;
      let depth = 0;
      if (!paragraphFallback) {
        const level = Number(target.tagName.slice(1));
        while (levelStack.length && levelStack[levelStack.length - 1] >= level) levelStack.pop();
        depth = Math.min(levelStack.length, 3);
        levelStack.push(level);
      }
      const id = target.id || slugify(full, seen);
      if (target.id) seen.add(id);
      target.id = id;
      const label = paragraphFallback && full.length > 34
        ? `${full.slice(0, 34).trimEnd()}…`
        : full;
      const index = state.headings.length;
      const node = {
        target,
        full,
        label,
        depth,
        index,
        children: [],
        parent: null,
        open: false,
        list: null,
        toggle: null,
        button: null,
      };
      while (nodeStack.length && nodeStack[nodeStack.length - 1].depth >= depth) nodeStack.pop();
      if (nodeStack.length) {
        const parent = nodeStack[nodeStack.length - 1];
        parent.children.push(node);
        node.parent = parent;
      } else {
        roots.push(node);
      }
      nodeStack.push(node);
      state.headings.push(target);
      state.tocNodes.push(node);
    });

    const tree = document.createElement('ul');
    tree.className = 'toc-tree';
    roots.forEach((root) => tree.appendChild(renderTocNode(root)));
    dom.tocList.appendChild(tree);
    state.tocButtons = state.tocNodes.map((node) => node.button);
    dom.toc.hidden = state.tocNodes.length === 0;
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
      if (state.view !== 'home') {
        state.pendingScroll = id;
        if (location.hash === '#/' || location.hash === '') goHome();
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
        goHome();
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

  const clearTocPin = () => { state.tocPin = null; };
  window.addEventListener('wheel', clearTocPin, { passive: true });
  window.addEventListener('touchmove', clearTocPin, { passive: true });
  document.addEventListener('pointerdown', (e) => {
    if (!e.target.closest('#toc')) clearTocPin();
  }, true);
  document.addEventListener('keydown', (e) => {
    if (['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End', ' '].includes(e.key)
      && !e.target.closest('input, textarea, [contenteditable="true"]')) clearTocPin();
  });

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
    if (state.tocPin !== null && state.headings[state.tocPin]) current = state.tocPin;
    if (current === state.activeToc) return;
    state.activeToc = current;
    state.tocButtons.forEach((btn, i) => {
      const active = i === current;
      btn.classList.toggle('active', active);
      btn.closest('.toc-row')?.classList.toggle('active', active);
    });
    const visibleBtn = refreshTocContext();
    const aside = visibleBtn?.closest('.post-aside');
    if (visibleBtn && visibleBtn.offsetParent !== null && aside) {
      const box = aside.getBoundingClientRect();
      const item = visibleBtn.getBoundingClientRect();
      if (item.top < box.top + 8) aside.scrollTop -= box.top + 8 - item.top;
      else if (item.bottom > box.bottom - 8) aside.scrollTop += item.bottom - box.bottom + 8;
    }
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
