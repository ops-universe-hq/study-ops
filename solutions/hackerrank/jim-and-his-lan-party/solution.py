#!/bin/python3

import os


def lanParty(games, wires, m):
    n = len(games)
    game_comp_count = [0] * (m + 1)
    game_members_list = [[] for _ in range(m + 1)]

    for i in range(n):
        g = games[i]
        game_comp_count[g] += 1
        game_members_list[g].append(i)

    games_left = 0
    ans = [-1] * (m + 1)
    for g in range(1, m + 1):
        if game_comp_count[g] > 1:
            games_left += 1
        elif game_comp_count[g] == 1:
            ans[g] = 0

    for g in range(1, m + 1):
        if game_comp_count[g] <= 1:
            ans[g] = 0

    parent = list(range(n))

    def find(i):
        path = []
        while parent[i] != i:
            path.append(i)
            i = parent[i]
        for node in path:
            parent[node] = i
        return i

    root_games = [{games[i]} for i in range(n)]
    games_left = sum(1 for g in range(1, m + 1) if game_comp_count[g] > 1)

    for wire_idx, (u, v) in enumerate(wires, start=1):
        if games_left == 0:
            break
        u -= 1
        v -= 1
        root_u = find(u)
        root_v = find(v)
        if root_u != root_v:
            if len(root_games[root_u]) < len(root_games[root_v]):
                root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            set_u = root_games[root_u]
            set_v = root_games[root_v]
            for g in set_v:
                if g in set_u:
                    game_comp_count[g] -= 1
                    if game_comp_count[g] == 1 and ans[g] == -1:
                        ans[g] = wire_idx
                        games_left -= 1
                else:
                    set_u.add(g)
            root_games[root_v] = None

    return ans[1:]


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    m = int(first_multiple_input[1])
    q = int(first_multiple_input[2])
    games = list(map(int, input().rstrip().split()))
    wires = []
    for _ in range(q):
        wires.append(list(map(int, input().rstrip().split())))
    result = lanParty(games, wires, m)
    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')
    fptr.close()
