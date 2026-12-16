# Facebook 构建中的 SDK 接入

先从入口追到实际首场景。核对工程的 SDK 版本和目标应用，改动限于 Facebook 构建。保留已经工作的接入，别把网页预览、微信或抖音的启动逻辑一起改掉。

## 选择一条启动路径

- **引擎或游戏已经接入**　沿用现有加载和启动顺序。检查动态加载器和构建模板，避免在组件里再初始化。Creator 3.8 的 `fb-instant-games` 模板可在 `index.js` 中先初始化，再执行 `application.start()`，最后才启动平台。不要让场景启动反过来等待平台启动完成。检查实际 SDK 标签，旧模板需要迁移时把改动保留在平台模板或构建步骤中。Unity 工程已有 C# 桥接时复用它。
- **新接入**　按目标应用核对 [Meta Quick Start](https://developers.facebook.com/documentation/games/build/quick-start) 和 [v8.0 API](https://developers.facebook.com/documentation/games/sdk-reference/v8.0)。v8.0 示例在 Facebook 专用入口的游戏脚本之前加载 `<script src="https://connect.facebook.net/en_US/fbinstant.8.0.js"></script>`。在实际加载器中按下列顺序调用。将示意函数替换成项目真实实现，已有的加载任务只执行一次。

```js
async function enterFacebookGame() {
  const sdk = window.FBInstant
  await sdk.initializeAsync()
  const supported = new Set(sdk.getSupportedAPIs())
  connectGameLifecycle(sdk, supported)
  await loadFirstScene(fraction => {
    sdk.setLoadingProgress(Math.max(0, Math.min(99, Math.floor(fraction * 100))))
  })
  sdk.setLoadingProgress(100)
  await sdk.startGameAsync()
  enablePlayerInput()
}
enterFacebookGame().catch(showStartupError)
```

此处加载器返回 0 到 1 的进度。若项目已有百分比就直接使用。失败要给玩家可见的恢复入口，避免卡在加载页。普通网页入口保留原流程。Zero Permissions 下如需显示姓名、头像，使用 Meta 的 Overlay Views。

## 本次需求涉及的功能

- 在 `connectGameLifecycle` 中按 SDK 支持情况注册 `onPause`、`onResume`，并处理页面可见性变化。恢复时保留玩家的静音偏好和主动暂停状态。按窗口可用区域、画布比例、点击坐标及横竖屏调整界面。
- 初始化后按 `getSupportedAPIs()` 和方法可用性开启可选功能。存档读取失败保留已有进度，避免用空值覆盖云端。将写入及同步连接到实际存档点。
- 激励视频与插屏使用各自的广告位。只有激励展示成功才按业务编号发一次奖励，取消或失败不发奖。结束后恢复操作和音频。分享由玩家触发，素材来源如实填写。缺少广告位或服务时标明具体缺口。
- 对照 [Meta 更新记录](https://developers.facebook.com/documentation/games/whats-new/changelog) 核对影响本次改动的接口。引擎配置可参考 [Creator 3.8 发布说明](https://docs.cocos.com/creator/3.8/manual/en/editor/publish/publish-fb-instant-games.html)。
