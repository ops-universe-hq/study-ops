def climbingLeaderboard(ranked, player):
    scores = sorted(set(ranked), reverse=True)
    ranks = []
    position = len(scores) - 1
    for score in player:
        while position >= 0 and score >= scores[position]:
            position -= 1
        ranks.append(position + 2)
    return ranks


if __name__ == "__main__":
    n = int(input())
    ranked = list(map(int, input().split()))
    m = int(input())
    player = list(map(int, input().split()))
    print(*climbingLeaderboard(ranked, player), sep="\n")
