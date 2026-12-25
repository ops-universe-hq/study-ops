import math
import os
import random
import re
import sys
import bisect

def maximumPeople(p, x, y, r):
    towns = sorted(zip(x, p))
    n = len(towns)
    sorted_x = [t[0] for t in towns]

    events = []
    clouds = []
    for i, (cy, cr) in enumerate(zip(y, r)):
        clouds.append((cy, cr))
        start = cy - cr
        end = cy + cr
        events.append((start, 1, i))
        events.append((end + 1, -1, i))

    events.sort(key=lambda item: item.id if hasattr(item, 'id') else item[0])

    # We can just use standard sweep-line
    # Better yet, build events carefully:
    events = []
    for i, (cy, cr) in enumerate(zip(y, r)):
        events.append((cy - cr, 1, i))
        events.append((cy + cr + 1, -1, i))
    events.sort(key=lambda x: x[0])

    active_clouds = set()
    cloud_population = [0] * len(y)
    always_sunny_population = 0

    town_cloud_map = {} # town_index -> list of cloud indices
    covered_by_one = {} # cloud_index -> population it exclusively covers

    event_idx = 0
    num_events = len(events)

    for i, (tx, tp) in enumerate(towns):
        while event_idx < num_events and events[event_idx][0] <= tx:
            pos, typ, c_idx = events[event_idx]
            if typ == 1:
                active_clouds.add(c_idx)
            else:
                active_clouds.remove(c_idx)
            event_idx += 1

        if len(active_clouds) == 0:
            always_sunny_population += tp
        elif len(active_clouds) == 1:
            c_idx = list(active_clouds)[0]
            cloud_population[c_idx] += tp

    max_sunny = always_sunny_population
    if cloud_population:
        max_sunny += max(cloud_population)

    return max_sunny

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    p = list(map(int, input().rstrip().split()))

    x = list(map(int, input().rstrip().split()))

    m = int(input().strip())

    y = list(map(int, input().rstrip().split()))

    r = list(map(int, input().rstrip().split()))

    result = maximumPeople(p, x, y, r)

    fptr.write(str(result) + '\n')

    fptr.close()
