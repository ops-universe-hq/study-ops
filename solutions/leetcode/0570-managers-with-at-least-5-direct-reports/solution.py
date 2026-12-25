import pandas as pd

def find_managers(employee):
    counts=employee.managerId.value_counts()
    return employee.loc[employee.id.isin(counts[counts>=5].index),['name']]
