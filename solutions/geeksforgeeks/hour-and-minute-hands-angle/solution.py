class Solution:
    def getAngle(self, s: str) -> float:
        parts = s.split(":")
        h = int(parts[0])
        m = int(parts[1])

        h = h % 12

        # Calculate the positions of the hands from 12 o'clock
        minute_angle = m * 6.0
        hour_angle = (h * 30.0) + (m * 0.5)

        angle = abs(hour_angle - minute_angle)

        if angle > 180.0:
            angle = 360.0 - angle

        return angle
