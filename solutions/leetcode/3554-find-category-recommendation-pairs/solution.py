import pandas as pd
def find_category_recommendation_pairs(product_purchases, product_info):
    a = product_purchases.merge(product_info,on='product_id')[['user_id','category']].drop_duplicates()
    b = a.merge(a,on='user_id',suffixes=('1','2'))
    keys = ['category1','category2']
    c = b[b.category1 < b.category2].groupby(keys).size().reset_index(name='customer_count')
    return c[c.customer_count>=3].sort_values(['customer_count']+keys,ascending=[False,True,True])
