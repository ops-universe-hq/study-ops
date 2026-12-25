class Solution:
    def largestInteger(self, num: int) -> int:
        s=list(str(num));odd=sorted((int(x) for x in s if int(x)%2),reverse=True);even=sorted((int(x) for x in s if int(x)%2==0),reverse=True);i=j=0;out=[]
        for x in s:
            if int(x)%2:out.append(str(odd[i]));i+=1
            else:out.append(str(even[j]));j+=1
        return int(''.join(out))
