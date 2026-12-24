# Computer Networks 01：从一次点击，走进互联网

主要基于南方科技大学 SUSTech（Southern University of Science and Technology）CS305 的 Week1-Introduction.pdf 核心知识。CS305 是课程编号。

成片规格：1920 × 1080，25 帧/秒，568.76 秒（约 9 分 29 秒），中文合成旁白、画面字幕、19 个场景。

内容包括互联网的组成与服务、协议、五层协议栈、网络边缘、应用组织方式、接入网、物理介质、分组交换、传输时延、路由与转发、存储转发、排队与丢包、电路交换、频分复用和时分复用。未包含教师介绍、评分、课程政策、作业提交与课堂规则。课件中仅作为后续路线图出现的安全、历史等主题不在本集展开。

## 使用

在此目录打开 PowerShell 7：

```powershell
npm ci
npm run studio
```

导出视频：

```powershell
npm run render
python work/normalize_audio.py
```

首次运行 Remotion 时会按需下载 Chrome Headless Shell。已锁定 Remotion 4.0.529 与其余依赖，package-lock.json 随源码交付。画面字体优先使用 Windows 的 Microsoft YaHei，移到其他平台时应安装兼容中文字体并更新 src/index.tsx 的 font。

交付版在 Remotion 导出后使用两遍响度归一化，将音轨目标设为 -16 LUFS、真峰值上限 -1.5 dBTP，不重新编码画面。该可选步骤需要 requirements.txt 中的 Python 依赖。

## 修改文稿和旁白

编辑 work/content.py 的中文文本，然后运行：

```powershell
python -m pip install -r requirements.txt
python work/prepare.py
npm run render
```

旁白由 edge-tts 调用 zh-CN-YunxiNeural 生成，需要网络。prepare.py 对未变化的文本复用缓存；变动后重新生成对应片段，并更新字幕与时长。源码包已附生成完成的音频、图像与时间线，直接渲染无需再次调用语音服务。

重新提取课件图示需要原始 PDF 位于课程目录的 lecs/Week1-Introduction.pdf。若只修改文稿，也可复用 public/images 中的既有图片。

## 文件

src/index.tsx 是 Remotion 画面和动画；src/data.json 是旁白及字幕时间线。work/content.py 是分镜、旁白原稿和页码来源；work/prepare.py 生成音频、字幕、文稿并提取图示。public/audio 与 public/images 是可复用素材。

output/CS305-Week1.mp4 为成片，output/CS305-Week1.srt 为可单独使用的字幕，output/讲解文稿.md 包含分场景讲稿与课件页码。

画面引用的原始图示来自用户提供的 Week1-Introduction.pdf 第 31、53 页，并在画面中标注。其余机制示意由 React/SVG 重绘。1,500 字节、10 Mbit/s 的例子为补充教学算例；7.5 Mbit、1.5 Mbit/s 的存储转发例子沿用第 64 页，明确忽略传播、处理与排队时延。

课件中年代较早的接入速率没有被作为当前产品规格介绍。本视频为基于课程内容制作的学习讲解，不标称为学校官方出品。

构建参考：[Remotion 渲染文档](https://www.remotion.dev/docs/cli/render)。
