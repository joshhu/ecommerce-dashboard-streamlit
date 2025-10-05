# 電商業務分析儀表板

專業的 Streamlit 互動式儀表板，用於分析電商業務數據，提供全面的營收、產品、地理分布與客戶滿意度分析。

## 功能特色

### 📊 KPI 指標卡片
- **總營收**：顯示選定期間的總營收，含前期比較趨勢
- **月度成長率**：計算平均月對月成長率
- **平均訂單金額**：顯示 AOV（Average Order Value），含趨勢指標
- **總訂單數**：統計訂單總數，含前期比較

### 📈 互動式圖表

#### 2x2 圖表網格
1. **營收趨勢線圖**
   - 當前期間：實線顯示
   - 前一期間：虛線顯示
   - 支援網格線與數值格式化（$300K、$2M）

2. **Top 10 產品類別橫向長條圖**
   - 藍色漸層著色（數值越高顏色越深）
   - 降序排列
   - 數值標籤顯示

3. **各州營收分布地圖**
   - 美國地圖熱力圖
   - 藍色漸層顯示營收強度

4. **配送時間與滿意度關係**
   - 分析不同配送時間區間的平均評分
   - 區間：1-3 天、4-7 天、8+ 天

#### 底部指標卡片
- **平均配送時間**：含前期比較趨勢（配送時間降低顯示為正向）
- **平均評論分數**：大數字搭配星星視覺化

### 🎛️ 全域日期範圍篩選
- 位於右上角
- 支援自訂日期範圍
- 自動計算前一期間進行比較
- 所有圖表與指標即時更新

## 技術規格

- **框架**：Streamlit 1.28.0+
- **Python 版本**：3.10+
- **視覺化**：Plotly（所有圖表使用 Plotly）
- **資料處理**：Pandas 2.0+
- **程式碼標準**：完全符合 PEP 8

## 安裝說明

### 使用 uv（推薦）

```bash
# 建立虛擬環境
uv venv

# 啟動虛擬環境
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 安裝相依套件
uv pip install -r requirements.txt
```

### 使用標準 Python venv

```bash
# 建立虛擬環境
python -m venv .venv

# 啟動虛擬環境
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 安裝相依套件
pip install -r requirements.txt
```

## 啟動儀表板

確保虛擬環境已啟動，然後執行：

```bash
streamlit run dashboard.py
```

儀表板將在瀏覽器中自動開啟，預設網址為 `http://localhost:8501`

## 資料需求

儀表板需要以下資料檔案（位於 `ecommerce_data/` 目錄）：

- `orders_dataset.csv` - 訂單主檔
- `order_items_dataset.csv` - 訂單項目明細
- `products_dataset.csv` - 產品資訊
- `customers_dataset.csv` - 客戶資訊
- `order_reviews_dataset.csv` - 訂單評論

## 使用說明

1. **選擇日期範圍**：使用右上角的日期選擇器設定分析期間
2. **查看 KPI**：頂部四張卡片顯示關鍵業務指標與趨勢
3. **分析圖表**：
   - 營收趨勢：觀察當前與前期的營收變化
   - 產品類別：識別最賺錢的產品類別
   - 地理分布：了解各州的營收貢獻
   - 配送滿意度：分析配送速度對客戶滿意度的影響
4. **底部指標**：檢視配送效率與客戶滿意度

## 設計特點

### 專業視覺風格
- 一致的藍色配色方案
- 清晰的圖表標題與軸標籤
- 適當的數值格式化（K、M 單位）
- 趨勢指標使用紅綠色（負/正）

### 效能最佳化
- 使用 `@st.cache_data` 快取資料載入
- 高效的 Pandas 資料處理
- 最小化重複計算

### 響應式設計
- 使用 Streamlit 欄位系統
- 圖表自動調整寬度
- 支援不同螢幕尺寸

## 故障排除

### 常見問題

**Q: 儀表板無法啟動**
- 確認虛擬環境已啟動
- 檢查所有相依套件已安裝：`uv pip list`
- 確認 Python 版本 >= 3.10

**Q: 資料載入錯誤**
- 確認 `ecommerce_data/` 目錄存在
- 確認所有 CSV 檔案都在該目錄中
- 檢查檔案名稱是否正確

**Q: 圖表顯示異常**
- 清除 Streamlit 快取：在儀表板右上角選單選擇 "Clear cache"
- 重新整理瀏覽器頁面

## 程式結構

```
dashboard.py
├── 頁面配置設定
├── 資料載入函數
│   ├── load_data() - 載入所有資料集
│   └── prepare_sales_data() - 準備銷售資料
├── 業務指標計算函數
│   ├── calculate_kpis() - 計算所有 KPI
│   ├── format_currency() - 格式化貨幣顯示
│   └── categorize_delivery_speed() - 配送時間分類
└── 主程式
    ├── 頂部區塊（標題 + 日期篩選器）
    ├── KPI 指標列（4 張卡片）
    ├── 圖表網格（2x2 配置）
    └── 底部列（2 張卡片）
```

## 相依套件

詳見 [requirements.txt](requirements.txt)：

- pandas>=2.0.0 - 資料處理
- numpy>=1.24.0 - 數值運算
- plotly>=5.14.0 - 互動式圖表
- streamlit>=1.28.0 - Web 應用程式框架

## 授權

此專案僅供學習與分析使用。
