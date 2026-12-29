import pandas as pd

def sum_daily_odd_even(transactions):
    amount = transactions['amount']
    odd = amount.mod(2).eq(1)
    daily = transactions.assign(odd_sum=amount.where(odd,0), even_sum=amount.where(~odd,0))
    return daily.groupby('transaction_date',as_index=False,sort=True)[['odd_sum','even_sum']].sum()
