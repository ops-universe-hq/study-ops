import bisect

class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        lights.sort()
        max_light = lights[-1]

        # Get unique remainders
        remainders = sorted(list(set(t % period for t in arrivalTime)))

        # We want to find the minimum W in [0, period] such that there is NO remainder r
        # satisfying max_light <= r < period - W.
        # Equivalently, for every remainder r, we must NOT have max_light <= r < period - W.
        # This means for every r, either r < max_light OR r >= period - W.
        # r >= period - W <=> W >= period - r.
        # So if r >= max_light, we need W >= period - r.
        # Thus, for all r >= max_light, W must be at least period - r.
        # Wait, if r < max_light, the condition r < max_light is already true, so no restriction on W from that r.
        # Therefore, min W = max(0, max((period - r) for r in remainders if r >= max_light))?
        # Let's check:
        # If r >= max_light, we need r < period - W to be FALSE.
        # r < period - W is false <=> r >= period - W <=> W >= period - r.
        # So for each r >= max_light, we need W >= period - r.
        # Hence, W must be at least max({period - r for r in remainders if r >= max_light} union {0}).

        ans = 0
        for r in remainders:
            if r >= max_light:
                ans = max(ans, period - r)

        return ans
