class Solution:
    def kthSmallest(self, ranges: list[list[int]], queries: list[int]) -> list[int]:
        if not ranges:
            return [-1] * len(queries)

        # Sort ranges by their starting points
        ranges.sort(key=lambda x: x[0])

        merged = []
        for r in ranges:
            if not merged or merged[-1][1] < r[0]:
                merged.append(r)
            else:
                merged[-1][1] = max(merged[-1][1], r[1])

        # Calculate cumulative counts of elements in merged ranges
        # To handle potential large values and fast lookup,
        # we can store tuples of (start, end, cumulative_count_before, cumulative_count_including)

        processed_ranges = []
        total_elements = 0
        for start, end in merged:
            length = end - start + 1
            processed_ranges.append((start, end, total_elements, total_elements + length))
            total_elements += length

        result = []
        for q in queries:
            if q > total_elements:
                result.append(-1)
                continue

            # Binary search to find which range contains the q-th element
            left, right = 0, len(processed_ranges) - 1
            ans = -1
            while left <= right:
                mid = (left + right) // 2
                start, end, prev_count, curr_count = processed_ranges[mid]
                if q <= curr_count:
                    ans = start + (q - prev_count - 1)
                    right = mid - 1
                else:
                    left = mid + 1
            result.append(ans)

        return result
