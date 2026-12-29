from datetime import datetime
fmt = '%a %d %b %Y %H:%M:%S %z'
for _ in range(int(input())):
    a = datetime.strptime(input(),fmt)
    b = datetime.strptime(input(),fmt)
    print(abs(int((a-b).total_seconds())))
