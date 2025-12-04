import pandas as pd
import numpy as np

# task №0
def import_json(file = 'orders_simple.json'):
    df = pd.read_json('orders_simple.json')
    return df

# task №1
def change_types(df):
    df['order_date'] = df['order_date'].apply(pd.to_datetime)
    df['total_amount'] = df['total_amount'].str.replace('$', '')
    df['total_amount'] = df['total_amount'].apply(pd.to_numeric)
    
# task №2
def clear_from_tags(df):
    df['items_html'] = df['items_html'].str.replace('<b>|</b>|<br>|</br>', ' ', regex=True)
    
# task №3
def fill_emty_str(df):
    df['coupon_used'] = df['coupon_used'].replace(r'^\s*$', np.nan, regex=True)
    df['coupon_used'] = df['coupon_used'].fillna('no_coupon')
    
# task №4
def add_month_column(df):
    df['order_month'] = df['order_date'].dt.month

# task №5
def add_high_value_col(df):
    mean_amount = df.loc[:, 'total_amount'].mean()
    df['high_value_order'] = df['total_amount'] > mean_amount
    df.sort_values(by='total_amount', ascending=False, inplace=True)
    
# task №6
def add_avg_rating_per_country(df):
    df['country_avg_rating'] = df.groupby('country')['rating'].transform('mean')
    
# task №7
def filter_data(df):
    df = df.loc[(df['total_amount'] > 1000) & (df['rating'] > 4.5)]
    return df

# task №8
def add_delivery_status(df):
    df['delivery_status'] = 'on_time'
    df.loc[df['shipping_days'] > 7, 'delivery_status'] = 'delayed'
    
# task №9
def save_to_csv(df):
    df.to_csv('clean_orders_[ID_NUMBER].csv')
