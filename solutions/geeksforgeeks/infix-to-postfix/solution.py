class Solution:
    def infixToPostfix(self, s: str) -> str:
        precedence = {'^': 3, '*': 2, '/': 2, '+': 1, '-': 1}
        right_associative = {'^'}

        stack = []
        output = []

        for char in s:
            if char.isalnum():
                output.append(char)
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                stack.pop() # Remove '('
            else: # Operator
                while (stack and stack[-1] != '(' and
                       (precedence.get(stack[-1], 0) > precedence.get(char, 0) or
                        (precedence.get(stack[-1], 0) == precedence.get(char, 0) and char not in right_associative))):
                    output.append(stack.pop())
                stack.append(char)

        while stack:
            output.append(stack.pop())

        return "".join(output)
