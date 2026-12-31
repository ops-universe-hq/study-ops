class Solution:
    def validCorner(self, mat):
        seen = []
        for row in mat:
            bits = int(''.join(map(str,row)),2)
            if any((bits&x).bit_count()>=2 for x in seen):
                return True
            seen.append(bits)
        return False
