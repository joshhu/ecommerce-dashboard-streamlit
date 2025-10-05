# 電商資料探索性分析 (EDA)

本專案提供針對電商資料的全面性探索分析，包含營收分析、產品表現、地理分布與客戶體驗等多個面向。

## 專案結構

```
.
├── EDA_Refactored.ipynb    # 重構後的主要分析 notebook
├── data_loader.py          # 資料載入與處理模組
├── business_metrics.py     # 業務指標計算模組
├── requirements.txt        # 專案相依套件清單
├── README.md              # 專案說明文件
└── ecommerce_data/        # 資料目錄
    ├── orders_dataset.csv
    ├── order_items_dataset.csv
    ├── products_dataset.csv
    ├── customers_dataset.csv
    └── order_reviews_dataset.csv
```

## 功能特色

### 1. 模組化設計
- **data_loader.py**: 提供資料載入、合併、篩選等可重複使用的函式
- **business_metrics.py**: 封裝所有業務指標計算邏輯，包含完整的 docstrings

### 2. 可設定的分析框架
在 notebook 開頭設定分析參數，輕鬆切換不同時間範圍：

```python
ANALYSIS_YEAR = 2023      # 主要分析年份
COMPARISON_YEAR = 2022    # 比較基準年份
DATA_PATH = 'ecommerce_data'  # 資料目錄路徑
```

### 3. 完整的業務指標

#### 營收分析
- 總營收與年增率
- 平均訂單價值 (AOV)
- 月度營收趨勢
- 月增率 (MoM)

#### 產品分析
- 各產品類別營收排名
- 產品表現視覺化

#### 地理分析
- 各州營收分布
- 互動式地理地圖

#### 客戶體驗分析
- 平均評論分數
- 評論分數分布
- 配送速度對評論的影響
- 訂單狀態分布

### 4. 改善的視覺化
所有圖表都包含：
- 清楚且具描述性的標題
- 適當的軸標籤和單位
- 圖例（需要時）
- 日期範圍資訊
- 一致的配色方案

## 安裝與設定

### 1. 建立虛擬環境

使用 uv 建立虛擬環境（建議）：

```bash
uv venv
```

或使用 Python 內建的 venv：

```bash
python -m venv .venv
```

### 2. 啟動虛擬環境

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

### 3. 安裝相依套件

使用 uv（建議）：
```bash
uv pip install -r requirements.txt
```

或使用 pip：
```bash
pip install -r requirements.txt
```

## 使用方法

### 基本使用

1. 確保資料檔案位於 `ecommerce_data/` 目錄下
2. 啟動 Jupyter Notebook：
   ```bash
   jupyter notebook
   ```
3. 開啟 `EDA_Refactored.ipynb`
4. 依序執行所有 cells

### 自訂分析時間範圍

在 notebook 的設定區塊修改參數：

```python
# 分析設定參數
ANALYSIS_YEAR = 2024      # 改為要分析的年份
COMPARISON_YEAR = 2023    # 改為比較基準年份
DATA_PATH = 'ecommerce_data'
```

### 使用模組函式

您也可以在自己的程式碼中直接使用模組函式：

```python
from data_loader import load_datasets, filter_by_date_range
from business_metrics import calculate_total_revenue, generate_revenue_summary

# 載入資料
orders, order_items, products, customers, reviews = load_datasets()

# 準備資料
sales_data = prepare_sales_data(orders, order_items)
sales_delivered = filter_delivered_orders(sales_data)

# 篩選特定年份
sales_2023 = filter_by_date_range(sales_delivered, year=2023)

# 計算營收
revenue = calculate_total_revenue(sales_2023)
print(f"2023 年總營收: ${revenue:,.2f}")
```

## 資料字典

### 訂單資料 (orders_dataset.csv)
- **order_id**: 訂單唯一識別碼
- **customer_id**: 客戶唯一識別碼
- **order_status**: 訂單狀態 (delivered, canceled, shipped, processing, pending, returned)
- **order_purchase_timestamp**: 訂單購買時間
- **order_approved_at**: 訂單核准時間
- **order_delivered_carrier_date**: 物流商取貨時間
- **order_delivered_customer_date**: 客戶收貨時間
- **order_estimated_delivery_date**: 預估到貨時間

### 訂單項目資料 (order_items_dataset.csv)
- **order_id**: 訂單識別碼
- **order_item_id**: 訂單項目序號
- **product_id**: 產品識別碼
- **seller_id**: 賣家識別碼
- **shipping_limit_date**: 出貨期限
- **price**: 產品價格
- **freight_value**: 運費

### 產品資料 (products_dataset.csv)
- **product_id**: 產品唯一識別碼
- **product_category_name**: 產品類別
- **product_name_length**: 產品名稱長度
- **product_description_length**: 產品描述長度
- **product_photos_qty**: 產品照片數量
- **product_weight_g**: 產品重量（公克）
- **product_length_cm**: 產品長度（公分）
- **product_height_cm**: 產品高度（公分）
- **product_width_cm**: 產品寬度（公分）

### 客戶資料 (customers_dataset.csv)
- **customer_id**: 客戶識別碼
- **customer_unique_id**: 客戶唯一識別碼
- **customer_zip_code_prefix**: 郵遞區號前綴
- **customer_city**: 客戶城市
- **customer_state**: 客戶州別

### 評論資料 (order_reviews_dataset.csv)
- **review_id**: 評論唯一識別碼
- **order_id**: 訂單識別碼
- **review_score**: 評論分數 (1-5)
- **review_comment_title**: 評論標題
- **review_comment_message**: 評論內容
- **review_creation_date**: 評論建立時間
- **review_answer_timestamp**: 回覆時間

## 模組說明

### data_loader.py

提供資料載入與處理的函式：

- `load_datasets()`: 載入所有資料集
- `prepare_sales_data()`: 合併訂單與訂單項目
- `filter_delivered_orders()`: 篩選已交付訂單
- `filter_by_date_range()`: 根據日期範圍篩選
- `merge_with_products()`: 合併產品資料
- `merge_with_customers()`: 合併客戶資料
- `merge_with_reviews()`: 合併評論資料
- `categorize_delivery_speed()`: 配送速度分類

### business_metrics.py

提供業務指標計算的函式：

#### 營收指標
- `calculate_total_revenue()`: 計算總營收
- `calculate_revenue_growth()`: 計算營收成長率
- `calculate_monthly_revenue()`: 計算月度營收
- `calculate_monthly_growth()`: 計算月增率
- `calculate_average_order_value()`: 計算平均訂單價值

#### 訂單指標
- `calculate_total_orders()`: 計算總訂單數
- `calculate_order_status_distribution()`: 訂單狀態分布

#### 產品與地理指標
- `calculate_revenue_by_category()`: 各類別營收
- `calculate_revenue_by_state()`: 各州營收

#### 客戶體驗指標
- `calculate_average_review_score()`: 平均評論分數
- `calculate_review_score_distribution()`: 評論分數分布
- `calculate_average_delivery_time()`: 平均配送時間
- `calculate_review_by_delivery_time()`: 配送時間與評論關係

#### 綜合報告
- `generate_revenue_summary()`: 產生完整營收摘要報告

## 主要改善項目

相較於原始 notebook，本專案進行了以下重構：

### 1. 程式碼品質
- ✅ 建立可重複使用的函式，包含完整 docstrings
- ✅ 實作一致的命名規範和格式（遵循 PEP 8）
- ✅ 分離業務邏輯到獨立模組

### 2. 結構與文件
- ✅ 清楚的章節劃分與標題
- ✅ 目錄導覽
- ✅ 完整的資料字典
- ✅ 業務目標說明
- ✅ 觀察結果摘要

### 3. 視覺化品質
- ✅ 描述性標題
- ✅ 適當的軸標籤和單位
- ✅ 一致的配色方案
- ✅ 圖表中包含日期範圍資訊

### 4. 可設定性
- ✅ 集中的設定參數
- ✅ 可適用於任何日期範圍的通用函式
- ✅ 彈性的資料路徑設定

### 5. 可維護性
- ✅ 模組化設計
- ✅ 清楚的程式碼結構
- ✅ 完整的文件
- ✅ 易於擴展的架構

## 注意事項

- 本分析假設所有資料已經過適當清理
- 業務指標計算不包含任何預設的門檻值
- 所有文件與註解使用繁體中文台灣用語
- 遵循 PEP 8 程式碼格式規範

## 授權

本專案僅供學習與分析使用。

## 貢獻

歡迎提出問題或建議改善方案。

## 聯絡資訊

如有任何問題，請透過專案的 issue tracker 提出。
