class Solution:
    def finalPositionOfSnake(self, n: int, commands: list[str]) -> int:
        pos=0
        for c in commands:
            pos+= {'UP':-n,'DOWN':n,'LEFT':-1,'RIGHT':1}[c]
        return pos
