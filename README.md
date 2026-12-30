# vulcanshen.github.io

vulcan 的作品入口，以及 app 的推廣頁、支援頁與隱私權政策，用 GitHub Pages 發布：<https://vulcanshen.github.io/>

| App | 推廣頁 | 支援頁 | 隱私權政策 |
|---|---|---|---|
| Alphade | <https://vulcanshen.github.io/alphade/> | <https://vulcanshen.github.io/alphade/support/> | <https://vulcanshen.github.io/alphade/privacy/> |
| HelpKnock | <https://vulcanshen.github.io/helpknock/> | <https://vulcanshen.github.io/helpknock/support/> | <https://vulcanshen.github.io/helpknock/privacy/> |
| Ciscrux | <https://vulcanshen.github.io/ciscrux/> | <https://vulcanshen.github.io/ciscrux/support/> | <https://vulcanshen.github.io/ciscrux/privacy/> |
| Catree | <https://vulcanshen.github.io/catree/> | <https://vulcanshen.github.io/catree/support/> | <https://vulcanshen.github.io/catree/privacy/> |

App Store Connect 的「行銷網址」、「支援網址」與「隱私權政策網址」依序填該 app 的這三個網址（英文）。其他語言的在地化欄位填該語言的頁面，例如繁體中文填 `<app>/zh-Hant/`、`<app>/support/zh-Hant/`、`<app>/privacy/zh-Hant/`；還沒有該語言頁面的填英文的。以前填過 `support/#zh-Hant` 這種網址的不用急著改，英文頁會轉到中文頁，下一版再改填新網址。

## 結構

```
index.html            首頁：只有深色。最上面是簡短的開場，不放任何 app，新增 app 不用改它；下面是作品區，每個作品一格、一樣大，可以按平台篩選（手機上篩選收在選單按鈕裡）
home.css              首頁與 terminu 家族頁的樣式
terminu/              terminu 家族頁：上面是自己做一個 terminu app 的流程，下面每個終端機 app 一格；og.jpg 是它的分享圖
tools/iso.py          畫網站上的 2.5D 圖，直接換掉頁面裡的舊圖（首頁的 terminu、Vorge、terminu-harness，家族頁的 terminu）
favicon.svg           網站的 icon，首頁頂部列也用它；favicon.ico、apple-touch-icon.png 是從它轉出來的 PNG 版本
og.jpg                首頁分享到社群時的預覽圖（1200×630），刻意不放任何 app，新增 app 不用改它
robots.txt            讓搜尋引擎跳過 template/，並指向 sitemap.xml
sitemap.xml           給搜尋引擎的頁面清單（template/ 以外的每一頁）
google21eac3e99c4491e5.html  Google Search Console 的網站驗證檔，內容不能改、也不能刪，刪了就會失去驗證
style.css             支援頁、隱私權政策共用的樣式
template/             支援頁與隱私權政策的範本，新 app 從這裡複製
icons/                首頁上其他作品的 icon（<名稱>.svg）
media/                首頁上其他作品的圖（作品沒有能直接連的圖檔時，複製一份放這裡）
<app>/index.html      推廣頁（各 app 自己設計，樣式也放在 <app>/ 裡）
<app>/support/        支援頁：英文在 index.html，其他語言在 <語言碼>/index.html（例如 zh-Hant/、ja/）
<app>/privacy/        隱私權政策：分法同支援頁
<app>/icon.png        頁首用的 icon（可再加 icon-dark.png）
```

純 HTML，不用 Jekyll（`.nojekyll`），本機開個靜態伺服器就能預覽，例如 `python3 -m http.server`。

## 加入一個 app

1. **支援頁與隱私權政策**：把 `template/support/`、`template/privacy/`（連同裡面的 `zh-Hant/`）複製成 `<app>/support/`、`<app>/privacy/`，把 `{{…}}` 換掉、照註解填內容，最後刪掉註解。這兩頁每個 app 都長一樣，只換內容，不改版面與樣式。
2. **推廣頁**：`<app>/index.html` 依該 app 的特性與受眾自己設計，版面、文案、樣式、中英文怎麼分都由各 app 決定，不跟其他 app 統一。樣式放在該 app 的資料夾裡（例如 `alphade/promo.css`），不要加進共用的 `style.css`。
3. **icon**：放 `<app>/icon.png`，有深色版就再放 `icon-dark.png`。
4. **首頁與上面的表格**：各加一行，在該 app 的分支加；表頭在 main。首頁的作品區照現有的 `<article class="work reveal">` 複製一格。每個作品一樣大，新的通常放前面：
   - `data-tags` 寫這個作品會出現在哪些篩選，用空格分開，一定要有 `all`。現有的篩選是 `macos`、`windows`、`linux`、`iphone`、`browser`、`terminal`、`claude`；要新的篩選時，在 `.filters` 裡加一個 `<button data-filter="…">`。
   - `style="--brand: R, G, B"` 設 app 的主色（逗號分隔的 RGB），畫面後面的光暈與名稱上方的小字用它。
   - `.work-visual` 放 app 本身的畫面：Mac 與桌面 app 用推廣頁的錄影（`<video data-play …>`，捲到時才播放），還沒有錄影時先放一張截圖（`<img>`，寫寬高與 `loading="lazy"`）；iPhone app 用兩張截圖（`.phones`）。畫面看不出作品在做什麼、關係比畫面重要的作品，可以改畫 2.5D 圖（`tools/iso.py`）。
   - 名稱上方的 `.overline` 寫平台（例如 `Mac`、`iPhone · iPad`），`h3` 放 icon 與名稱、連到推廣頁，`.pitch` 寫一句英文介紹；中文那句整句連到中文推廣頁（沒有另外做中文頁的話連到同一頁）。
   - 下載按鈕、支援頁與隱私權政策不放首頁，放在推廣頁上。
5. **搜尋引擎**：每一頁的 `<title>` 下一行放 `<link rel="canonical" href="https://vulcanshen.github.io/<這一頁的路徑>/">`（範本裡已經有，換掉 `{{app}}` 就好），並把每一頁的網址加進 `sitemap.xml`，`lastmod` 寫最後修改的日期。推廣頁另外要有 `<meta name="description">` 和 Open Graph 分享圖。

## 首頁上的其他作品

首頁是挑選過的作品入口，不是每個 repo 都放。

- 瀏覽器擴充功能與開發者工具不在這個網站做頁面：名稱連到作品自己的頁面（有的話）或 GitHub repo，中文那句連到中文的頁面或 README。這類作品直接在 main 加，不用開分支，格子的寫法同上。
- Terminal apps 是 terminu 家族。首頁只放一格 terminu，連到 `terminu/` 家族頁；點 Terminal 篩選時，這一格會換成每個 app 各一格，點 Claude Code 時會多出 terminu-harness。加一個 terminal app 要改三個地方，兩頁放的是同一種格子：
  1. `terminu/index.html`：在 Apps 那區照現有的 `<article class="work reveal" id="app-<名稱>">` 複製一格。`.overline` 寫它支援的系統。畫面直接連到該 repo 的 demo GIF（`https://raw.githubusercontent.com/vulcanshen/<repo>/HEAD/docs/….gif`，寫上 GIF 的寬高、`loading="lazy"`），所以 repo 換了 demo，這裡跟著換。
  2. `index.html`：把同一格貼在 terminu 那格後面，改成 `<article class="work member" data-tags="terminal" hidden …>`，icon 路徑拿掉 `../`。這種格子平常隱藏，點 Terminal（或它支援、但不是每個 app 都支援的系統）才出現。
  3. 在網站根目錄跑 `python3 tools/iso.py`，重畫首頁與家族頁上那張 2.5D 圖（app 清單從家族頁格子的 `id="app-…"` 讀）。
- terminal app 的系統篩選：每個 app 都支援的系統標在 terminu 那格（現在是 `macos linux`），只有部分 app 支援的系統標在支援的 app 的格子上（現在是 `windows`）。新加的 app 少了某個系統時，要把那個系統從 terminu 那格拿掉，改標在支援它的每個 app 上。
- 家族頁上 Build your own 那條流程線上是不是 app 的作品（設計原則、函式庫、plugin），不放 icon。
- icon 從作品的 repo 複製一份到 `icons/<名稱>.svg`；作品沒有 icon 的話就不放圖。
- 開了 GitHub Pages 的 repo 會佔用 `/<repo 名稱>/`（目前有 `yi-translate`、`bytedongle`、`traice`），這個網站的資料夾不要跟它們同名；反過來，這個網站用了 `terminu/`，terminu 的 repo 不要開 GitHub Pages；首頁連到這類頁面時寫完整網址，本機預覽才連得到。

## 支援頁與隱私權政策的規則

`template/` 已經照下面的規則做好。要改規則時，`template/`、`style.css` 和這裡一起改，再通知各 app 跟著改。

- **資料夾**：用小寫的 app 名稱，網址用資料夾，不出現 `.html`。
- **語言**：每種語言一頁。英文是 `<app>/support/`、`<app>/privacy/`，其他語言放在底下的 `<語言碼>/`（`zh-Hant`、`ja`、`ko`…，跟推廣頁用同一組語言碼），支援頁與隱私權政策有一樣的語言。`<html lang>` 設成該語言，字型才會對；日文、韓文的字型 `style.css` 已經處理，要加其他字型不同的語言時在 `style.css` 補 `:lang()` 規則。英文、繁中以外的頁面照英文頁翻譯。
- **頁首**：icon、app 名稱，右邊是語言選單（`<details class="langs">`）。選單列出這個 app 的所有語言，每種用自己的寫法（English、繁體中文、日本語…），目前這頁加 `aria-current="page"`，其他語言的連結加 `lang` 與 `hreflang`；頁尾那段 script 讓選單在點外面或按 Esc 時收起。以前中英文同一頁的 app（Alphade、HelpKnock）在英文頁的 `<head>` 加上範本註解裡的轉址 script，舊網址的 `#zh-Hant` 才會轉到中文頁。
- **支援頁**：`h2` 是「Support／支援」，接著 `.lead` 放商店的副標題，需要時放 `.notice`。之後依序是這些 `h3`：聯絡、開始使用（步驟用 `<ol>`）、該 app 自己的問答（每題一個 `h3`）、隱私（一兩句，連到隱私權政策）、系統需求。
- **隱私權政策**：`h2` 是「Privacy Policy／隱私權政策」，接著 `.meta` 放最後更新日期（`Last updated: October 12, 2026`／`最後更新：2026 年 10 月 12 日`，其他語言用該語言的日期寫法），再來 `.lead` 用一句話摘要這份政策。
  - 英文、繁中以外的翻譯頁，在日期下面再加一行 `.meta`，用該語言寫「翻譯與英文版不一致時，以英文版為準」，「英文版」連到英文頁。英文與繁中是原文，不加。app 內同語言的政策也要有這一句。
  - 章節依序是：收集哪些資料、資料存在哪裡、第三方（例如 Apple 內購：購買、打賞）、政策變更，每一節都要有。該 app 特有的章節（例如藍牙送出什麼、權限）插在「第三方」之前。
  - 「第三方」只列 app 實際用到的服務，不列當機報告這類作業系統本身的功能。
  - 「兒童」與「聯絡」只在 app 有收集資料時才寫：「兒童」放在「第三方」之後，說明怎麼處理兒童的資料；「聯絡」放在最後，用支援頁同一組聯絡方式。不收集任何資料的 app 都不寫，免得把「不收集」再講一次；聯絡方式在支援頁。
  - app 內也有政策的，兩邊逐字一致：照這裡的章節寫，app 內的版本跟著改。政策改了，最後更新日期一起改。
- **聯絡方式**：先放 issues，再放 email（`vulcan.shen.2304@gmail.com`）給沒有 GitHub 帳號的人；email 主旨預先帶 `[App 名稱]`。issues 用這個 repo 的，標題也預先帶 `[App 名稱]`；app 有自己公開、開著 Issues 的 repo 時（例如 Alphade），改連那個 repo 的 issues，標題就不用帶。文字照範本，支援頁可以再加一句請對方附上哪些資訊。隱私權政策有「聯絡」一節時也用同一組。
- **頁尾**：內容最後放一組 `.section-links`（app 名稱連到推廣頁、支援、隱私權政策、所有 app），連到同一種語言的頁面；推廣頁沒有這種語言的話，app 名稱連到英文推廣頁。最下面是 `© 年份 Vulcan Shen`。
- **主色**：在 `<html>` 上設 `--accent-light`（淺色模式）與 `--accent-dark`（深色模式）。（首頁不用這兩個，見上面的 `--brand`。）
- **icon**：macOS 的 icon 檔本身已經有形狀與陰影，直接放；iOS 的 icon 檔是滿版正方形，在 `<html>` 上設 `--icon-radius`（約 `22.37%`）。
- **警示**：需要醒目提醒時用 `<p class="notice">`。

## 注意

- 純 HTML 沒有共用的頁首頁尾，每頁各複製一份。改了版面要逐頁同步。
- 頁面跟著 app 一起公開：main 只放共用的骨架，每個 app 在自己的分支（例如 `alphade`、`helpknock`）做，從 main 開分支。App Review 會打開支援與隱私權政策網址，所以最晚在送審當天把該 app 的分支合併進 main 再推送。推送時只推 main，不要 `git push --all`。
- 要改 main 或某個 app 的分支時，不要在 repo 旁邊多開資料夾：在暫存目錄用 `git worktree add <暫存目錄>/site <分支>` 臨時開一個 worktree，改完 commit 後用 `git worktree remove <暫存目錄>/site` 移除。分支名稱跟資料夾同名（例如 `alphade`），git 指令裡分不清時在後面加 `--`。
- 推廣頁跟支援頁、隱私權政策放在同一個 app 分支，送審時一起公開。上架前還沒有商店連結，下載的地方不要放點了沒反應的按鈕；上架當天再換上 Apple 官方徽章與商店網址。徽章從 Apple 的行銷資源下載對應語言的圖檔，不要自己畫或改色，放在該 app 的資料夾裡。
- 共用的東西（`style.css`、首頁版面、README 的表頭與這份說明）只在 main 改。app 分支要用到新的共用樣式時，把 main 合併進來（`git merge main`）。
