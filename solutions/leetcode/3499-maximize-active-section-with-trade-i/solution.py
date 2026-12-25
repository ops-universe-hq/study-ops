class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        n = len(s)
        t = '1' + s + '1'

        # Parse t into alternating blocks of '1's and '0's
        blocks = []
        i = 0
        while i < len(t):
            char = t[i]
            j = i
            while j < len(t) and t[j] == char:
                j += 1
            blocks.append((char, j - i))
            i = j

        # blocks start with '1' and alternate '1', '0', '1', '0'...
        # Extract '1' blocks and '0' blocks
        ones = []
        zeros = []
        for idx, (char, length) in enumerate(blocks):
            if char == '1':
                ones.append(length)
            else:
                zeros.append(length)

        total_ones = sum(ones) - 2 # subtract the augmented ones

        # A trade consists of:
        # 1. Removing a '1' block that is surrounded by '0's (meaning it's not the first or last in `ones`)
        # 2. Adding a '0' block that is surrounded by '1's (meaning it's not the first or last in `zeros`)

        # Wait, the problem says:
        # "Convert a contiguous block of '1's that is surrounded by '0's to all '0's.
        # Afterward, convert a contiguous block of '0's that is surrounded by '1's to all '1's."
        # The '1' block being removed must be strictly internal (i.e., not the first or last in `t`, which are the augmented ones).
        # Similarly, the '0' block being added must be strictly internal (surrounded by '1's).

        # If we remove a '1' block of size L1 (which loses L1 ones), and add a '0' block of size L2 (which gains L2 ones),
        # the net change in active sections is L2 - L1.
        # But wait, we can choose *any* valid '1' block and *any* valid '0' block?
        # Actually, can we choose *any* valid '1' block and *any* valid '0' block independently?
        # Let's check the wording: "You can perform at most one trade...".
        # A trade is a pair: (one '1' block surrounded by '0's, one '0' block surrounded by '1's).
        # Wait, the problem says "at most one trade". So we can pick *any* internal '1' block and *any* internal '0' block.
        # Wait, are they constrained to be adjacent or anything?
        # Example 4: s = "01010", t = "1010101".
        # blocks: '1':1, '0':1, '1':1, '0':1, '1':1, '0':1, '1':1 -> wait.
        # s = "01010" -> t = "1" + "01010" + "1" = "1010101"
        # blocks: ('1', 1), ('0', 1), ('1', 1), ('0', 1), ('1', 1), ('0', 1), ('1', 1)
        # ones: [1, 1, 1, 1], zeros: [1, 1, 1]
        # Internal ones are ones[1] and ones[2] (size 1 each).
        # Internal zeros are zeros[1] (size 1).
        # In example 4, we chose "010" (which corresponds to '1' block of size 1 and '0' block of size 1? Wait).
        # Let's re-read Example 4:
        # s = "01010" -> t = "1010101"
        # Choose "010", convert "1010101" -> "1000101" -> "1111101".
        # Here we removed a '1' block and added a '0' block.
        # Can we pick *any* internal '1' block and *any* internal '0' block?
        # Let's check if we want to maximize L2 - L1.
        # Maximize (L2 - L1) over all internal '1' blocks L1 and internal '0' blocks L2.
        # Wait, is it just max(L2) - min(L1)? Since we can pick *any* valid L1 and *any* valid L2 independently,
        # to maximize L2 - L1, we should pick the maximum possible L2 and the minimum possible L1!
        # Let's verify with Example 4:
        # internal ones: [1, 1]. min L1 = 1.
        # internal zeros: [1]. max L2 = 1.
        # Net change: 1 - 1 = 0.
        # Original ones = sum([1, 1, 1, 1]) - 2 = 2. Wait, s = "01010", active sections = 2 ('1' at index 1 and index 3).
        # Total ones in t without augmented = 2.
        # With net change 0, final = 2? But Example 4 output is 4!
        # Why is Example 4 output 4?
        # Let's trace Example 4: s = "01010".
        # t = "1" + "01010" + "1" = "1010101".
        # Choose "010" (indices 1 to 3: '010').
        # Convert '1's surrounded by '0's to '0': the '1' at index 2 is surrounded by '0's (at index 1 and 3).
        # Wait! In "1010101", the '1' at index 2 is surrounded by '0's at index 1 and 3.
        # We convert it to '0' -> "1000101".
        # Then convert a contiguous block of '0's surrounded by '1's to '1'.
        # The '0's from index 1 to 3 ("000") are now surrounded by '1's (at index 0 and 4)!
        # So we convert "000" to "111" -> "1111101".
        # Without augmentation: "11110" -> 4 active sections!
        # Ah! The trade is on a *single* chosen contiguous block of the original string (or substring),
        # where we first turn all '1's inside it to '0', merging the surrounding '0's into a larger '0' block,
        # which then becomes surrounded by '1's, so we turn all '0's in it to '1'!
        # Let's re-read the trade definition carefully:
        # "In a trade, you:
        # - Convert a contiguous block of '1's that is surrounded by '0's to all '0's.
        # - Afterward, convert a contiguous block of '0's that is surrounded by '1's to all '1's."
        # Wait, the second step says "convert a contiguous block of '0's that is surrounded by '1's to all '1's."
        # Since the first step turned some '1's to '0's, it might have merged '0' blocks.
        # Specifically, if we pick a contiguous substring of $t$ that starts and ends with '0' (so it's a '0'-block, some '1'-blocks, and a '0'-block, etc.),
        # or more precisely, if we pick a '1' block that is surrounded by '0's, turning it to '0' merges the two adjacent '0' blocks and the '1' block into a single large '0' block.
        # This new large '0' block is now surrounded by the '1's that were originally outside it!
        # Then we turn this entire new '0' block into '1's!
        # Let's check Example 4 with this understanding:
        # t = "1 0 1 0 1 0 1"
        # Indices of blocks:
        # t[0] = '1' (augmented)
        # t[1] = '0' (len 1)
        # t[2] = '1' (len 1) -> internal '1' block
        # t[3] = '0' (len 1)
        # t[4] = '1' (len 1) -> internal '1' block
        # t[5] = '0' (len 1)
        # t[6] = '1' (augmented)
        # If we pick the internal '1' block at t[2] (size 1), it is surrounded by '0' at t[1] and t[3].
        # We turn it to '0'. Now the region from t[1] to t[3] becomes all '0's of length 1 + 1 + 1 = 3.
        # This '0' block of length 3 is now surrounded by the '1' at t[0] and the '1' at t[4].
        # Then we turn this '0' block of length 3 into '1's!
        # So the new string becomes: '1' + ('1'*3) + '1' + '0' + '1' = "1111101".
        # Without augmentation: "11110" -> 4 active sections.
        # What was the net change?
        # We started with ones: sum of all ones = 5 (including augmented).
        # Wait, original ones in s = "01010" -> 2 ones.
        # Final ones without augmentation = 4.
        # Net gain = 4 - 2 = 2.
        # Let's see: the '1' block we removed had length $L_{1} = 1$.
        # The '0' block that was combined (left '0' + removed '1' + right '0') had length $Z_{left} + L_1 + Z_{right}$.
        # We turned this entire combined '0' block into '1's.
        # So we *lost* the '1' block of size $L_1$, and we *gained* $Z_{left} + L_1 + Z_{right}$ ones!
        # Net gain = $(Z_{left} + L_1 + Z_{right}) - L_1 = Z_{left} + Z_{right}?!$
        # Wait! If we gain $Z_{left} + L_1 + Z_{right}$ and lose $L_1$, the net gain is $Z_{left} + Z_{right}$?
        # Let's check Example 4:
        # $Z_{left}$ (left of t[2]) is zeros[0] = 1.
        # $Z_{right}$ (right of t[2]) is zeros[1] = 1.
        # Net gain = $1 + 1 = 2$.
        # Original active = 2. Final active = 2 + 2 = 4! Matches!

        # Let's test Example 3: s = "1000100" -> t = "1 1 000 1 00 1"
        # blocks of t:
        # '1': 2 (augmented 1 + s's first 1? Wait, s = "1000100", so t = '1' + "1000100" + '1' = "110001001")
        # Let's list blocks of t for "110001001":
        # 1. '1': 2 (augmented '1' + s[0])
        # 2. '0': 3
        # 3. '1': 1
        # 4. '0': 2
        # 5. '1': 1 (s[-1] + augmented '1') -> wait, last char of s is '0', so t ends with '0' then augmented '1'.
        # Let's do it properly by constructing t and finding blocks.

        blocks = []
        i = 0
        while i < len(t):
            char = t[i]
            j = i
            while j < len(t) and t[j] == char:
                j += 1
            blocks.append((char, j - i))
            i = j

        # blocks alternate '1', '0', '1', '0', ...
        # Since t starts with '1' and ends with '1', blocks always start with '1' and end with '1'.
        # Internal '1' blocks are at indices 2, 4, 6, ... (0-indexed, where 0 is the first '1' block).
        # Specifically, block indices:
        # 0: '1' (augmented/start)
        # 1: '0' (zeros[0])
        # 2: '1' (ones[1]) -> first internal '1' block
        # 3: '0' (zeros[1])
        # ...

        # Let's extract list of '1' block lengths and '0' block lengths.
        ones_lens = [b[1] for b in blocks if b[0] == '1']
        zeros_lens = [b[1] for b in blocks if b[0] == '0']

        base_active = sum(ones_lens) - 2

        max_active = base_active

        # There are k internal '1' blocks.
        # An internal '1' block is at index `i` in `ones_lens`, where 1 <= i < len(ones_lens) - 1.
        # Its surrounding '0' blocks in `zeros_lens` are at index `i-1` (left) and `i` (right).
        # Net gain if we remove internal '1' block `i`:
        # zeros_lens[i-1] + zeros_lens[i]

        # Wait, can we choose *any* internal '1' block?
        # Yes, we want to maximize `zeros_lens[i-1] + zeros_lens[i]` over all valid internal '1' blocks `i`.

        max_gain = 0
        num_internal_ones = len(ones_lens) - 2
        for i in range(1, len(ones_lens) - 1):
            gain = zeros_lens[i-1] + zeros_lens[i]
            if gain > max_gain:
                max_gain = gain

        return base_active + max_gain
