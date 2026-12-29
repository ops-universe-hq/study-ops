class Solution:
    def longestBeautifulSubstring(self,word):
        start=ans=0
        count=1
        for i in range(1,len(word)):
            if word[i]<word[i-1]:
                start=i
                count=1
            elif word[i]>word[i-1]: count+=1
            if count==5: ans=max(ans,i-start+1)
        return ans
