import pandas as pd

def find_product_recommendation_pairs(product_purchases, product_info):
    p = product_purchases[['user_id','product_id']]
    pairs = p.merge(p,on='user_id')
    pairs = pairs[pairs.product_id_x < pairs.product_id_y]
    counts = pairs.groupby(['product_id_x','product_id_y']).size().reset_index(name='customer_count')
    counts.columns = ['product1_id','product2_id','customer_count']
    counts = counts[counts.customer_count>=3].copy()
    categories = product_info.set_index('product_id').category
    counts.insert(2,'product1_category',counts.product1_id.map(categories))
    counts.insert(3,'product2_category',counts.product2_id.map(categories))
    return counts.sort_values(['customer_count','product1_id','product2_id'],ascending=[False,True,True])
