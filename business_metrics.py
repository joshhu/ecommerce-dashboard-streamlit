"""
業務指標計算模組

此模組提供計算各種電商業務指標的函式。
"""

import pandas as pd
from typing import Optional


def calculate_total_revenue(sales_data: pd.DataFrame) -> float:
    """
    計算總營收

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料，必須包含 'price' 欄位

    Returns
    -------
    float
        總營收金額
    """
    return sales_data['price'].sum()


def calculate_revenue_growth(current_revenue: float, previous_revenue: float) -> float:
    """
    計算營收成長率

    Parameters
    ----------
    current_revenue : float
        當期營收
    previous_revenue : float
        前期營收

    Returns
    -------
    float
        營收成長率（小數形式，例如 0.05 代表 5%）
    """
    if previous_revenue == 0:
        return 0.0
    return (current_revenue - previous_revenue) / previous_revenue


def calculate_monthly_revenue(sales_data: pd.DataFrame) -> pd.DataFrame:
    """
    計算每月營收

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料，必須包含 'month' 和 'price' 欄位

    Returns
    -------
    pd.DataFrame
        包含每月營收的 DataFrame
    """
    return sales_data.groupby('month')['price'].sum().reset_index()


def calculate_monthly_growth(sales_data: pd.DataFrame) -> pd.Series:
    """
    計算月增率

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料，必須包含 'month' 和 'price' 欄位

    Returns
    -------
    pd.Series
        每月的月增率
    """
    monthly_revenue = sales_data.groupby('month')['price'].sum()
    return monthly_revenue.pct_change()


def calculate_average_order_value(sales_data: pd.DataFrame) -> float:
    """
    計算平均訂單價值 (Average Order Value, AOV)

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料，必須包含 'order_id' 和 'price' 欄位

    Returns
    -------
    float
        平均訂單價值
    """
    return sales_data.groupby('order_id')['price'].sum().mean()


def calculate_total_orders(sales_data: pd.DataFrame) -> int:
    """
    計算總訂單數

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料，必須包含 'order_id' 欄位

    Returns
    -------
    int
        總訂單數
    """
    return sales_data['order_id'].nunique()


def calculate_revenue_by_category(sales_categories: pd.DataFrame) -> pd.DataFrame:
    """
    計算各產品類別的營收

    Parameters
    ----------
    sales_categories : pd.DataFrame
        包含產品類別的銷售資料，必須包含 'product_category_name' 和 'price' 欄位

    Returns
    -------
    pd.DataFrame
        各產品類別的營收，依營收降序排列
    """
    return (
        sales_categories
        .groupby('product_category_name')['price']
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )


def calculate_revenue_by_state(sales_states: pd.DataFrame) -> pd.DataFrame:
    """
    計算各州的營收

    Parameters
    ----------
    sales_states : pd.DataFrame
        包含州別的銷售資料，必須包含 'customer_state' 和 'price' 欄位

    Returns
    -------
    pd.DataFrame
        各州的營收，依營收降序排列
    """
    return (
        sales_states
        .groupby('customer_state')['price']
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )


def calculate_average_review_score(review_data: pd.DataFrame) -> float:
    """
    計算平均評論分數

    Parameters
    ----------
    review_data : pd.DataFrame
        評論資料，必須包含 'review_score' 欄位

    Returns
    -------
    float
        平均評論分數
    """
    return review_data['review_score'].mean()


def calculate_review_score_distribution(review_data: pd.DataFrame) -> pd.Series:
    """
    計算評論分數分布

    Parameters
    ----------
    review_data : pd.DataFrame
        評論資料，必須包含 'review_score' 欄位

    Returns
    -------
    pd.Series
        評論分數的分布比例
    """
    return review_data['review_score'].value_counts(normalize=True).sort_index()


def calculate_average_delivery_time(sales_data: pd.DataFrame) -> float:
    """
    計算平均配送時間

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料，必須包含 'delivery_speed' 欄位

    Returns
    -------
    float
        平均配送天數
    """
    return sales_data['delivery_speed'].mean()


def calculate_review_by_delivery_time(review_speed_data: pd.DataFrame) -> pd.DataFrame:
    """
    計算不同配送時間的平均評論分數

    Parameters
    ----------
    review_speed_data : pd.DataFrame
        包含配送時間與評論的資料，必須包含 'delivery_time' 和 'review_score' 欄位

    Returns
    -------
    pd.DataFrame
        不同配送時間的平均評論分數
    """
    return (
        review_speed_data
        .groupby('delivery_time')['review_score']
        .mean()
        .reset_index()
    )


def calculate_order_status_distribution(orders: pd.DataFrame, year: Optional[int] = None) -> pd.Series:
    """
    計算訂單狀態分布

    Parameters
    ----------
    orders : pd.DataFrame
        訂單資料，必須包含 'order_status' 欄位
    year : int, optional
        篩選的年份

    Returns
    -------
    pd.Series
        訂單狀態的分布比例
    """
    filtered_orders = orders.copy()

    if year is not None:
        filtered_orders['year'] = pd.to_datetime(filtered_orders['order_purchase_timestamp']).dt.year
        filtered_orders = filtered_orders[filtered_orders['year'] == year]

    return filtered_orders['order_status'].value_counts(normalize=True)


def generate_revenue_summary(
    current_sales: pd.DataFrame,
    previous_sales: pd.DataFrame,
    date_label: str = "2023"
) -> dict:
    """
    產生營收摘要報告

    Parameters
    ----------
    current_sales : pd.DataFrame
        當期銷售資料
    previous_sales : pd.DataFrame
        前期銷售資料
    date_label : str, optional
        期間標籤，預設為 "2023"

    Returns
    -------
    dict
        包含各種營收指標的字典
    """
    current_revenue = calculate_total_revenue(current_sales)
    previous_revenue = calculate_total_revenue(previous_sales)
    revenue_growth = calculate_revenue_growth(current_revenue, previous_revenue)

    current_aov = calculate_average_order_value(current_sales)
    previous_aov = calculate_average_order_value(previous_sales)
    aov_growth = calculate_revenue_growth(current_aov, previous_aov)

    current_orders = calculate_total_orders(current_sales)
    previous_orders = calculate_total_orders(previous_sales)
    order_growth = calculate_revenue_growth(current_orders, previous_orders)

    monthly_growth = calculate_monthly_growth(current_sales)

    return {
        'period': date_label,
        'total_revenue': current_revenue,
        'revenue_growth': revenue_growth,
        'average_order_value': current_aov,
        'aov_growth': aov_growth,
        'total_orders': current_orders,
        'order_growth': order_growth,
        'avg_monthly_growth': monthly_growth.mean()
    }
