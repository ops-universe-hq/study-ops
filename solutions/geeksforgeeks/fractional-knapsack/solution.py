class Solution:
    def fractionalKnapsack(self, val: list[int], wt: list[int], capacity: int) -> float:
        items = []
        for i in range(len(val)):
            items.append((val[i] / wt[i], val[i], wt[i]))

        items.sort(key=lambda x: x[0], reverse=True)

        total_value = 0.0
        current_capacity = capacity

        for item in items:
            ratio, v, w = item
            if current_capacity >= w:
                current_capacity -= w
                total_value += v
            else:
                total_value += ratio * current_capacity
                break

        return round(total_value, 6)
