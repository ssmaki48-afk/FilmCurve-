# FilmCurve 智能暗房 · AI Skill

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
