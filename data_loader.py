"""
資料載入與處理模組

此模組提供載入、處理和清理電商資料的函式。
"""

import pandas as pd
from typing import Tuple, Optional


def load_datasets(data_path: str = 'ecommerce_data') -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    載入所有電商資料集

    Parameters
    ----------
    data_path : str, optional
        資料目錄路徑，預設為 'ecommerce_data'

    Returns
    -------
    tuple
        包含 (orders, order_items, products, customers, reviews) 的 DataFrame tuple
    """
    orders = pd.read_csv(f'{data_path}/orders_dataset.csv')
    order_items = pd.read_csv(f'{data_path}/order_items_dataset.csv')
    products = pd.read_csv(f'{data_path}/products_dataset.csv')
    customers = pd.read_csv(f'{data_path}/customers_dataset.csv')
    reviews = pd.read_csv(f'{data_path}/order_reviews_dataset.csv')

    return orders, order_items, products, customers, reviews


def prepare_sales_data(orders: pd.DataFrame, order_items: pd.DataFrame) -> pd.DataFrame:
    """
    合併訂單與訂單項目資料，並建立基礎銷售資料

    Parameters
    ----------
    orders : pd.DataFrame
        訂單資料
    order_items : pd.DataFrame
        訂單項目資料

    Returns
    -------
    pd.DataFrame
        合併後的銷售資料
    """
    sales_data = pd.merge(
        left=order_items[['order_id', 'order_item_id', 'product_id', 'price']],
        right=orders[['order_id', 'order_status', 'order_purchase_timestamp', 'order_delivered_customer_date']],
        on='order_id'
    )

    return sales_data


def filter_delivered_orders(sales_data: pd.DataFrame) -> pd.DataFrame:
    """
    篩選已交付的訂單並加入時間欄位

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料

    Returns
    -------
    pd.DataFrame
        已交付的訂單資料，包含 month, year, delivery_speed 欄位
    """
    # 篩選已交付的訂單
    sales_delivered = sales_data[sales_data['order_status'] == 'delivered'].copy()

    # 轉換時間戳記為 datetime
    sales_delivered['order_purchase_timestamp'] = pd.to_datetime(sales_delivered['order_purchase_timestamp'])
    sales_delivered['order_delivered_customer_date'] = pd.to_datetime(sales_delivered['order_delivered_customer_date'])

    # 加入月份與年份欄位
    sales_delivered['month'] = sales_delivered['order_purchase_timestamp'].dt.month
    sales_delivered['year'] = sales_delivered['order_purchase_timestamp'].dt.year

    # 計算配送速度（天數）
    sales_delivered['delivery_speed'] = (
        sales_delivered['order_delivered_customer_date'] -
        sales_delivered['order_purchase_timestamp']
    ).dt.days

    return sales_delivered


def filter_by_date_range(
    sales_data: pd.DataFrame,
    year: Optional[int] = None,
    month: Optional[int] = None
) -> pd.DataFrame:
    """
    根據年份和月份篩選銷售資料

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料
    year : int, optional
        篩選的年份
    month : int, optional
        篩選的月份

    Returns
    -------
    pd.DataFrame
        篩選後的銷售資料
    """
    filtered_data = sales_data.copy()

    if year is not None:
        filtered_data = filtered_data[filtered_data['year'] == year]

    if month is not None:
        filtered_data = filtered_data[filtered_data['month'] == month]

    return filtered_data


def merge_with_products(sales_data: pd.DataFrame, products: pd.DataFrame) -> pd.DataFrame:
    """
    將銷售資料與產品資料合併

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料
    products : pd.DataFrame
        產品資料

    Returns
    -------
    pd.DataFrame
        包含產品類別的銷售資料
    """
    return pd.merge(
        left=products[['product_id', 'product_category_name']],
        right=sales_data[['product_id', 'price']],
        on='product_id'
    )


def merge_with_customers(sales_data: pd.DataFrame, orders: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
    """
    將銷售資料與客戶資料合併

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料
    orders : pd.DataFrame
        訂單資料
    customers : pd.DataFrame
        客戶資料

    Returns
    -------
    pd.DataFrame
        包含客戶地理資訊的銷售資料
    """
    # 先與訂單合併以取得 customer_id
    sales_with_customers = pd.merge(
        left=sales_data[['order_id', 'price']],
        right=orders[['order_id', 'customer_id']],
        on='order_id'
    )

    # 再與客戶資料合併以取得州別
    sales_with_customers = pd.merge(
        left=sales_with_customers,
        right=customers[['customer_id', 'customer_state']],
        on='customer_id'
    )

    return sales_with_customers


def merge_with_reviews(sales_data: pd.DataFrame, reviews: pd.DataFrame) -> pd.DataFrame:
    """
    將銷售資料與評論資料合併

    Parameters
    ----------
    sales_data : pd.DataFrame
        銷售資料
    reviews : pd.DataFrame
        評論資料

    Returns
    -------
    pd.DataFrame
        包含評論分數的銷售資料
    """
    return pd.merge(
        left=sales_data,
        right=reviews[['order_id', 'review_score']],
        on='order_id'
    )


def categorize_delivery_speed(days: int) -> str:
    """
    將配送天數分類為配送速度類別

    Parameters
    ----------
    days : int
        配送天數

    Returns
    -------
    str
        配送速度類別：'1-3 days', '4-7 days', 或 '8+ days'
    """
    if days <= 3:
        return '1-3 days'
    if days <= 7:
        return '4-7 days'
    return '8+ days'
