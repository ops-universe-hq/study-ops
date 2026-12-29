import pandas as pd

def find_invalid_ips(logs: pd.DataFrame) -> pd.DataFrame:
    def invalid(ip):
        parts = ip.split('.')
        if len(parts)!=4:
            return True
        for p in parts:
            if not p.isdigit() or len(p)>3 or int(p)>255 or str(int(p))!=p:
                return True
        return False
    bad = logs.loc[logs.ip.map(invalid)]
    counts = bad.groupby('ip').size().reset_index(name='invalid_count')
    return counts.sort_values(['invalid_count','ip'],ascending=False)
