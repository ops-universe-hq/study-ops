class Solution:
    def decodedString(self, s):
        stack = []
        current_string = ""
        current_k = 0

        for char in s:
            if char.isdigit():
                current_k = current_k * 10 + int(char)
            elif char == '[':
                stack.append(current_string)
                stack.append(current_k)
                current_string = ""
                current_k = 0
            elif char == ']':
                k = stack.pop()
                prev_string = stack.pop()
                current_string = prev_string + current_string * k
            else:
                current_string += char

        return current_string
