import heapq

class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda x: x[0])

        available_rooms = list(range(n))
        heapq.heapify(available_rooms)

        ongoing_meetings = []
        meeting_count = [0] * n

        for start, end in meetings:
            duration = end - start

            while ongoing_meetings and ongoing_meetings[0][0] <= start:
                _, room = heapq.heappop(ongoing_meetings)
                heapq.heappush(available_rooms, room)

            if available_rooms:
                room = heapq.heappop(available_rooms)
                heapq.heappush(ongoing_meetings, (end, room))
                meeting_count[room] += 1
            else:
                avail_time, room = heapq.heappop(ongoing_meetings)
                new_end = avail_time + duration
                heapq.heappush(ongoing_meetings, (new_end, room))
                meeting_count[room] += 1

        max_meetings = max(meeting_count)
        for i in range(n):
            if meeting_count[i] == max_meetings:
                return i

        return 0
