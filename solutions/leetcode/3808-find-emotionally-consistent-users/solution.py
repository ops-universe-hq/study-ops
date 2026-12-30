import pandas as pd

def find_emotionally_consistent_users(reactions):
    df = reactions.groupby(['user_id','reaction']).size().reset_index(name='n')
    total = df.groupby('user_id').n.transform('sum')
    df['reaction_ratio'] = ((200*df.n+total)//(2*total))/100
    result = df[(total>=5)&(5*df.n>=3*total)].rename(columns={'reaction':'dominant_reaction'})
    return result.drop(columns='n').sort_values(['reaction_ratio','user_id'],ascending=[False,True])
