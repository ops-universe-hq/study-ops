class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        def minutes(s):return int(s[:2])*60+int(s[3:])
        diff=minutes(correct)-minutes(current);ans=0
        for step in (60,15,5,1):ans+=diff//step;diff%=step
        return ans
