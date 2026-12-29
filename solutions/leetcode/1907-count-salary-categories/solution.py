import pandas as pd
def count_salary_categories(accounts):
    s=accounts.income
    names=['Low Salary','Average Salary','High Salary']
    counts=[(s<20000).sum(),s.between(20000,50000).sum(),(s>50000).sum()]
    return pd.DataFrame({'category':names,'accounts_count':counts})
