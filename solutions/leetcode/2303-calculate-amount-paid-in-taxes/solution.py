class Solution:
    def calculateTax(self, brackets: list[list[int]], income: int) -> float:
        total_tax = 0.0
        prev_upper = 0
        for upper, percent in brackets:
            taxable = min(income, upper) - prev_upper
            if taxable <= 0:
                break
            total_tax += taxable * percent / 100.0
            prev_upper = upper
        return total_tax
