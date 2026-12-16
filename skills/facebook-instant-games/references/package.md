# 生成用于后台测试的 ZIP

1. 选用本次正式导出目录。若只有静态网站或引擎目录里混有旧 ZIP、源码、密钥或开发文件，先在项目内准备干净的独立副本。仅收集运行所需文件，保留子路径和大小写。勿把工程根目录、历史构建、开发配置或访问凭据一起压缩。
2. 核对 `index.html` 引用的 SDK、游戏入口与关键资源，含引擎的加载器、WASM 和数据包。确认部署后不依赖本机开发服务器。检查 `fbapp-config.json`，有配置就合并并保留原有业务字段。首次接入可从下面的最小配置开始。按游戏需要在 `instant_games` 内选用 `orientation` 的 `PORTRAIT` 或 `LANDSCAPE`，保持与引擎一致。参见 [Meta 配置](https://developers.facebook.com/documentation/games/build/bundle-configuration)。

```json
{
  "instant_games": {
    "navigation_menu_version": "NAV_BAR"
  }
}
```

3. 优先使用项目已有的打包步骤。若需生成 ZIP，在游戏项目根目录用 Python 3.9+ 运行[打包脚本](../scripts/package.py)。从当前 SKILL.md 所在目录解析脚本的绝对路径，换成实际导出目录及未使用的输出路径。例如：

```sh
python3 -I "<Skill 目录>/scripts/package.py" "build/facebook-web" "facebook-instant/builds/v2/facebook.zip"
```

脚本只压缩已适配的目录并回读 ZIP，不改入口、不覆盖文件、不运行游戏。两个参数均相对项目根目录。输出必须在导出目录外。缺少 Python 时直接用已有 ZIP 工具压缩导出目录内的文件。引擎附带旧 ZIP 时在副本中排除该文件，别删原包。

4. 新包按 [Quick Start](https://developers.facebook.com/documentation/games/build/quick-start) 放置根级 `index.html` 和 `fbapp-config.json`，避免多套外层目录。回读核实文件列表、大小、完整性及本次更改的脚本或资源。以当前后台限制为准。对已有后台验证结果的版本，按实际表现处理，勿因本地目录差异自动改包或判定不能上线。

交付时示例用语为“已生成 `facebook-instant/builds/v2/facebook.zip`（实际大小）。已接入激励视频。待后台验证，完成首局后点复活，确认看完只复活一次，取消后仍能继续操作。”只写本次确实完成的项目。
