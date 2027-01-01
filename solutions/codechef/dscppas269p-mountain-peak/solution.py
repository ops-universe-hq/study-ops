def next_higher_peak(heights):
    ans=[-1]*len(heights)
    stack=[]
    for i,h in enumerate(heights):
        while stack and heights[stack[-1]]<h:
            ans[stack.pop()]=h
        stack.append(i)
    return ans
