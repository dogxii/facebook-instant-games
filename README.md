# Facebook Instant Games for OhMyGame

**0.2.0** · [更新日志](CHANGELOG.md) · [MIT](LICENSE) · [wan88888](https://github.com/wan88888)

在 OhMyGame 里说出需求，Agent 会接入 FBInstant、适配玩法，再用项目原有的引擎构建游戏，生成可上传到 Facebook 开发者后台测试的 ZIP。

> 给当前游戏接入 Facebook Instant Games SDK，保留普通网页版。适配暂停和音频恢复，构建 ZIP，告诉我在后台怎么验证。

完成后，Agent 会给出新 ZIP 的位置、大小、接入的功能和本次需要实测的操作。已有后台测试版本时，可以直接从验证开始。插件不会自动上传、切换测试版本、送审或发布。

## 安装和启用

使用支持 OhMyGame 插件 API `^2.39.0` 的版本。打开侧边栏 **插件**，任选一种安装方式。

| 来源 | 操作 |
| --- | --- |
| GitHub | 仓库公开后，选择 **添加 → 从 GitHub 或本机添加**，填入 `https://github.com/wan88888/facebook-instant-games`。指定 0.2.0 时可使用带 `/tree/v0.2.0` 的地址。 |
| 本机 | 在同一入口选择插件的 `.tgz` 文件，或选择解压后直接包含 `.ohmygame-plugin/plugin.json` 的文件夹。 |
| 插件市场 | 市场收录后，在 **发现** 搜索 **Facebook Instant Games**，核对发布者 `wan88888`，点击 **获取**。 |

打开游戏项目，在 **项目菜单 → 插件与技能 → 插件** 中确认已开启。插件无需配置，向 Agent 发送上面的示例即可。安装细节见 [OhMyGame 插件指南](https://www.ohmygame.ai/zh/docs/plugins/)。

插件安装包与游戏 ZIP 用途不同。上传到 Facebook 的是 Agent 为你的游戏生成的 ZIP。

## 引擎和构建环境

适用于 OhMyGame 通用项目、网页游戏和 Godot 游戏。需要从源码导出时，请使用与工程匹配的编辑器及导出工具。已有网页产物时可以直接指定目录。

| 游戏或引擎 | 接入与导出方式 |
| --- | --- |
| 静态 HTML5 | 收集入口、脚本和资源，在 Facebook 专用页面加载 FBInstant。 |
| Cocos Creator | 优先选用 Facebook Instant Games 构建目标，复用引擎的 SDK 启动流程。 |
| Unity | 使用 WebGL 导出，复用工程已有的 C# 桥接。 |
| Godot | 使用 Web 导出，保留加载器和数据文件。 |
| Phaser、LayaAir、Three.js 及其他网页游戏 | 使用已编译的网页目录或 OhMyGame 网页导出，保持资源相对路径。 |

优先复用项目的打包命令。随附的[打包脚本](skills/facebook-instant-games/scripts/package.py)需要 Python 3.9 或更高版本，仅使用标准库。没有 Python 时也可以使用现有 ZIP 工具。打包后请在目标应用中验证实际运行效果。

## 对话示例

| 你想做的事 | 可以直接发送 |
| --- | --- |
| 从已有导出生成测试包 | 把 `dist/` 的网页游戏适配到 Facebook Instant Games，在独立目录打包，保留原文件。 |
| 接入广告 | 把复活按钮接到已有 Facebook 激励视频广告位，播放成功只复活一次，取消后恢复游戏和音频。 |
| 更新已有项目 | 沿用 Facebook 的启动逻辑和横屏配置，重新构建 ZIP，给我文件路径，不上传。 |
| 验证已上传版本 | 游戏已上传到 Facebook，带我在手机上验证切后台后的音频和存档恢复，不重新构建。 |
| 修复实际问题 | Facebook 测试版在首局结束后卡住了。根据我提供的设备、复现步骤和脱敏日志修复，再打一个新包。 |

## 在 Facebook 后台验证

1. 打开 [App Dashboard](https://developers.facebook.com/apps/)，核对应用，进入 **Instant Games → Web Hosting**。
2. 新包选择 **Upload Version**。处理完成后，对该版本选择 **Stage for testing**。已有测试版可直接点 **Play**。
3. 用有测试权限的账号进入首局。按本次变更验证，比如切到后台再返回，检查音乐是否恢复、进度是否保留。触控和画面方向在目标手机上确认。

登录由你完成。不要在对话、代码或 ZIP 中放入密钥或访问令牌。详见 [Meta 测试指南](https://developers.facebook.com/documentation/games/build/game-testing)。

## 开发参考

[完整工作流程](skills/facebook-instant-games/SKILL.md) · [SDK 接入说明](skills/facebook-instant-games/references/integration.md) · [ZIP 目录与配置](skills/facebook-instant-games/references/package.md) · [图标授权](assets/NOTICE.md)

## English quick start

This community plugin guides the OhMyGame agent through FBInstant integration, gameplay adaptation and ZIP packaging. Open **Plugins → Add** and choose the public GitHub repository, an unpacked plugin folder or a local `.tgz`. Once listed, the plugin is also available in **Discover** under `wan88888`. Enable the plugin in your game project and try this prompt.

> Integrate Facebook Instant Games into this game, preserve the regular web build, and give me a ZIP and a short dashboard test plan.

Use your engine’s Facebook Instant Games target or a compiled web export. Load FBInstant once and connect it to the game’s actual startup and lifecycle events. Verify gameplay in **Instant Games → Web Hosting**. The plugin does not automatically upload, submit or release a build.

## 许可

插件代码和文档采用 [MIT 许可证](LICENSE)。原创图标按 [CC0 1.0](assets/NOTICE.md) 提供。本项目由社区维护，与 Meta 无官方隶属关系。
