import sys
from bisect import bisect_left, insort

def median(s, x):
    lst = []
    for op, val in zip(s, x):
        if op == 'a':
            insort(lst, val)
            print_median(lst)
        elif op == 'r':
            idx = bisect_left(lst, val)
            if idx < len(lst) and lst[idx] == val:
                lst.pop(idx)
                print_median(lst)
            else:
                print("Wrong!")

def print_median(lst):
    n = len(lst)
    if n == 0:
        print("Wrong!")
        return
    if n % 2 == 1:
        med = lst[n // 2]
        if med == int(med):
            print(int(med))
        else:
            print(med)
    else:
        med = (lst[n // 2 - 1] + lst[n // 2]) / 2.0
        if med == int(med):
            print(int(med))
        else:
            print(med)

if __name__ == '__main__':
    input_data = sys.stdin.read().split()
    if not input_data:
        sys.exit()
    N = int(input_data[0])
    s = []
    x = []
    for i in range(N):
        s.append(input_data[1 + 2 * i])
        x.append(int(input_data[2 + 2 * i]))

    # Optimized approach using two heaps for HackerRank's "Median Updates"
    import heapq

    class MedianFinder:
        def __init__(self):
            self.small = []  # max-heap, stored as negative values
            self.large = []  # min-heap
            self.counts = {} # frequency map of elements to handle removals efficiently
            self.delayed_small = {}
            self.delayed_large = {}
            self.size_small = 0
            self.size_large = 0

        def prune_small(self):
            while self.small and -self.small[0] in self.delayed_small:
                val = -self.small[0]
                self.delayed_small[val] -= 1
                if self.delayed_small[val] == 0:
                    del self.delayed_small[val]
                heapq.heappop(self.small)

        def prune_large(self):
            while self.large and self.large[0] in self.delayed_large:
                val = self.large[0]
                self.delayed_large[val] -= 1
                if self.delayed_large[val] == 0:
                    del self.delayed_large[val]
                heapq.heappop(self.large)

        def add(self, num):
            self.counts[num] = self.counts.get(num, 0) + 1
            if not self.small or num <= -self.small[0]:
                heapq.heappush(self.small, -num)
                self.size_small += 1
            else:
                heapq.heappush(self.large, num)
                self.size_large += 1
            self.balance()

        def remove(self, num):
            if self.counts.get(num, 0) == 0:
                return False
            self.counts[num] -= 1
            if self.counts[num] == 0:
                del self.counts[num]

            self.prune_small()
            self.prune_large()

            if self.small and num <= -self.small[0]:
                self.delayed_small[num] = self.delayed_small.get(num, 0) + 1
                self.size_small -= 1
            else:
                self.delayed_large[num] = self.delayed_large.get(num, 0) + 1
                self.size_large -= 1
            self.balance()
            return True

        def balance(self):
            self.prune_small()
            self.prune_large()
            if self.size_small > self.size_large + 1:
                val = -heapq.heappop(self.small)
                self.size_small -= 1
                heapq.heappush(self.large, val)
                self.size_large += 1
                self.prune_small()
            elif self.size_large > self.size_small:
                val = heapq.heappop(self.large)
                self.size_large -= 1
                heapq.heappush(self.small, -val)
                self.size_small += 1
                self.prune_large()

        def find_median(self):
            self.prune_small()
            self.prune_large()
            total = self.size_small + self.size_large
            if total == 0:
                return None
            if total % 2 == 1:
                return -self.small[0]
            else:
                return (-self.small[0] + self.large[0]) / 2.0

    mf = MedianFinder()
    for op, val in zip(s, x):
        if op == 'a':
            mf.add(val)
            med = mf.find_median()
            if med is None:
                print("Wrong!")
            else:
                if med == int(med):
                    print(int(med))
                else:
                    print(med)
        elif op == 'r':
            success = mf.remove(val)
            if not success:
                print("Wrong!")
            else:
                med = mf.find_median()
                if med is None or (mf.size_small + mf.size_large == 0):
                    print("Wrong!")
                else:
                    if med == int(med):
                        print(int(med))
                    else:
                        print(med)
