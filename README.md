# Obsidian Spaced Repetition Enhanced

> Enhanced fork of [obsidian-spaced-repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) v1.13.9 by [Stephen Mwangi](https://github.com/st3v3nmw)

基于原版 SR 插件 v1.13.9 的增强分支，添加了几个实用功能，让间隔重复复习体验更好。

## ✨ Enhanced Features

### 1. Status Bar Tab View
- 状态栏显示 Tab 视图，快速切换复习模式
- 原版只有图标，增强版可直接看到当前复习状态

### 2. Open PDF Externally
- 新增"在外部程序打开 PDF"按钮
- 复习 PDF 附件时，可以一键用系统默认 PDF 阅读器打开
- 对需要做笔记或详细标注的场景特别有用

### 3. PDF Toolbar Anti-Squeeze
- 修复了 PDF 复习时工具栏被挤压变形的问题
- CSS + JS 双重保障（CSS `!important` 兜底 + JS 动态覆盖）
- PDF 工具栏始终保持正常高度和布局

## 📦 Installation

### Manual Install (推荐)
1. Download the latest release from [Releases](https://github.com/mulati/obsidian-spaced-repetition-enhanced/releases)
2. Extract to your vault's `.obsidian/plugins/obsidian-spaced-repetition-enhanced/` directory
3. Enable the plugin in Obsidian Settings → Community Plugins

### BRAT (可选)
可以通过 [BRAT](https://github.com/TfTHacker/obsidian42-brat) 添加本仓库来安装和自动更新。

## ⚠️ Important Notes

- **本插件会覆盖原版 SR 插件**，请先禁用原版再启用增强版，不要同时开启
- 数据格式与原版完全兼容，可以无缝切换
- `data.json` 包含用户设置，首次安装建议删除此文件让插件生成默认配置

## 🔧 Technical Details

| Item | Detail |
|------|--------|
| Base Version | v1.13.9 |
| Modified Files | `main.js`, `styles.css` |
| New Plugin ID | `obsidian-spaced-repetition-enhanced` |
| Version Scheme | `1.13.9-enhanced.X` |

### Modification Principles
- 只修改 `main.js` 和 `styles.css`，不改动源码编译流程
- manifest 版本号使用 `enhanced` 后缀区分原版
- 新功能使用回调模式注入，不破坏原有逻辑
- CSS 修改必须使用 `!important` 覆盖 Obsidian 默认样式

## 🙏 Credits

- **Original Author**: [Stephen Mwangi](https://github.com/st3v3nmw) - [obsidian-spaced-repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition)
- All core SR functionality (SM-2 algorithm, flashcard system, note review) is from the original project
- Enhancements by [Mulati](https://github.com/mulati)

## 📄 License

Same as the original project - MIT License.

---

*If you find this enhanced version helpful, please also give a ⭐ to the [original project](https://github.com/st3v3nmw/obsidian-spaced-repetition)!*
## Support

<!-- sponsor-qr:start -->
If this project helps you, you can support ongoing development with Alipay or Binance.

<p align="center">
  <img src="assets/sponsor/alipay.jpg" alt="Alipay support QR" width="260" />
  <img src="assets/sponsor/binance.png" alt="Binance support QR" width="260" />
</p>
<!-- sponsor-qr:end -->
