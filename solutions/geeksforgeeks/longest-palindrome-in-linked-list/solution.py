class Solution:
    def maxPalindrome(self, head):
        a = [None]
        while head:
            a.extend((head.data,None))
            head = head.next
        radius = [0]*len(a)
        center = right = 0
        for i in range(len(a)):
            r = min(right-i,radius[2*center-i]) if i<right else 0
            while i>r and i+r+1<len(a) and a[i-r-1]==a[i+r+1]:
                r += 1
            radius[i] = r
            if i+r>right:
                center,right = i,i+r
        return max(radius)
