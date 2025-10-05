將 `@EDA_Refactored.ipynb` 轉換成專業的 Streamlit 儀表板，版面配置如下：

## 程式需求
- 使用 Streamlit 框架
- 使用 Python 3.10 版本
- 使用 `.venv` 環境，不要弄髒 `base`
- 使用 `uv` 來管理虛擬環境
- 使用 `requirements.txt` 來管理相依套件
- 使用 `README_dashboard.md` 來管理啟動說明
- 使用 `dashboard.py` 來管理儀表板程式
- 使用 `dashboard.md` 來管理儀表板 PRD
- 必須完全符合 PEP 8 的格式

## 版面結構
- **頂部區塊**：標題 + 日期範圍篩選器（全域套用）
    - 標題：靠左
    - 日期範圍篩選器：靠右
- **KPI 指標列**：4 張卡片（Total Revenue、Monthly Growth、Average order Value、Total Orders）
    - Total Revenue、Average Order Value 和 Total Orders 需要趨勢指標
    - 負趨勢使用紅色，正趨勢使用綠色
- **圖表網格**：2x2 配置
  - Revenue trend line chart：
      - 當前期間使用實線
      - 前一期間使用虛線
      - 加入網格線方便閱讀
      - Y 軸格式化 - 顯示 $300K 而非 $300,000
  - Top 10 categories bar chart 降序排列：
      - 使用藍色漸層（較低數值用淺色）
      - 數值格式化為 $300K 和 $2M  
  - Revenue by state：US choropleth map 依營收金額著色
      - 使用藍色漸層
  - Bar chart 顯示滿意度與配送時間關係：
	- x 軸：配送時間區間（1-3 天、4-7 天等）
	- y 軸：平均評分
- **底部列**：2 張卡片 
   - Average delivery time 含趨勢指標
   - Review Score：
   	- 大數字搭配星星
   	- 副標題："Average Review Score"

## 主要需求
- 所有圖表使用 Plotly
- 篩選器正確更新圖表
- 專業樣式搭配趨勢箭頭/顏色
- 不使用圖示
- 每列卡片高度一致
- 趨勢指標顯示兩位小數
- 包含 requirements.txt 和 README.md