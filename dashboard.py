"""
電商業務分析儀表板

此 Streamlit 應用程式提供電商業務的全面分析，包括：
- 營收趨勢分析
- 產品類別表現
- 地理分布
- 客戶評價與配送績效
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from pathlib import Path


# ==================== 頁面配置 ====================
st.set_page_config(
    page_title="電商業務分析儀表板",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================== 資料載入函數 ====================
@st.cache_data
def load_data():
    """載入所有電商資料集"""
    data_path = Path("ecommerce_data")

    orders = pd.read_csv(data_path / "orders_dataset.csv")
    order_items = pd.read_csv(data_path / "order_items_dataset.csv")
    products = pd.read_csv(data_path / "products_dataset.csv")
    customers = pd.read_csv(data_path / "customers_dataset.csv")
    reviews = pd.read_csv(data_path / "order_reviews_dataset.csv")

    return orders, order_items, products, customers, reviews


@st.cache_data
def prepare_sales_data(orders, order_items):
    """準備銷售資料"""
    # 合併訂單與訂單項目
    sales_data = pd.merge(
        left=order_items[['order_id', 'order_item_id', 'product_id', 'price']],
        right=orders[[
            'order_id', 'order_status', 'order_purchase_timestamp',
            'order_delivered_customer_date'
        ]],
        on='order_id'
    )

    # 只保留已配送的訂單
    sales_data = sales_data[sales_data['order_status'] == 'delivered'].copy()

    # 轉換時間欄位
    sales_data['order_purchase_timestamp'] = pd.to_datetime(
        sales_data['order_purchase_timestamp']
    )
    sales_data['order_delivered_customer_date'] = pd.to_datetime(
        sales_data['order_delivered_customer_date']
    )

    # 新增年月欄位
    sales_data['year'] = sales_data['order_purchase_timestamp'].dt.year
    sales_data['month'] = sales_data['order_purchase_timestamp'].dt.month
    sales_data['year_month'] = sales_data['order_purchase_timestamp'].dt.to_period('M')

    # 計算配送時間
    sales_data['delivery_days'] = (
        sales_data['order_delivered_customer_date'] -
        sales_data['order_purchase_timestamp']
    ).dt.days

    return sales_data


def categorize_delivery_speed(days):
    """將配送天數分類"""
    if days <= 3:
        return '1-3 天'
    elif days <= 7:
        return '4-7 天'
    else:
        return '8+ 天'


# ==================== 業務指標計算函數 ====================
def calculate_kpis(sales_data, start_date, end_date):
    """計算 KPI 指標"""
    # 當前期間資料
    current_data = sales_data[
        (sales_data['order_purchase_timestamp'] >= start_date) &
        (sales_data['order_purchase_timestamp'] <= end_date)
    ]

    # 計算期間長度
    period_days = (end_date - start_date).days

    # 前一期間資料（用於趨勢比較）
    prev_start = start_date - timedelta(days=period_days)
    prev_end = start_date - timedelta(days=1)
    prev_data = sales_data[
        (sales_data['order_purchase_timestamp'] >= prev_start) &
        (sales_data['order_purchase_timestamp'] <= prev_end)
    ]

    # 計算指標
    total_revenue = current_data['price'].sum()
    prev_revenue = prev_data['price'].sum()
    revenue_trend = ((total_revenue - prev_revenue) / prev_revenue * 100) if prev_revenue > 0 else 0

    total_orders = current_data['order_id'].nunique()
    prev_orders = prev_data['order_id'].nunique()
    orders_trend = ((total_orders - prev_orders) / prev_orders * 100) if prev_orders > 0 else 0

    avg_order_value = current_data.groupby('order_id')['price'].sum().mean()
    prev_aov = prev_data.groupby('order_id')['price'].sum().mean() if len(prev_data) > 0 else 0
    aov_trend = ((avg_order_value - prev_aov) / prev_aov * 100) if prev_aov > 0 else 0

    # 計算月度成長率
    monthly_revenue = current_data.groupby('year_month')['price'].sum()
    monthly_growth = monthly_revenue.pct_change().mean() * 100 if len(monthly_revenue) > 1 else 0

    return {
        'total_revenue': total_revenue,
        'revenue_trend': revenue_trend,
        'total_orders': total_orders,
        'orders_trend': orders_trend,
        'avg_order_value': avg_order_value,
        'aov_trend': aov_trend,
        'monthly_growth': monthly_growth
    }


def format_currency(value):
    """格式化貨幣數值（使用 K 和 M）"""
    if value >= 1_000_000:
        return f"${value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"${value/1_000:.0f}K"
    else:
        return f"${value:.0f}"


# ==================== 主程式 ====================
def main():
    # 載入資料
    orders, order_items, products, customers, reviews = load_data()
    sales_data = prepare_sales_data(orders, order_items)

    # ==================== 頂部區塊 ====================
    col1, col2 = st.columns([3, 1])

    with col1:
        st.title("📊 電商業務分析儀表板")

    with col2:
        # 日期範圍篩選器
        min_date = sales_data['order_purchase_timestamp'].min().date()
        max_date = sales_data['order_purchase_timestamp'].max().date()

        date_range = st.date_input(
            "日期範圍",
            value=(max_date - timedelta(days=365), max_date),
            min_value=min_date,
            max_value=max_date,
            key="date_range"
        )

    # 處理日期範圍
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        start_date = pd.Timestamp(start_date)
        end_date = pd.Timestamp(end_date)
    else:
        start_date = pd.Timestamp(max_date - timedelta(days=365))
        end_date = pd.Timestamp(max_date)

    # 篩選資料
    filtered_data = sales_data[
        (sales_data['order_purchase_timestamp'] >= start_date) &
        (sales_data['order_purchase_timestamp'] <= end_date)
    ]

    # 計算 KPI
    kpis = calculate_kpis(sales_data, start_date, end_date)

    st.divider()

    # ==================== KPI 指標列 ====================
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    with kpi1:
        st.metric(
            label="總營收",
            value=format_currency(kpis['total_revenue']),
            delta=f"{kpis['revenue_trend']:.2f}%",
            delta_color="normal"
        )

    with kpi2:
        st.metric(
            label="月度成長率",
            value=f"{kpis['monthly_growth']:.2f}%",
            delta=None,
            delta_color="off"
        )

    with kpi3:
        st.metric(
            label="平均訂單金額",
            value=format_currency(kpis['avg_order_value']),
            delta=f"{kpis['aov_trend']:.2f}%",
            delta_color="normal"
        )

    with kpi4:
        st.metric(
            label="總訂單數",
            value=f"{kpis['total_orders']:,}",
            delta=f"{kpis['orders_trend']:.2f}%",
            delta_color="normal"
        )

    st.divider()

    # ==================== 圖表網格 (2x2) ====================
    chart_row1_col1, chart_row1_col2 = st.columns(2)

    # 圖表 1: 營收趨勢線圖
    with chart_row1_col1:
        st.subheader("營收趨勢")

        # 當前期間資料
        current_monthly = filtered_data.groupby('year_month')['price'].sum().reset_index()
        current_monthly['year_month_str'] = current_monthly['year_month'].astype(str)
        current_monthly['period'] = '當前期間'

        # 前一期間資料
        period_days = (end_date - start_date).days
        prev_start = start_date - timedelta(days=period_days)
        prev_end = start_date - timedelta(days=1)
        prev_data = sales_data[
            (sales_data['order_purchase_timestamp'] >= prev_start) &
            (sales_data['order_purchase_timestamp'] <= prev_end)
        ]
        prev_monthly = prev_data.groupby('year_month')['price'].sum().reset_index()
        prev_monthly['year_month_str'] = prev_monthly['year_month'].astype(str)
        prev_monthly['period'] = '前一期間'

        # 合併資料
        combined_monthly = pd.concat([current_monthly, prev_monthly])

        fig_revenue = go.Figure()

        # 當前期間 - 實線
        current_line = current_monthly
        fig_revenue.add_trace(go.Scatter(
            x=current_line['year_month_str'],
            y=current_line['price'],
            mode='lines+markers',
            name='當前期間',
            line=dict(width=2),
            marker=dict(size=6)
        ))

        # 前一期間 - 虛線
        if len(prev_monthly) > 0:
            fig_revenue.add_trace(go.Scatter(
                x=prev_monthly['year_month_str'],
                y=prev_monthly['price'],
                mode='lines+markers',
                name='前一期間',
                line=dict(width=2, dash='dash'),
                marker=dict(size=6)
            ))

        fig_revenue.update_layout(
            xaxis_title="月份",
            yaxis_title="營收",
            hovermode='x unified',
            showlegend=True,
            height=400,
            yaxis=dict(
                tickformat='$,.0f',
                gridcolor='lightgray'
            ),
            xaxis=dict(gridcolor='lightgray')
        )

        # 格式化 Y 軸為 K/M
        fig_revenue.update_yaxes(tickformat=".2s")

        st.plotly_chart(fig_revenue, use_container_width=True)

    # 圖表 2: Top 10 產品類別
    with chart_row1_col2:
        st.subheader("Top 10 產品類別")

        # 合併產品資料
        sales_with_category = pd.merge(
            filtered_data,
            products[['product_id', 'product_category_name']],
            on='product_id'
        )

        # 計算各類別營收
        category_revenue = (
            sales_with_category
            .groupby('product_category_name')['price']
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        # 建立藍色漸層
        max_revenue = category_revenue['price'].max()
        category_revenue['color_intensity'] = category_revenue['price'] / max_revenue

        fig_category = go.Figure()

        fig_category.add_trace(go.Bar(
            x=category_revenue['price'],
            y=category_revenue['product_category_name'],
            orientation='h',
            marker=dict(
                color=category_revenue['color_intensity'],
                colorscale='Blues',
                showscale=False
            ),
            text=category_revenue['price'].apply(format_currency),
            textposition='outside'
        ))

        fig_category.update_layout(
            xaxis_title="營收",
            yaxis_title="",
            height=400,
            yaxis=dict(categoryorder='total ascending'),
            xaxis=dict(tickformat='$,.0f')
        )

        st.plotly_chart(fig_category, use_container_width=True)

    chart_row2_col1, chart_row2_col2 = st.columns(2)

    # 圖表 3: 各州營收地圖
    with chart_row2_col1:
        st.subheader("各州營收分布")

        # 合併客戶資料
        sales_with_customers = pd.merge(
            filtered_data[['order_id', 'price']],
            orders[['order_id', 'customer_id']],
            on='order_id'
        )
        sales_with_customers = pd.merge(
            sales_with_customers,
            customers[['customer_id', 'customer_state']],
            on='customer_id'
        )

        # 計算各州營收
        state_revenue = (
            sales_with_customers
            .groupby('customer_state')['price']
            .sum()
            .reset_index()
        )

        fig_map = px.choropleth(
            state_revenue,
            locations='customer_state',
            color='price',
            locationmode='USA-states',
            scope='usa',
            color_continuous_scale='Blues',
            labels={'price': '營收'}
        )

        fig_map.update_layout(
            height=400,
            margin=dict(l=0, r=0, t=0, b=0)
        )

        st.plotly_chart(fig_map, use_container_width=True)

    # 圖表 4: 配送時間與滿意度關係
    with chart_row2_col2:
        st.subheader("配送時間與滿意度")

        # 合併評論資料
        sales_with_reviews = pd.merge(
            filtered_data[['order_id', 'delivery_days']],
            reviews[['order_id', 'review_score']],
            on='order_id'
        ).drop_duplicates(subset=['order_id'])

        # 分類配送時間
        sales_with_reviews['delivery_category'] = (
            sales_with_reviews['delivery_days']
            .apply(categorize_delivery_speed)
        )

        # 計算平均評分
        delivery_satisfaction = (
            sales_with_reviews
            .groupby('delivery_category')['review_score']
            .mean()
            .reset_index()
        )

        # 排序
        category_order = ['1-3 天', '4-7 天', '8+ 天']
        delivery_satisfaction['delivery_category'] = pd.Categorical(
            delivery_satisfaction['delivery_category'],
            categories=category_order,
            ordered=True
        )
        delivery_satisfaction = delivery_satisfaction.sort_values('delivery_category')

        fig_delivery = go.Figure()

        fig_delivery.add_trace(go.Bar(
            x=delivery_satisfaction['delivery_category'],
            y=delivery_satisfaction['review_score'],
            marker_color='steelblue',
            text=delivery_satisfaction['review_score'].round(2),
            textposition='outside'
        ))

        fig_delivery.update_layout(
            xaxis_title="配送時間區間",
            yaxis_title="平均評分",
            height=400,
            yaxis=dict(range=[0, 5])
        )

        st.plotly_chart(fig_delivery, use_container_width=True)

    st.divider()

    # ==================== 底部列 ====================
    bottom_col1, bottom_col2 = st.columns(2)

    with bottom_col1:
        # 平均配送時間卡片
        avg_delivery = filtered_data['delivery_days'].mean()

        # 計算前一期間的平均配送時間
        period_days = (end_date - start_date).days
        prev_start = start_date - timedelta(days=period_days)
        prev_end = start_date - timedelta(days=1)
        prev_filtered = sales_data[
            (sales_data['order_purchase_timestamp'] >= prev_start) &
            (sales_data['order_purchase_timestamp'] <= prev_end)
        ]
        prev_avg_delivery = prev_filtered['delivery_days'].mean() if len(prev_filtered) > 0 else avg_delivery

        delivery_trend = ((avg_delivery - prev_avg_delivery) / prev_avg_delivery * 100) if prev_avg_delivery > 0 else 0

        st.metric(
            label="平均配送時間",
            value=f"{avg_delivery:.1f} 天",
            delta=f"{delivery_trend:.2f}%",
            delta_color="inverse"  # 配送時間越低越好
        )

    with bottom_col2:
        # 評論分數卡片
        sales_with_reviews_all = pd.merge(
            filtered_data[['order_id']],
            reviews[['order_id', 'review_score']],
            on='order_id'
        ).drop_duplicates(subset=['order_id'])

        avg_review = sales_with_reviews_all['review_score'].mean()

        # 建立星星顯示
        full_stars = int(avg_review)
        partial_star = avg_review - full_stars
        stars = "⭐" * full_stars
        if partial_star >= 0.5:
            stars += "⭐"

        st.metric(
            label="平均評論分數",
            value=f"{avg_review:.2f} {stars}",
            delta=None,
            delta_color="off"
        )


if __name__ == "__main__":
    main()
