from collections import OrderedDict
totals = OrderedDict()
for _ in range(int(input())):
    name,price = input().rsplit(None,1)
    totals[name] = totals.get(name,0)+int(price)
for name,price in totals.items():
    print(name,price)
