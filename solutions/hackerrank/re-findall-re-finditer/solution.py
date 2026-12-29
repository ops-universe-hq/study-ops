import re
c='[bcdfghjklmnpqrstvwxyz]'
hits=re.findall('(?<='+c+')[aeiou]{2,}(?='+c+')',input(),re.I)
print('\n'.join(hits) or -1)
