class Solution:
    def validParenthesis(self, s):
        def isValid(string):
            count = 0
            for char in string:
                if char == '(':
                    count += 1
                elif char == ')':
                    count -= 1
                    if count < 0:
                        return False
            return count == 0

        visited = set()
        queue = [s]
        next_level = {s}

        while queue:
            level = next_level
            next_level = set()
            valid_results = []

            for item in level:
                if isValid(item):
                    valid_results.append(item)

            if valid_results:
                return sorted(list(set(valid_results)))

            for item in level:
                for i in range(len(item)):
                    if item[i] in ('(', ')'):
                        next_item = item[:i] + item[i+1:]
                        if next_item not in visited:
                            visited.add(next_item)
                            next_level.add(next_item)

        return [""]
