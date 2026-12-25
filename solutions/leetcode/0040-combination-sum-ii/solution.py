class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []
        path = []

        def search(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path.copy())
                return
            for index in range(start, len(candidates)):
                value = candidates[index]
                if index > start and value == candidates[index - 1]:
                    continue
                if value > remaining:
                    break
                path.append(value)
                search(index + 1, remaining - value)
                path.pop()

        search(0, target)
        return result
