class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last_occurrence = {char: i for i, char in enumerate(s)}
        stack = []
        visited = set()

        for i, char in enumerate(s):
            if char in visited:
                continue

            while stack and stack[-1] > char and last_occurrence[stack[-1]] > i:
                visited.remove(stack.pop())

            stack.append(char)
            visited.add(char)

        return "".join(stack)
