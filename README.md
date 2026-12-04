# Fun-skill：我的 Claude Code Skill 收藏庫

這個 repo 用來收藏可以在 [Claude Code](https://claude.com/claude-code) 使用的 skill。

所有 skill 都放在 `.claude/skills/` 底下。這是 Claude Code 的「專案 skill」位置：只要在這個 repo 裡開啟 Claude Code，裡面的 skill 就會自動載入，不需要另外安裝。Claude 會依照每個 skill 的 `description` 自行判斷何時使用，也可以直接輸入 `/<skill 名稱>` 叫用。

## 目前收錄的 skill

| Skill | 說明 | 來源 |
| --- | --- | --- |
| `modern-web-guidance` | 寫 HTML／CSS／前端 JS 前，先用 `npx modern-web-guidance` 搜尋並取得 Google Chrome 團隊整理的現代 Web 最佳實務（對話框、深色模式、表單、無障礙、效能、Web Components 等）。 | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) |
| `chrome-extensions` | 以 Manifest V3 最佳實務開發、除錯 Chrome 擴充功能，並協助上架 Chrome Web Store（權限說明、隱私權政策、審核清單）。 | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) |

每個 skill 資料夾內的 `SOURCE.md` 記錄了來源網址、原始路徑與複製時的 commit。

## 網頁設計與視覺化技能包

另收錄 10 組上游、44 個設計 Skills，以固定版本安裝到這個專案。見 [網頁設計與視覺化 Skills](DESIGN-SKILLS.md) 的清單和相依條件。此批檔案在執行 `python scripts/install-design-skills.py` 後才會出現在 `.claude/skills/`，並不隨一般 clone 自動下載。

## 開發流程與品質管理技能包

收錄 [Superpowers v7.0.2](SUPERPOWERS.md) 的 15 個固定版本 Skills。執行 `python scripts/install-superpowers.py` 安裝至 `.claude/skills/`；完整插件與專案技能模式的差異見說明文件。

## 目錄結構

```
.claude/skills/
├── modern-web-guidance/
│   ├── SKILL.md
│   ├── SOURCE.md
│   └── guides/…
├── chrome-extensions/
│   ├── SKILL.md
│   ├── SOURCE.md
│   └── references/…
└── THIRD_PARTY_LICENSES/
    └── modern-web-guidance-LICENSE
```

`THIRD_PARTY_LICENSES/` 不是 skill（裡面沒有 `SKILL.md`），只用來存放第三方授權條款。

## 新增 skill 的方法

1. 在 `.claude/skills/` 底下建立資料夾，資料夾名稱就是 skill 名稱：`.claude/skills/<名稱>/`
2. 資料夾內**至少要有一個 `SKILL.md`**，開頭需要 YAML frontmatter：

   ```markdown
   ---
   name: <名稱>
   description: 這個 skill 做什麼、什麼情況下該使用（Claude 靠這段判斷何時觸發）
   ---

   # 給 Claude 的操作說明
   ...
   ```

3. 其他輔助檔案（`references/`、`scripts/`、範本等）放在同一個資料夾內，並在 `SKILL.md` 裡用相對路徑提到它們。
4. 如果是從別處複製來的 skill：
   - 加一份 `SOURCE.md`，寫明來源網址、原始路徑與 commit hash。
   - 把對方的授權條款放進 `.claude/skills/THIRD_PARTY_LICENSES/`（若上游有 `NOTICE` 檔也一併保留）。
5. 更新本 README 的「目前收錄的 skill」表格。

## 從上游更新

以 `modern-web-guidance` 與 `chrome-extensions` 為例（兩者來自同一個上游 repo）：

```sh
# 1. 取得上游最新版本到暫存資料夾
TMP=$(mktemp -d)
git clone --depth 1 https://github.com/GoogleChrome/modern-web-guidance.git "$TMP/mwg"
NEW_COMMIT=$(git -C "$TMP/mwg" rev-parse HEAD)
OLD_COMMIT=$(grep -o '[0-9a-f]\{40\}' .claude/skills/modern-web-guidance/SOURCE.md | head -1)

# 2. 開新分支
git checkout -b update-modern-web-guidance

# 3. 用上游內容整個取代（保留自己的 SOURCE.md），這樣上游刪除的檔案也會一起刪掉
for s in modern-web-guidance chrome-extensions; do
  cp ".claude/skills/$s/SOURCE.md" "$TMP/$s-SOURCE.md"
  rm -rf ".claude/skills/$s"
  cp -R "$TMP/mwg/skills/$s" ".claude/skills/$s"
  cp "$TMP/$s-SOURCE.md" ".claude/skills/$s/SOURCE.md"
  # 更新 SOURCE.md 裡的 commit hash
  sed -i "s/$OLD_COMMIT/$NEW_COMMIT/g" ".claude/skills/$s/SOURCE.md"
done
cp "$TMP/mwg/LICENSE" .claude/skills/THIRD_PARTY_LICENSES/modern-web-guidance-LICENSE

# 4. 檢查差異後提交，開 PR 審核
git diff --stat
```

更新後記得：

- 手動修改 `SOURCE.md` 裡的「上游 commit 日期」與「複製日期」。
- 檢查上游是否新增或改名了 skill，若有需要一併調整本 README。
- 確認授權條款沒有變更。
- 在 macOS 上 `sed -i` 要寫成 `sed -i ''`。

## 授權

本 repo 收錄的第三方 skill 依其原始授權條款發布：

- `modern-web-guidance`、`chrome-extensions`：來自 GoogleChrome/modern-web-guidance，Apache License 2.0，全文見 [`.claude/skills/THIRD_PARTY_LICENSES/modern-web-guidance-LICENSE`](.claude/skills/THIRD_PARTY_LICENSES/modern-web-guidance-LICENSE)。
