class Solution:
    def poorPigs(self, buckets, minutesToDie, minutesToTest):
        states = minutesToTest // minutesToDie + 1
        pigs, capacity = 0, 1
        while capacity < buckets:
            pigs += 1
            capacity *= states
        return pigs
