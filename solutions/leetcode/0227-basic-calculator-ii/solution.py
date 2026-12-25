class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        current_number = 0
        operation = '+'
        n = len(s)

        for i in range(n):
            char = s[i]
            if char.isdigit():
                current_number = current_number * 10 + int(char)

            if (not char.isdigit() and not char.isspace()) or i == n - 1:
                if operation == '+':
                    stack.append(current_number)
                elif operation == '-':
                    stack.append(-current_number)
                elif operation == '*':
                    stack.append(stack.pop() * current_number)
                elif operation == '/':
                    top = stack.pop()
                    if top < 0:
                        stack.append(-(-top // current_number))
                    else:
                        stack.append(top // current_number)

                operation = char
                current_number = 0

        return sum(stack)
