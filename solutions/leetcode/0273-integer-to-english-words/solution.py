class Solution:
    def numberToWords(self, num: int) -> str:
        if num==0: return "Zero"
        one=["","One","Two","Three","Four","Five","Six","Seven","Eight","Nine"]
        teen=["Ten","Eleven","Twelve","Thirteen","Fourteen","Fifteen","Sixteen","Seventeen","Eighteen","Nineteen"]
        ten=["","","Twenty","Thirty","Forty","Fifty","Sixty","Seventy","Eighty","Ninety"]
        def chunk(n):
            out=[]
            if n>=100: out += [one[n//100],"Hundred"]; n%=100
            if n>=20: out.append(ten[n//10]); n%=10
            elif n>=10: out.append(teen[n-10]); n=0
            if n: out.append(one[n])
            return " ".join(out)
        units=["","Thousand","Million","Billion"]; parts=[]; i=0
        while num:
            n=num%1000
            if n: parts.append(chunk(n)+(" "+units[i] if units[i] else ""))
            num//=1000; i+=1
        return " ".join(reversed(parts))
