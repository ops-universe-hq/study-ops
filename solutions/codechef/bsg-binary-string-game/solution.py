def solve(s):
    zeros=[i for i,x in enumerate(s) if x=='0']
    ones=[i for i,x in enumerate(s) if x=='1']
    n=len(s)
    def ok(k):
        m=2*k
        if zeros[k-1]>=ones[-k]:return False
        R=[n-2-zeros[m-1-i]-len(zeros)+m-3*i for i in range(k)]
        bound=k
        for i,x in enumerate(R):
            if x<0:
                bound=i
                break
        size=1<<k.bit_length()
        tree=[m]*(2*size)
        tree[size:size+k]=R
        for j in range(size-1,0,-1):
            tree[j]=min(tree[2*j],tree[2*j+1])
        b=k
        for a in range(k+1):
            while b and zeros[m-b]<ones[-m+a]:
                b-=1
            if b<=bound and a+b<=k and zeros[m-1-b]<ones[-m+a]:return True
            x=ones[-m+a]-len(ones)+m-3*a-1
            if x<0:return False
            if x>=bound or tree[1]>a:continue
            j=size+x
            while True:
                while j%2==0:j//=2
                if tree[j]<=a:
                    while j<size:
                        j*=2
                        if tree[j]>a:j+=1
                    bound=min(bound,j-size)
                    break
                j+=1
                if j&(j-1)==0:break
        return False
    lo=0
    hi=min(len(zeros),len(ones))//2+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if ok(mid):lo=mid
        else:hi=mid
    return lo
import sys
for _ in range(int(sys.stdin.readline())):
    print(solve(sys.stdin.readline().strip()))
