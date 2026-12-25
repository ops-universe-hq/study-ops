import pandas as pd

def gameplay_analysis(activity):
    first=activity.groupby('player_id').event_date.transform('min')
    back=activity.event_date.eq(first+pd.Timedelta(days=1))
    f=activity.loc[back,'player_id'].nunique()/activity.player_id.nunique()
    return pd.DataFrame({'fraction':[round(f,2)]})
