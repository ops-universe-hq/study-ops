class Solution:
    def logicalOperation(self, A, B, C, D, E, F):
        # Each input is 0 or 1: (not A and B) or (C and D) or (E and not F)
        return (~A & B) | (C & D) | (E & ~F)
