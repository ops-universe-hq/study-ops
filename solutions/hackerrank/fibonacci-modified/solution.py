import sys
if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
a,b,n=map(int,input().split())
for _ in range(n-2): a,b=b,a+b*b
print(b)
