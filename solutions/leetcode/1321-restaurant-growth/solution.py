import pandas as pd

def restaurant_growth(customer):
    daily=customer.groupby('visited_on').amount.sum()
    sums=daily.rolling(7).sum().dropna().astype(int)
    out=sums.rename('amount').reset_index()
    out['average_amount']=(out.amount/7).round(2)
    return out
