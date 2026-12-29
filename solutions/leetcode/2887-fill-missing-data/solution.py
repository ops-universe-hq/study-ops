import pandas as pd

def fillMissingValues(products):
    return products.fillna({"quantity": 0})
