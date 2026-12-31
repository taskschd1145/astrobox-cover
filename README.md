# AstroBox 头图生成 Skill

用于制作、重排和审阅 [AstroBox](https://astrobox.online/) 资源社区头图的 Codex Skill。面向快应用、表盘、模块与插件，从项目功能提炼主视觉，生成可编辑的静态纯矢量 SVG。

![WLAN 模块 SVG 头图示例](assets/wlan.svg)

## 能力

- 默认生成 `1200 × 800`、`3:2` 的 SVG，默认保存为工作区的 `cover.svg`。
- 按快应用、表盘、模块和插件的展示特点选择构图，克制使用描边、光斑、图标和说明文字。
- 参考 AstroBox 官方提交规范、审核文档中的正反例，以及 Edition 2026 Figma 资源的卡片预览。
- 要求检查 `444 × 296` 缩略图的可读性，避免标题拥挤、主次颠倒和截图堆砌。
- 附带零依赖的 Python 检查脚本，检查 SVG 尺寸、静态元素、外链、位图嵌入和本地引用。

`assets/wlan.svg` 是为演示重新绘制的 WLAN 模块概念图，手表界面与键盘经过简化，未复制用户上传的反例截图或官方设计资源。

## 安装

需要 Codex，以及用于运行结构检查脚本的 Python 3.9 或更高版本。

克隆到 Codex 的个人技能目录。Windows PowerShell 7 示例：

```powershell
git clone https://github.com/taskschd1145/astrobox-cover.git "$HOME/.codex/skills/astrobox-cover"
```

如果设置了 `CODEX_HOME`，把目标目录改为 `$CODEX_HOME/skills/astrobox-cover`。目标目录应尚不存在。

## 使用

在 Codex 中按名称调用：

```text
$astrobox-cover 为当前项目制作一张 AstroBox 社区头图，突出核心功能。
```

也可以用于审查已有头图：

```text
$astrobox-cover 按官方示例检查这张头图，指出缩略图下的主要问题并给出重排方案。
```

Skill 会先确定资源名、类型与核心卖点，再绘制 SVG。生成后应在原尺寸与社区卡片尺寸下目检，确认字体、裁切、留白与视觉层级。

## 检查脚本

在技能目录运行：

```powershell
python scripts/check_svg.py assets/wlan.svg
```

也可以传入自己的成品：

```powershell
python scripts/check_svg.py "D:/path/to/cover.svg"
```

成功时退出码为 `0`，失败时打印原因并返回非零。脚本只接受静态 SVG 子集和本地 `#id` 引用，只检查结构与白名单。它不能代替实际渲染和安全审计，也不能判断审美或保证审核通过。

## 目录

```text
.
├── SKILL.md                 制作流程与验收约束
├── agents/openai.yaml       Codex 界面元数据
├── assets/wlan.svg          纯矢量 WLAN 示范
├── references/review.md     官方依据、示例观察与 Figma 预览
├── scripts/check_svg.py     SVG 结构检查
└── LICENSE                  MITNC-1.1 许可证
```

## 官方资料与边界

- [资源提交规范](https://github.com/AstralSightStudios/AstroBox-Repo/blob/main/assets/docs/submission_standards.md)：`3:2` 比例如实用于头图，推荐尺寸为 `1200 × 800`，并说明使用知名 IP 时的额外要求。
- [官方社区源资源审核标准](https://github.com/AstralSightStudios/AstroBox-Repo/blob/main/assets/docs/review_standards.docx)：包含低质封面反例与优质封面示例。
- [AstroBox 设计资源 Edition 2026](https://www.figma.com/community/file/1593473381396977454)：设计画板与社区预览的参考。
- [NG 资源适配规范](https://github.com/AstralSightStudios/AstroBox-Repo/blob/main/assets/docs/ResAdptV2.md)：资源清单与封面文件的对应关系。

纯 SVG 是本 Skill 对生成物的约束。官方 Figma 中明确要求 SVG 的项目针对插件小部件图标，本项目不声明 AstroBox 客户端已全面支持 SVG 封面，也不代表 AstroBox 官方认可。实际投稿前请核对最新规范与目标客户端的兼容性。

## 许可证

本项目采用 [MIT + No Capture License (MITNC-1.1)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)，SPDX 标识为 `LicenseRef-MITNC-1.1`。`LICENSE` 按上游说明保留许可证全文，仅将版权行改为本项目署名。

MITNC 的 `NC` 指 **No Capture**。非排除方可用于商业项目、修改、再分发和销售。许可证对特定受控组织的模型研究与访问设置限制，详情以 [`LICENSE`](LICENSE) 全文为准。该许可证属于 source-available，并非 OSI 认可的 Open Source 许可证，也不是 Creative Commons 非商业许可证。
