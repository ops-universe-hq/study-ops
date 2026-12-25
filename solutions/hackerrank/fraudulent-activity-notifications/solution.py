def activityNotifications(expenditure, d):
    frequencies = [0] * 201
    for amount in expenditure[:d]:
        frequencies[amount] += 1

    notifications = 0
    for day in range(d, len(expenditure)):
        lower_rank = (d + 1) // 2
        upper_rank = (d + 2) // 2
        cumulative = 0
        lower = upper = 0
        found_lower = False
        for amount, frequency in enumerate(frequencies):
            cumulative += frequency
            if not found_lower and cumulative >= lower_rank:
                lower = amount
                found_lower = True
            if cumulative >= upper_rank:
                upper = amount
                break
        if expenditure[day] >= lower + upper:
            notifications += 1
        frequencies[expenditure[day - d]] -= 1
        frequencies[expenditure[day]] += 1
    return notifications

if __name__ == '__main__':
    import os
    n, d = map(int, input().rstrip().split())
    expenditure = list(map(int, input().rstrip().split()))
    result = activityNotifications(expenditure, d)
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(result) + '\n')
