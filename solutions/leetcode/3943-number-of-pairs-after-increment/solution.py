from collections import Counter

class Solution:
    def numberOfPairs(self, nums1: list[int], nums2: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums2)
        block_size = 250
        num_blocks = (n + block_size - 1) // block_size

        blocks = [Counter() for _ in range(num_blocks)]
        lazy = [0] * num_blocks

        for i, val in enumerate(nums2):
            blocks[i // block_size][val] += 1

        def update(l, r, val):
            b_left = l // block_size
            b_right = r // block_size

            if b_left == b_right:
                b = b_left
                for i in range(l, r + 1):
                    old_val = nums2[i]
                    blocks[b][old_val] -= 1
                    if blocks[b][old_val] == 0:
                        del blocks[b][old_val]
                    new_val = old_val + val
                    nums2[i] = new_val
                    blocks[b][new_val] += 1
            else:
                b = b_left
                end_idx = (b + 1) * block_size
                for i in range(l, end_idx):
                    old_val = nums2[i]
                    blocks[b][old_val] -= 1
                    if blocks[b][old_val] == 0:
                        del blocks[b][old_val]
                    new_val = old_val + val
                    nums2[i] = new_val
                    blocks[b][new_val] += 1

                for b in range(b_left + 1, b_right):
                    lazy[b] += val

                b = b_right
                start_idx = b * block_size
                for i in range(start_idx, r + 1):
                    old_val = nums2[i]
                    blocks[b][old_val] -= 1
                    if blocks[b][old_val] == 0:
                        del blocks[b][old_val]
                    new_val = old_val + val
                    nums2[i] = new_val
                    blocks[b][new_val] += 1

        counts1 = Counter(nums1)
        ans = []

        for q in queries:
            if q[0] == 1:
                _, x, y, val = q
                update(x, y, val)
            else:
                _, tot = q
                total_pairs = 0
                for v1, c1 in counts1.items():
                    target = tot - v1
                    if target <= 0:
                        continue
                    cnt2 = 0
                    for b_idx in range(num_blocks):
                        req = target - lazy[b_idx]
                        if req in blocks[b_idx]:
                            cnt2 += blocks[b_idx][req]
                    total_pairs += c1 * cnt2
                ans.append(total_pairs)

        return ans
