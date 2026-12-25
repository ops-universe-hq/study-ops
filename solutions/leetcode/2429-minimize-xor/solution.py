class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        target_set_bits = bin(num2).count('1')
        x = 0

        # First, try to match the set bits of num1 from most significant to least significant
        for i in range(30, -1, -1):
            if target_set_bits > 0 and (num1 & (1 << i)):
                x |= (1 << i)
                target_set_bits -= 1

        # If we still need more set bits, add them at the lowest available positions (from LSB to MSB)
        for i in range(31):
            if target_set_bits > 0 and not (x & (1 << i)):
                x |= (1 << i)
                target_set_bits -= 1

        return x
