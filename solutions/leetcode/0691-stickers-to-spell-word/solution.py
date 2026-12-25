from collections import Counter
from functools import lru_cache

class Solution:
    def minStickers(self, stickers: list[str], target: str) -> int:
        target_counts = Counter(target)
        valid_stickers = []
        for s in stickers:
            sc = Counter(s)
            # Filter stickers that don't contain any character in target
            if any(c in target_counts for c in sc):
                valid_stickers.append(sc)

        # Optimization: remove stickers that are strictly dominated by another
        # (Though constraints are small, so maybe not strictly necessary, but helpful)

        @lru_cache(None)
        def dp(mask: tuple) -> int:
            if mask == (0,) * len(target_counts):
                return 0

            target_list = list(target_counts.keys())

            # Find the first character we still need
            # To optimize, we can pick the character that requires the most stickers,
            # or just pick the first non-zero.
            idx = 0
            while idx < len(mask) and mask[idx] == 0:
                idx += 1
            if idx == len(mask):
                return 0

            char_needed = target_list[idx]

            res = float('inf')
            for sticker in valid_stickers:
                if char_needed not in sticker:
                    continue

                # Apply sticker
                new_mask_list = list(mask)
                for i, c in enumerate(target_list):
                    if sticker[c] > 0:
                        new_mask_list[i] = max(0, new_mask_list[i] - sticker[c])

                new_mask = tuple(new_mask_list)
                if new_mask != mask:
                    ans = dp(new_mask)
                    if ans != -1:
                        res = min(res, 1 + ans)

            return res if res != float('inf') else -1

        initial_mask = tuple(target_counts[c] for c in target_counts.keys())
        return dp(initial_mask)
