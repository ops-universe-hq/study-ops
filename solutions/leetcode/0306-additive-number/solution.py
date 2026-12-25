class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)
        if n < 3:
            return False

        for i in range(1, n - 1):
            if num[0] == '0' and i > 1:
                break
            for j in range(i + 1, n):
                if num[i] == '0' and j > i + 1:
                    break

                n1 = int(num[:i])
                n2 = int(num[i:j])

                if self.isValid(n1, n2, j, num):
                    return True
        return False

    def isValid(self, n1: int, n2: int, k: int, num: str) -> bool:
        while k < len(num):
            n3 = n1 + n2
            s3 = str(n3)
            if not num.startswith(s3, k):
                return False
            k += len(s3)
            n1, n2 = n2, n3
        return True
