import pandas as pd
def find_zombie_sessions(app_events):
    e=app_events.event_type
    a=app_events.assign(scroll_count=e=='scroll',clicks=e=='click',purchases=e=='purchase')
    g=a.groupby(['session_id','user_id'])
    b=g[['scroll_count','clicks','purchases']].sum()
    b['session_duration_minutes']=(g.event_timestamp.max()-g.event_timestamp.min()).dt.total_seconds()//60
    ok=(b.session_duration_minutes>30)&(b.scroll_count>=5)&(5*b.clicks<b.scroll_count)&(b.purchases==0)
    result=b.loc[ok,['session_duration_minutes','scroll_count']].reset_index()
    return result.sort_values(['scroll_count','session_id'],ascending=[False,True])
