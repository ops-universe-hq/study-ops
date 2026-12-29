import pandas as pd

def find_churn_risk_customers(subscription_events):
    df = subscription_events.sort_values(['event_date','event_id']).copy()
    df['day'] = pd.to_datetime(df.event_date)
    df['down'] = df.event_type.eq('downgrade')
    g = df.groupby('user_id')
    out = g.agg(current_plan=('plan_name','last'),current_monthly_amount=('monthly_amount','last'),max_historical_amount=('monthly_amount','max'))
    out['days_as_subscriber'] = (g.day.max()-g.day.min()).dt.days
    keep = g.event_type.last().ne('cancel') & g.down.any() & (out.current_monthly_amount*2<out.max_historical_amount) & (out.days_as_subscriber>=60)
    return out[keep].reset_index().sort_values(['days_as_subscriber','user_id'],ascending=[False,True])
