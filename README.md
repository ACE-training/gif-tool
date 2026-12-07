# GIF 播放次數轉換工具

線上使用：<https://ace-training.github.io/gif-tool/>

一次轉換多個 GIF、影片（MP4／MOV／WebM，含 HEVC、ProRes、10-bit）、動態 WebP／APNG，輸出成：

- **GIF 檔**：只播一次（或 2 次、3 次、無限循環），可選播完停在最後一格或第一格。
- **HTML（GIF）**／**HTML（影片）**：每個動畫一個資料夾（`index.html` + `data/animation.gif` 或 `data/animation.mp4`），可直接放進課程網頁或 SCORM。每次開啟都從頭播放，播完停住。

## 隱私

所有轉換都在使用者自己的瀏覽器裡完成，檔案不會上傳到 GitHub 或任何伺服器。網頁設有內容安全政策，禁止對外連線。

## 使用須知

- 請用 **Chrome 或 Edge** 開啟。其他瀏覽器可以轉 GIF，但沒有「儲存到資料夾」，也不能轉動態 WebP／APNG。
- 第一次開啟需下載約 14 MB（內含影片解碼器），之後瀏覽器會快取。
- 也可以把 `index.html` 下載到電腦，用 Edge 直接開啟離線使用。請勿在 Dropbox、雲端硬碟或 Email 的預覽畫面裡使用：那些預覽會擋下存檔與下載。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `index.html` | 工具本身（已內嵌影片解碼器），GitHub Pages 直接提供這個檔案 |
| `src/tool-template.html` | 工具的原始碼模板（解碼器位置以 `@@FFCORE_…@@` 標記） |
| `src/build.py` | 把解碼器嵌入模板，產生 `index.html` |
| `.nojekyll` | 讓 GitHub Pages 原樣提供檔案 |

### 重新建置 `index.html`

```bash
npm pack @ffmpeg/core@0.12.10 && tar xzf ffmpeg-core-0.12.10.tgz
python3 src/build.py src/tool-template.html package index.html
```

## 授權

內建的影片解碼器為 [ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm)（`@ffmpeg/core` 0.12.10，以 [FFmpeg](https://ffmpeg.org) 編譯，GPL 授權），原始碼見其專案頁面。本工具其餘程式碼即為本存放區中的 `src/tool-template.html` 與 `src/build.py`。
