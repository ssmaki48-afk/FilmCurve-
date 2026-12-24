# FilmCurve · AI Skills

**CoBuild — Build together. Legacy — Let it live beyond us.**

共同创造，让它比我们走得更远。

| Skill | 用途 | 示例请求 |
| --- | --- | --- |
| [CoBuild · 共筑](cobuild/SKILL.md) | 协作开发、技术验证和版本规划 | $cobuild 根据公测反馈设计一个可复现的性能实验。 |
| [Legacy · 传承](legacy/SKILL.md) | 项目交接、历史决策与复测 | $legacy 核对这个项目的接手指南，列出尚未验证的步骤。 |
| [FilmCurve · 智能暗房](filmcurve-retouch/SKILL.md) | 摄影建议与本地调色 | $filmcurve-retouch 给我两套调色建议。 |

## 安装与使用

下载仓库后，把需要的子目录完整复制到 ~/.codex/skills/，例如 ~/.codex/skills/cobuild/SKILL.md。新建会话，用表中的名称调用。共筑和传承可以单独使用，适用于其他项目，无需 FilmCurve 引擎。

- [共筑决策与实验卡](cobuild/references/cards.md) 可用于记录实验依据与验收标准。
- [传承交接模板](legacy/references/handoff.md) 可作为项目根目录的 HANDOFF.md。在仓库根目录运行以下命令检查六个中文章节和简单本地文件链接。需要 Python 3.9+，请替换项目路径。检查通过不代表构建或独立交接成功。

~~~sh
python -B skill/legacy/scripts/check.py "/path/to/project"
~~~

**English** — Copy each desired skill folder into ~/.codex/skills/ and start a new session. Use $cobuild for collaborative development and $legacy for project handoffs. Both work independently of FilmCurve. The optional Python checker expects the Chinese headings in the linked template.

## FilmCurve 智能暗房

[查看 Skill](filmcurve-retouch/SKILL.md) · [工具与参数](filmcurve-retouch/references/tools.md)

**仅安装公测版 EXE 时，可让 AI 根据你提供的照片给出手动调色建议。** 自动诊断、渲染预览、保存预设和批量导出需要另行具备 FilmCurve 引擎源码及依赖。本仓库未提供引擎，当前也不包含 MCP 服务。

## 安装到 Codex

将 filmcurve-retouch 整个目录复制到用户主目录下的 .codex/skills/，保留子目录结构。打开新会话，试试下面的请求。

> $filmcurve-retouch 看看这张照片，给我自然和暖调两套手动调色建议，说明如何保护高光。

## 已有开发环境时

在 Windows PowerShell 7 中设置 FILMCURVE_HOME，指向含 filmcurve_gui.py 和已配置 .venv 的可信源码目录。让 Codex 继承该环境变量。可先在同一终端验证胶片列表。

~~~powershell
$env:FILMCURVE_HOME = 'D:/dev/filmcurve'
'{"version":1,"tool":"list_films"}' | & "$HOME/.codex/skills/filmcurve-retouch/scripts/run.ps1"
~~~

脚本在本机运行，写入时在指定目录下新建输出文件夹。向 AI 提供照片前，请确认所用客户端的数据处理方式。

## English

Copy the entire filmcurve-retouch folder to ~/.codex/skills/ and start a new session. Ask $filmcurve-retouch for manual grading advice on a supplied photo. Automated rendering requires a trusted FilmCurve source checkout with its configured Python environment and PowerShell 7. Set FILMCURVE_HOME as shown above. The public installer alone cannot run the adapter. This repository does not bundle the engine or an MCP server.
