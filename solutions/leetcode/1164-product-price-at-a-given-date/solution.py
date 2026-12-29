import pandas as pd

def price_at_given_date(products):
    out=products[['product_id']].drop_duplicates().copy()
    before=products[products.change_date<='2019-08-16']
    prices=before.sort_values('change_date').groupby('product_id').new_price.last()
    out['price']=out.product_id.map(prices).fillna(10).astype(int)
    return out
