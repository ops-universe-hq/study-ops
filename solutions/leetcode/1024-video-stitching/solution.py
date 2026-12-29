class Solution:
    def videoStitching(self,clips,time):
        clips.sort()
        i=ans=end=0
        while end<time:
            best=end
            while i<len(clips) and clips[i][0]<=end:
                best=max(best,clips[i][1])
                i+=1
            if best==end: return -1
            ans+=1
            end=best
        return ans
