import pandas as pd
def find_study_spiral_pattern(students,study_sessions):
    rows=[]
    for uid,g in study_sessions.sort_values(['session_date','session_id']).groupby('student_id'):
        a=g.subject.tolist()
        k=len(set(a))
        if k<3 or len(a)<2*k: continue
        if g.session_date.diff().dt.days.max()>2: continue
        if a[k:]!=a[:-k]: continue
        rows.append((uid,k,g.hours_studied.sum()))
    cols=['student_id','cycle_length','total_study_hours']
    res=students.merge(pd.DataFrame(rows,columns=cols),on='student_id')
    return res.sort_values(cols[1:],ascending=False)
