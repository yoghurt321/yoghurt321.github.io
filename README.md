# Yoghurt321 · 折腾笔记

个人计算机科学笔记站。原生 HTML / CSS / JavaScript，无框架、无追踪，Markdown 驱动。
界面使用 Material 3 设计语言，默认跟随系统明暗；独立目录页按 `article/` 下的大类归档。
首页顶部为全宽交互式抖动像素风景背景（`tools/make_scene.py` 生成暖色白昼 / 冷色夜晚两套画面）：
奶油色积云与右上太阳/月亮，左侧暖紫雪山、中央蓝紫主峰、右侧金色受光深蓝雪山及浅色远山，
左侧错落针叶林与金色阔叶树、金黄草甸、小湖、紫色岩石、成片粉紫野花与橙色蝴蝶；
背景向下渐隐为透明；站点顶部明暗切换时以切换按钮为圆心向外扩散像素抖动水波。
顶栏 brand 展示头像、统计与快捷按钮；归档面板上移到背景高度的 61.8% 处，以无边框磨砂玻璃浮在背景上层。
像素蝴蝶平时在背景上自在飞舞；鼠标移到背景上时逐渐聚拢跟随，离开后缓缓回到漫游；
鼠标附近还会有像素高亮与轻微扰动；字标边缘使用像素抖动与散点投影。

## 本地预览

```bash
python -m http.server 8123
```

打开 <http://127.0.0.1:8123/>。

## 写一篇新笔记

1. 把 Markdown 放进分类目录，例如 `article/0x0计算机科学基础/新笔记.md`。
2. 图片放在文章旁的图片目录，并在 Markdown 中使用相对路径，例如
   `![截图](新笔记_image/shot.png)`。
3. 提交 Markdown、图片并推送到 `main`。文章开头的 YAML front matter（如 `created`、`updated`）只作元数据，不会显示在正文。

推送到 `main` 后，`.github/workflows/refresh-index.yml` 会自动运行索引脚本，
把更新后的 `articles.json` 提交回仓库；GitHub Pages 随后重新部署。
首次部署可能短暂显示旧索引，自动提交完成后再刷新即可。

本地预览前可以手动生成一次索引：

```bash
python tools/generate_articles.py
```

`articles.json` 提供标题、摘要、标签、阅读时间、封面以及 `created` / `updated` 时间；摘要取正文首段，
标签按关键词自动匹配。`created` / `updated` 优先读取文章 front matter，缺失时沿用旧索引日期或文件时间。
首页按 `created` 归入年份、月份并倒序，组内也按 `created` 倒序，行内显示 `created`；右侧「近期更新」按 `updated` 倒序取 6 篇并显示更新日期；目录和分类按 `created` 倒序并显示 `created`。
目录页读取 `article/` 的一级子目录作为大类，大类内可再建子目录分层；
含 `README.md` 或 `SKILL.md` 的资料目录不收录为笔记。大类默认收起，点击展开文章列表，并且同一
时间只展开一个大类，避免文章多了以后页面过长。首页按年份、月份归档，年份可展开；
分类页按文章标签汇总全部笔记，点击标签即可筛选对应文章。标签固定为上线的 9 个，不再自动产生新标签。
想调整匹配关键词，修改 `tools/generate_articles.py` 中的 `TAG_RULES`。

工作流也可以在 GitHub 的 Actions 页面手动触发（Refresh article index → Run workflow）。

## 结构

```text
index.html                 页面骨架
articles.json              文章索引（生成物）
article/<分类>/*.md        笔记正文与图片
static/css/blog.css        全部样式
static/js/blog.js          路由、渲染、搜索、主题
static/js/marked.min.js    Markdown 解析
tools/generate_articles.py 索引生成脚本
.github/workflows/refresh-index.yml  推送后自动刷新索引
```

文章页支持代码复制、目录、阅读进度、图片灯箱；左侧目录按正文全部标题层级生成并默认折叠子级；点击父级条目会自动展开子级，
点击行尾箭头收起，没有标题时用正文段落兜底。含 `$$…$$` 或 `\(…\)` 的公式会按需加载 MathJax。
