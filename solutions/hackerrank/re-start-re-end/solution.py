import re
s=input()
p=input()
hits=[(m.start(),m.start()+len(p)-1) for m in re.finditer('(?='+re.escape(p)+')',s)]
for pair in hits or [(-1,-1)]: print(pair)
