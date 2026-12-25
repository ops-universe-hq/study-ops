import pandas as pd

def exchange_seats(seat):
    out=seat.copy()
    ids=seat.id.map(lambda x: x-1 if x%2==0 else min(x+1,len(seat)))
    out['id']=ids
    return out.sort_values('id')
