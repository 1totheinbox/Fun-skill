# 網頁設計與視覺化 Skills

共 10 組 GitHub 上游；版本固定在 [鎖定清單](design-skills.lock.json) 的完整 commit。
全部裝到本 repo 的 `.claude/skills/`，不改全域設定，也不執行第三方安裝器。

在本 repo 根目錄執行（需要 Git、Python 3 與網路）：

```sh
python scripts/install-design-skills.py
```

Windows 也可用 `py -3 scripts/install-design-skills.py`。安裝後在這個 repo 開啟 Claude Code；不會自動安裝到 ChatGPT 或 Codex。
已安裝且內容一致的技能會跳過；若同名資料夾已有不同內容，程式會停止，不會覆寫。

| 上游 | 收錄內容 | 用途與需求 |
| --- | --- | --- |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `hallmark` | 網站藝術方向、主題與畫面檢核；瀏覽器檢核需 Node／瀏覽器。 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `banner-design`, `brand`, `design-system`, `design`, `slides`, `ui-styling`, `ui-ux-pro-max` | 設計系統、配色、字體與 UX 資料庫；主技能的檢索需 Python 3。 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `design-taste-frontend` | 品牌網站藝術方向、版面與素材；部分檢核需 Node 22+ 與 Chromium。 |
| [oso95/scroll-world](https://github.com/oso95/scroll-world) | `scroll-world` | 捲動驅動影片與 3D 感落地頁；已有素材可直接使用，部分影片生成選項用外部服務。 |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `better-accessibility`, `better-colors`, `better-interface`, `better-layout`, `better-motion`, `better-typography`, `better-ui`, `better-writing`, `break`, `build-design`, `explain-interface`, `interface-review`, `state-machine`, `variant` | 介面評審、可及性、字體、排版、文案與動效；不收通用自主流程 afk、upskill。 |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | `frontend-slides` | HTML 簡報、模板與轉場；匯入 PPTX 時另需 Python 依賴。 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | `diagram-design` | 編輯風格的 HTML／SVG 圖表、模板與版面檢核。 |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | `archify` | 互動架構圖、流程圖與程式庫說明；本次收主技能，不含選配 archify-pr。 |
| [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | `clone-website` | 重建有權重製的網頁；僅收 Skill，不含 Next.js 範本。 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | `stitch-react-components`, `stitch-react-native`, `stitch-react-vite-dashboard`, `stitch-remotion`, `stitch-shadcn-ui`, `stitch-code-to-design`, `stitch-extract-design-md`, `stitch-extract-static-html`, `stitch-generate-design`, `stitch-manage-design-system`, `stitch-upload-to-stitch`, `stitch-design-md`, `stitch-enhance-prompt`, `stitch-site-md`, `stitch-loop`, `stitch-taste-design` | Google Stitch 設計、轉換與工具三套技能；需另設定 Stitch MCP，金鑰勿入庫。 |

## 使用注意

- Hallmark 或 Taste 擇一決定藝術方向，再用 Jakub 的 `better-interface`、`better-accessibility` 與 `better-motion` 分項打磨。教學頁面先確保手機可讀、鍵盤可操作、尊重減少動態效果的設定。
- `frontend-slides` 用於 HTML 簡報；`diagram-design` 適合編輯風格圖表，`archify` 適合互動架構與流程圖。
- 安裝不會啟用外部服務、測試瀏覽器、部署網站或讀取金鑰。Scroll World 與 Clone Website 設為手動叫用；Stitch 要另外設定 MCP，名稱以 `stitch-` 區隔。
- 為避免把上游指令設為 Claude Code 自動執行，移除 Taste 的自動 Stop hook；需要時可手動執行上游文件的檢核。
- 每份生成的 Skill 都保留 `SOURCE.md`；授權與上游 notices 收在 `.claude/skills/THIRD_PARTY_LICENSES/`。第三方素材仍須遵守其個別授權與標示，不因收藏庫原始碼授權而改變。
