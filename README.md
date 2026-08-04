# Collage Prompt Director

把真人口播视频或文字脚本，转化成可直接用于视频生成模型的「分层纸张拼贴」分镜与提示词包；本 Skill 不生成最终视频。

`collage-prompt-director` 会先引导你确定素材类型、风格参考和生成镜头时长，再根据视频时间线或文案语义设计分镜。它强调清晰的视觉隐喻、具有层次与投影的真实纸张材质，以及有节奏但不过度堆砌的转场与运动。

对于口播 A-roll，它会把原始出镜者当作受保护的摄影前景：保留人物、表演和原始时间线，仅让背景和周边道具变为拼贴世界。对于纯脚本项目，则会设计完整的纸张拼贴 B-roll 画面。

## 示例视频

<table>
  <tr>
    <th>Flow 纸张拼贴示例</th>
    <th>经济知识纸张拼贴示例</th>
  </tr>
  <tr>
    <td align="center">
      <a href="https://aikeda-ai.github.io/collage-prompt-director-skill/demo/flow.html">
        <img src="examples/flow-paper-collage-preview.gif" width="360" alt="Flow 纸张拼贴示例动图预览">
      </a>
    </td>
    <td align="center">
      <a href="https://aikeda-ai.github.io/collage-prompt-director-skill/demo/economic-knowledge.html">
        <img src="examples/economic-knowledge-paper-collage-preview.gif" width="360" alt="经济知识纸张拼贴示例动图预览">
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">3 秒 · 1920×1080 · 24 fps</td>
    <td align="center">4 秒 · 1920×1080 · 24 fps</td>
  </tr>
</table>

> 动图会在 README 中直接播放；点击任一动图会打开带声音和播放控件的原始 MP4。

## 功能亮点

- **两种素材路线** — 支持真人出镜口播 A-roll，也支持主题、脚本、字幕、转写稿和 SRT。
- **按语义切镜** — 区分“生成镜头”和镜头内“微节奏”，保留语义与自然停顿。
- **保护真人出镜者** — A-roll 采用严格的单人物规则，避免重复人物、人物变脸或背景出现其他人。
- **可直接复制的提示词** — 每个镜头产出一条完整、独立的英文视频生成提示词。
- **复古编辑拼贴美术** — 默认使用克制的美式复古纸张拼贴语言，不使用光滑的 3D 或 CGI 效果。

## 快速开始

1. 将本仓库安装为 Codex Skill。
2. 开启新的 Codex task，并指定使用 `collage-prompt-director`。
3. 按引导选择素材模式、风格参考和镜头时长。

## 安装

### Codex

```bash
git clone https://github.com/aikeda-ai/collage-prompt-director-skill.git ~/.codex/skills/collage-prompt-director
```

重启 Codex 或新建一个 Codex task，随后输入：

```text
使用 collage-prompt-director，把这段口播视频做成拼贴视频提示词包。
```

## 使用方式

### 真人口播 A-roll

上传一段包含真人出镜的口播视频。Skill 会检查时间线和关键画面，保留原始时间，并编写只改造背景与拼贴元素的提示词。

```text
1A, 2B, 3A
```

### 脚本或主题

提供主题、大纲、脚本、转写稿或 SRT。Skill 会设计完整的纸张拼贴 B-roll，并输出分镜表与逐镜头提示词。

```text
1B, 2B, 3C
主题：为什么人会拖延？时长 45 秒。
```

## 工作流程

```text
口播视频或脚本
        ↓
选择素材模式、风格参考、镜头时长
        ↓
分析时间线与语义转折
        ↓
制作分镜：镜头、微节奏、镜头运动、拼贴元素
        ↓
输出每个生成镜头可独立使用的英文提示词
```

## 文件说明

- `SKILL.md`：完整工作流与交付规则。
- `references/prompt-framework.md`：提示词模板与视觉约束。
- `scripts/inspect_video.py`：本地视频检查工具。
- `agents/openai.yaml`：Agent 配置。
- `examples/`：README 中使用的两个示例视频。

## 环境要求

- 支持本地 Skill 的 Codex。
- 检查 A-roll 时需要本机安装 `ffprobe` 和 `ffmpeg`。
- 本地 Whisper 为可选项；可用时，检查工具可产出带时间戳的转写初稿。

## License

MIT

<!-- AUTO-README-START -->

## Auto-generated Project Map

- Project: `collage-prompt-director-skill`

This block is managed by `update-readme` and can be regenerated at any time.

<!-- AUTO-README-END -->
