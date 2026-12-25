import pandas as pd

def most_friends(request_accepted):
    t=request_accepted
    s=pd.concat([t.requester_id,t.accepter_id]).value_counts()
    return pd.DataFrame({'id':[s.idxmax()],'num':[s.max()]})
