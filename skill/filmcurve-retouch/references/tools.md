# 本地调用与未来 MCP 映射

使用 PowerShell 7。从可信 FilmCurve 源码目录的 .venv/pyvenv.cfg 取基础 Python，加载该环境的依赖。先设置 FILMCURVE_HOME 指向可信源码目录。不要把照片目录设为代码目录。

~~~powershell
$run = "$HOME/.codex/skills/filmcurve-retouch/scripts/run.ps1"
$root = 'D:/Photos'
'{"version":1,"tool":"list_films"}' | & $run | ConvertFrom-Json
'{"version":1,"tool":"inspect_photo","files":["A.NEF"]}' | & $run -Root $root
'{"version":1,"tool":"preview","files":["A.NEF"],"recipe":{"film":"provia100f_rdp3","ev":0.3,"adjust":{"vibrance":15}}}' | & $run -Root $root
'{"version":1,"tool":"save_preset","recipe":{"film":"neutral","grain":1}}' | & $run -Root $root
'{"version":1,"tool":"export","files":["A.NEF","B.JPG"],"recipe":{"film":"neutral"},"format":"tiff16"}' | & $run -Root $root
~~~

每次输入一个 JSON 对象。动态值用 ConvertTo-Json -Depth 8 编码。files 使用授权目录内的相对路径，禁止越界和重复。仅 export 接受多张，格式为 png 或 tiff16。不同目录可分别处理。

recipe 是精简请求，缺省为 neutral、零 EV、无颗粒。ev 从 -3 到 3，grain 为 0 到 3 的整数，adjust 取 controls 所列键，每项依次给出下限、上限和默认值。输出 preset.json 为桌面版原生预设，不能直接作为精简请求。RAW 自动显影，逐张检查 raw 中的白平衡回退和参考图状态。

inspect_photo 和 preview 返回缩图统计。亮度分位数为编码 RGB 加权值，范围 0 到 255。dark_pct 和 bright_pct 表示三个通道均接近黑或白的比例，any_channel_high_pct 只要求一个通道接近上限。指标不等同于传感器过曝。

写入操作各自创建 root 下的新 folder，按返回的 preset、preview 或 outputs 拼接路径。退出码 1 表示异常，2 表示导出有失败。启动器会抛错，先检查标准输出 JSON 和已有文件。

当前使用 scripts/retouch.py 的 dispatch(request, root) 本地调用。未来可将五个同名动作映射为 MCP 工具。服务端需独立管理授权目录和素材 ID、校验请求并限制资源，对写入核对用户授权，过滤返回路径和错误信息。仅在发现并验证兼容服务后使用对应工具。