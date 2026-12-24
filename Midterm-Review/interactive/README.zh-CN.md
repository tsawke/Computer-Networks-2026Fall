# 中英文交互复习页面

英文首页为 `index.html`，章节为未加语言后缀的三个 HTML 文件；中文首页为 `index.zh-CN.html`，章节采用 `.zh-CN.html` 后缀。顶部语言入口可切换到同一章节的另一语言版本。两版采用相同的 PSE Review 阅读布局，共用课件原图、数学表达式和交互逻辑。原始截图及协议代码保留资料原文。

页面由 `build.py` 与三个 `*_content.py` 章节模块生成。`localization.py` 将输出整理为纯英文，并根据 `i18n/*.zh-CN.json` 的完整翻译映射构建中文版；遇到缺少的翻译时停止构建。修改英文讲解后应同步更新翻译映射。`reader.css` 是样式源文件，`reader.js` 是交互源文件；`style.css`、`app.js` 与 HTML 为构建输出。

在本目录运行 `python build.py` 可重新构建。生成缺少的课件图片需要安装 `pypdfium2`；已有页面可直接离线阅读。原课件与作业目录应保留在当前相对位置。线上发布另用复习目录下的 `work/build_web_release.py` 生成受限文件清单的发布包，原始 PDF 保留在课程 workspace，所引用的原页图片随页面发布。

数学排版采用 `math_markup.py`、`math-render.js` 和 `assets/katex/` 内的 KaTeX 0.19.1、字体及许可证。自测反馈、计算器结果与静态公式均通过同一渲染器显示。在复习目录中运行 `work/check_localization.py`，可检查两版语言、章节锚点、公式、原图、正确选项和反馈公式的一致性；`work/check_math.py` 与 `work/check_math.cjs` 分别负责提取和严格解析 LaTeX。

最新考试范围截止并包含 3.4 可靠数据传输原理。详细 TCP 与拥塞控制位于截止位置之后；原题截图可能同时包含这些分问，页面已明确标注。

独立练习页为 `practice.html`（11 组范围内作业题，另附 26 道章节概念自测）与 `practice-compact.html`（9 组代表性作业题），均有对应的 `.zh-CN.html` 中文版。`practice_pages.py` 从三个 `practice_*.py` 数据模块生成网页，并将入口加入首页和章节导航；`practice_markdown.py` 同步更新原有四份练习 Markdown 文档。题目与解答分区，每题可跳转到对应解答并展开原题截图；补充概念自测另行标注。
