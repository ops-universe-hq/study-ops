class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        count = [students.count(0), students.count(1)]
        for s in sandwiches:
            if count[s] == 0:
                return count[1-s]
            count[s] -= 1
        return 0
