# 更新日志

## 0.2.0

### 功能

- 在游戏项目中直接向 Agent 描述需求。插件通过一个 Skill 指导 Agent 接入 FBInstant、适配玩法并复用项目的构建流程。
- 提供 HTML5、Cocos Creator、Unity WebGL、Godot Web 等项目的导出指引。
- 可使用项目已有命令或随附的 Python 脚本打包。脚本会检查入口和配置，回读 ZIP，并防止覆盖已有文件。
- 生成新包后，Agent 会返回文件路径、大小和后台验证步骤。已有测试版可直接进入 Facebook 开发者后台验证。

### 使用变化

- 插件无需配置，不注册原生工具或快捷命令。Agent 按项目授权编辑文件和调用构建工具。
- 游戏通过官方 SDK 或工程已有的接入代码启动。依赖插件注入脚本的项目需要在游戏工程中完成 [SDK 接入](skills/facebook-instant-games/references/integration.md)。
- 上传测试包、设置测试版本、送审和发布由用户控制。
