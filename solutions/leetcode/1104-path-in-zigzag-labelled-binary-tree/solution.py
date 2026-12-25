class Solution:
    def pathInZigZagTree(self, label: int) -> list[int]:
        import math

        # Find the row of the label (1-indexed)
        row = int(math.log2(label)) + 1

        path = []

        while label > 0:
            path.append(label)
            # Find the minimum and maximum label in the current row
            min_val = 1 << (row - 1)
            max_val = (1 << row) - 1

            # Mirror the label in the current row to get its standard binary tree counterpart,
            # then find its parent by integer division by 2, and then mirror it back for the previous row.
            # Mirror formula: mirrored = min_val + max_val - label
            # Parent in standard tree: parent = mirrored // 2
            # Mirror back to zigzag tree row: parent_zigzag = min_val_prev + max_val_prev - parent
            # Simplifying: parent_zigzag = (min_val + max_val - label) // 2 ... wait,
            # The parent's row is row - 1.
            # Min and max of row - 1 are min_val // 2 and min_val - 1.
            # So max_val_prev + min_val_prev = min_val - 1 + min_val // 2 = (3 * min_val // 2) - 1 ?
            # Actually, standard formula for zigzag tree parent of `label` at `row`:
            # parent = min_val + max_val - label // 2
            # Let's derive:
            # mirrored = min_val + max_val - label
            # parent_std = mirrored // 2
            # min_prev = min_val // 2
            # max_prev = min_val - 1
            # parent_zigzag = min_prev + max_prev - parent_std = (min_val // 2) + (min_val - 1) - parent_std
            # = (3 * min_val // 2) - 1 - (min_val + max_val - label) // 2
            # Since max_val = 2 * min_val - 1, 3 * min_val // 2 - 1 ...
            # Easier way:
            # In a standard tree, the parent is label // 2.
            # In zigzag, because rows are reversed alternately,
            # the parent of label at row `r` is `min_val + max_val - label` divided by 2.
            # Wait, min_val + max_val - label gives the symmetric node in the *same* row.
            # Dividing by 2 gives its parent in the standard tree (which is in row r-1).
            # Since row r-1 is also reversed relative to row r, the node at `parent_std` is already in the correct zigzag encoding for row r-1!
            # Let's check with Example 1: label = 14, row = 4.
            # min_val = 8, max_val = 15.
            # mirrored = 8 + 15 - 14 = 9.
            # parent = 9 // 2 = 4. (Row 3, which is left-to-right, so 4 is correct).
            # Next, label = 4, row = 3.
            # min_val = 4, max_val = 7.
            # mirrored = 4 + 7 - 4 = 7.
            # parent = 7 // 2 = 3. (Row 2, right-to-left, 3 is correct).
            # Next, label = 3, row = 2.
            # min_val = 2, max_val = 3.
            # mirrored = 2 + 3 - 3 = 2.
            # parent = 2 // 2 = 1. (Row 1, left-to-right, 1 is correct).

            label = (min_val + max_val - label) // 2
            row -= 1

        return path[::-1]
