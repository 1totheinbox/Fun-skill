# Superpowers：開發流程與品質管理

上游：[obra/superpowers](https://github.com/obra/superpowers)，v7.0.2，固定 commit：`22f0b463e7a5e579904dd6211a520321035526f7`。MIT 授權。

## 安裝

在本 repo 根目錄執行（Git、Python 3、網路）：

```sh
python scripts/install-superpowers.py
```

Windows 可使用 `py -3 scripts/install-superpowers.py`。安裝器僅擷取固定版本的 15 個技能目錄及授權，不執行上游安裝器、不覆寫衝突內容、不修改全域設定。這是專案技能模式，不包含官方插件的 SessionStart hooks 或完整插件資源；跨技能引用、插件專屬工具及輔助功能可能需要官方插件。不要同時啟用兩套同名技能。

完整 Claude Code 插件：`/plugin install superpowers@claude-plugins-official`。Codex App 可從 Plugins 的 Coding 分類安裝；其他平台見[官方文件](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md)。

## 技能清單

- `brainstorming`
- `writing-plans`
- `executing-plans`
- `test-driven-development`
- `systematic-debugging`
- `verification-before-completion`
- `diagnosing-superpowers`
- `dispatching-parallel-agents`
- `subagent-driven-development`
- `requesting-code-review`
- `receiving-code-review`
- `using-git-worktrees`
- `finishing-a-development-branch`
- `writing-skills`
- `using-superpowers`

## 專案使用原則

- 使用者明示指令優先；簡單、可逆、低風險修改直接執行。
- 只有重大歧義、不可逆風險或新權限才要求確認；若技能流程要求額外停工，說明具體衝突。
- 多代理僅用於可獨立且有明顯效益的任務；驗證與風險相稱。
- 設計技能負責視覺與體驗，Superpowers 負責開發流程及品質。
- 不自動上傳診斷紀錄；官方視覺輔助功能可透過 SUPERPOWERS_DISABLE_TELEMETRY=true 停用遙測。

鎖定清單：[superpowers.lock.json](superpowers.lock.json)。授權：[MIT](licenses/superpowers-LICENSE)。
