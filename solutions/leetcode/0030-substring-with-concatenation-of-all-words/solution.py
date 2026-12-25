from collections import Counter
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not words:return []
        w=len(words[0]);need=Counter(words);ans=[]
        for off in range(w):
            left=off;seen=Counter();count=0
            for right in range(off,len(s)-w+1,w):
                x=s[right:right+w]
                if x in need:
                    seen[x]+=1;count+=1
                    while seen[x]>need[x]:
                        y=s[left:left+w];seen[y]-=1;count-=1;left+=w
                    if count==len(words):ans.append(left)
                else:seen.clear();count=0;left=right+w
        return ans
