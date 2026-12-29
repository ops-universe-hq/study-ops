from itertools import groupby
print(*[(len(list(g)),int(key)) for key,g in groupby(input())])
