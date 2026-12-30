class Solution:
    def countGroups(self, position, speed, distance):
        groups = 1
        slowest = speed[-1]
        for i in range(len(speed)-2,-1,-1):
            if position[i+1]-position[i] <= distance:
                continue
            if speed[i] <= slowest:
                groups += 1
                slowest = speed[i]
        return groups
