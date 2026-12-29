import pandas as pd

def immediate_food_delivery(delivery):
    first=delivery.sort_values('order_date').drop_duplicates('customer_id')
    same=first.order_date.eq(first.customer_pref_delivery_date)
    return pd.DataFrame({'immediate_percentage':[round(100*same.mean(),2)]})
