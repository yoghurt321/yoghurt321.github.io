# Yoghurt321 · 折腾笔记

个人计算机科学笔记站。原生 HTML / CSS / JavaScript，无框架、无追踪，Markdown 驱动。

## 本地预览

```bash
python -m http.server 8123
```

打开 <http://127.0.0.1:8123/>。

## 写一篇新笔记

1. 把 Markdown 放进分类目录，例如 `article/0x0计算机科学基础/新笔记.md`。
2. 图片放在文章旁的图片目录，并在 Markdown 中使用相对路径，例如
   `![截图](新笔记_image/shot.png)`。
3. 重新生成索引：

   ```bash
   python tools/generate_articles.py
   ```

4. 一起提交 Markdown、图片和 `articles.json`，推送到 `main` 后 GitHub Pages 自动更新。

`articles.json` 提供标题、摘要、标签、阅读时间、封面和日期；摘要取正文首段，
标签按关键词自动匹配。想调整标签规则，修改 `tools/generate_articles.py` 中的 `TAG_RULES`。

## 结构

```text
index.html                 页面骨架
articles.json              文章索引（生成物）
article/<分类>/*.md        笔记正文与图片
static/css/blog.css        全部样式
static/js/blog.js          路由、渲染、搜索、主题
static/js/marked.min.js    Markdown 解析
tools/generate_articles.py 索引生成脚本
```

文章页支持代码复制、目录、阅读进度、图片灯箱；含 `$$…$$` 或 `\(…\)` 的公式会按需加载 MathJax。
