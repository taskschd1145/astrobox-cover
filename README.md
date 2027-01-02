# AstroBox 头图生成 Skill

用于制作、重排和审阅 [AstroBox](https://astrobox.online/) 资源社区头图的 AI 设计 Skill。面向快应用、表盘、模块与插件，从项目功能提炼主视觉，生成可编辑的静态纯矢量 SVG。本 Skill **必须与 [Apple Design Skill](https://github.com/dickwu/apple-design-skill) 配合使用**。

![星夜曲奇 AstroBox 社区头图示例](assets/night-cookie-preview.png)

《星夜曲奇》示例由本 Skill 生成。标题与主体分层明确，星光的颜色贯穿背景与产品画面，甜点特写、玩法文案和主要操作按钮在缩略图下仍有清楚的主次。图中展示的是栅格化预览，Skill 的生成物仍为静态 SVG。

## 能力

- 默认生成 `1200 × 800`、`3:2` 的 SVG，默认保存为工作区的 `cover.svg`。
- 按快应用、表盘、模块和插件的展示特点选择构图，克制使用描边、光斑、图标和说明文字。
- 参考 AstroBox 官方提交规范、审核文档中的正反例，以及 Edition 2026 Figma 资源的卡片预览。
- 要求检查 `444 × 296` 缩略图的可读性，避免标题拥挤、主次颠倒和截图堆砌。
- 附带零依赖的 Python 检查脚本，检查 SVG 尺寸、静态元素、外链、位图嵌入和本地引用。

## 模型与工具

不限定 Codex。任何能够载入两项 Skill、阅读项目文件、编写 SVG、运行 Python 并预览渲染结果的 AI 助手都可以使用。支持 Agent Skills 的工具可以安装两项技能；其他助手可以先读取 [Apple Design Skill](https://github.com/dickwu/apple-design-skill) 的 `SKILL.md`，再读取本仓库的 [`SKILL.md`](SKILL.md) 与相关的 [`references/review.md`](references/review.md)。

建议优先选择审美和视觉布局能力较强的模型，例如 **GPT-6.3 Astra**。视觉模型建议不限定特定产品，也不替代必需的 Apple Design Skill。最终以原尺寸与社区卡片尺寸下的实际效果为准。运行结构检查脚本需要 Python 3.9 或更高版本。

## 获取与安装

先安装两项 Skill：

```powershell
npx skills add taskschd1145/astrobox-cover -g
npx skills add dickwu/apple-design-skill -g
```

需要更新时分别运行：

```powershell
npx skills update astrobox-cover
npx skills update apple-design
```

如果工具不支持 skills CLI，可分别克隆到它的 Skill 目录。这里用 Codex 的个人目录举例：

```powershell
git clone https://github.com/taskschd1145/astrobox-cover.git "$HOME/.codex/skills/astrobox-cover"
git clone https://github.com/dickwu/apple-design-skill.git "$HOME/.codex/skills/apple-design"
```

如需安装到 Codex 以外的工具，请将两项技能都放入其支持的目录。`agents/openai.yaml` 是 Codex 可选界面元数据。

## 使用

确保两项 Skill 均已安装后，在同一次任务中共同调用：

```text
$apple-design 与 $astrobox-cover 配合，为当前项目制作一张 AstroBox 社区头图。先读取两个 SKILL.md，使用 Apple Design 的审美与 Craft 判断确定布局，再遵守 AstroBox 的纯 SVG 与审核规范生成并目检。
```

审查已有头图时：

```text
$apple-design 与 $astrobox-cover 一起检查这张 AstroBox 头图，将 Apple 原生界面规则用于适用的产品界面，并结合视觉层级、审美观点和 AstroBox 审核标准给出可执行的重排方案。
```

先让 `apple-design` 从产品特点确立视觉观点、排版与删减方向，再由 `astrobox-cover` 检查资源类型、官方审核依据、SVG 结构与缩略图。生成后在原尺寸与社区卡片尺寸下复查字体、裁切、留白和视觉层级。两项 Skill 均保持完整能力，调用顺序可按任务调整。

## 检查脚本

在技能目录运行，传入自己的 SVG 成品：

```powershell
python scripts/check_svg.py "D:/path/to/cover.svg"
```

成功时退出码为 `0`，失败时打印原因并返回非零。脚本只接受静态 SVG 子集和本地 `#id` 引用，只检查结构与白名单。它不能代替实际渲染和安全审计，也不能判断审美或保证审核通过。

## 目录

```text
.
├── SKILL.md                 制作流程与验收约束
├── agents/openai.yaml       Codex 可选界面元数据
├── assets/night-cookie-preview.png  星夜曲奇示例预览
├── references/review.md     官方依据、示例观察与 Figma 预览
├── scripts/check_svg.py     SVG 结构检查
└── LICENSE                  MIT 许可证
```

## 官方资料与边界

- [资源提交规范](https://github.com/AstralSightStudios/AstroBox-Repo/blob/main/assets/docs/submission_standards.md)：`3:2` 比例如实用于头图，推荐尺寸为 `1200 × 800`，并说明使用知名 IP 时的额外要求。
- [官方社区源资源审核标准](https://github.com/AstralSightStudios/AstroBox-Repo/blob/main/assets/docs/review_standards.docx)：包含低质封面反例与优质封面示例。
- [AstroBox 设计资源 Edition 2026](https://www.figma.com/community/file/1593473381396977454)：设计画板与社区预览的参考。
- [NG 资源适配规范](https://github.com/AstralSightStudios/AstroBox-Repo/blob/main/assets/docs/ResAdptV2.md)：资源清单与封面文件的对应关系。

纯 SVG 是本 Skill 对生成物的约束。官方 Figma 中明确要求 SVG 的项目针对插件小部件图标，本项目不声明 AstroBox 客户端已全面支持 SVG 封面，也不代表 AstroBox 官方认可。实际投稿前请核对最新规范与目标客户端的兼容性。

## 许可证

本项目使用标准 MIT License，适用于本仓库文件，版权年份与权利人以 [`LICENSE`](LICENSE) 为准。Apple Design Skill 是单独安装的第三方项目，遵循其[仓库所附许可证](https://github.com/dickwu/apple-design-skill/blob/main/LICENSE)，不属于本仓库的 MIT 授权范围。
