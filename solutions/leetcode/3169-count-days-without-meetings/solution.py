from typing import List

class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        meetings.sort(key=lambda x: x[0])

        merged_meetings = []
        for meeting in meetings:
            if not merged_meetings or merged_meetings[-1][1] < meeting[0]:
                merged_meetings.append(meeting)
            else:
                merged_meetings[-1][1] = max(merged_meetings[-1][1], meeting[1])

        meeting_days = 0
        for start, end in merged_meetings:
            meeting_days += (end - start + 1)

        return days - meeting_days
