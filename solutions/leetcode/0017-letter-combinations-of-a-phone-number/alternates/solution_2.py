class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:return []
        m=['','','abc','def','ghi','jkl','mno','pqrs','tuv','wxyz'];out=['']
        for d in digits:out=[p+c for p in out for c in m[int(d)]]
        return out
