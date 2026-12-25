class Solution:
    def asteroidCollision(self,asteroids):
        stack=[]
        for x in asteroids:
            while stack and stack[-1]>0>x:
                if stack[-1]<-x:
                    stack.pop()
                    continue
                if stack[-1]==-x: stack.pop()
                break
            else: stack.append(x)
        return stack
