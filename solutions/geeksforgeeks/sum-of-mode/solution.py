import collections

class Solution:
    def sumOfModes(self, arr: list[int], k: int) -> int:
        freq = collections.defaultdict(int)
        count_map = collections.defaultdict(set)

        def add(val):
            f = freq[val]
            if f > 0:
                count_map[f].remove(val)
                if not count_map[f]:
                    del count_map[f]
            freq[val] += 1
            count_map[freq[val]].add(val)

        def remove(val):
            f = freq[val]
            count_map[f].remove(val)
            if not count_map[f]:
                del count_map[f]
            freq[val] -= 1
            if freq[val] > 0:
                count_map[freq[val]].add(val)
            else:
                del freq[val]

        def get_mode():
            max_freq = max(count_map.keys())
            return min(count_map[max_freq])

        for i in range(k):
            add(arr[i])

        total_sum = get_mode()

        for i in range(k, len(arr)):
            remove(arr[i - k])
            add(arr[i])
            total_sum += get_mode()

        return total_sum
