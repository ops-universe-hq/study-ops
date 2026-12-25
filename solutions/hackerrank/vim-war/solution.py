#!/bin/python3

import math
import os
import random
import re
import sys

def vimWar(skills, requirement):
    MOD = 10**9 + 7
    M = len(requirement)

    # We want to find the number of non-empty subsets of soldiers such that the union of their skills
    # is a subset of the requirement, AND covers every skill present in the requirement.
    # Actually, the problem says: "The chosen army's skill-set must exactly match the skill-set requirement of Vim".
    # This means the union of skills must be equal to the requirement set of skills.

    req_mask = 0
    for i in range(M):
        if requirement[i] == '1':
            req_mask |= (1 << i)

    # Filter soldiers: any soldier having a skill not in the requirement cannot be part of the army,
    # because the union cannot have extra skills.
    valid_soldiers_masks = []
    for s in skills:
        mask = 0
        valid = True
        for i in range(M):
            if s[i] == '1':
                if requirement[i] == '0':
                    valid = False
                    break
                mask |= (1 << i)
        if valid:
            valid_soldiers_masks.append(mask)

    # Count frequency of each mask
    count = [0] * (1 << M)
    for mask in valid_soldiers_masks:
        count[mask] += 1

    # SOS DP (Sum Over Subsets) / Fast Zeta Transform
    # F[mask] will store the number of soldiers whose skill mask is a submask of 'mask'
    F = list(count)
    for i in range(M):
        for mask in range(1 << M):
            if (mask & (1 << i)):
                F[mask] = (F[mask] + F[mask ^ (1 << i)])

    # Now, for each mask, 2^(F[mask]) - 1 is the number of non-empty subsets of soldiers
    # whose skills are contained in 'mask'.
    # We want the number of subsets whose union is *exactly* req_mask.
    # Let g(mask) be the number of subsets whose union is *contained* in mask: g(mask) = 2^(F[mask]) - 1.
    # We want to use Inclusion-Exclusion over the submasks of req_mask, or Fast Mobius Transform.

    # Actually, we only care about submasks of req_mask.
    # Let's compute g(mask) for all submasks of req_mask.
    # Wait, F[mask] already gives the count of soldiers contained in mask.
    # So for any submask of req_mask, g(mask) = pow(2, F[mask], MOD) - 1.

    # To find the exact match for req_mask, we apply Mobius inversion on the Boolean lattice of submasks of req_mask.
    # h(req_mask) = sum_{submask <= req_mask} (-1)^{popcount(req_mask ^ submask)} * g(submask)

    # Since we only need it for req_mask, we can just iterate over all submasks of req_mask.
    # To do it efficiently, we can use SOS DP / Mobius transform on the full hypercube, or just iterate since M might be up to something?
    # Wait, what is M? The problem doesn't state M, but usually M <= 20 for these types of problems if SOS DP is used.

    ans = 0
    # Iterate over all submasks of req_mask
    submask = req_mask
    while True:
        pop_diff = bin(req_mask ^ submask).count('1')
        ways = pow(2, F[submask], MOD) - 1
        if pop_diff % 2 == 1:
            ans = (ans - ways) % MOD
        else:
            ans = (ans + ways) % MOD

        if submask == 0:
            break
        submask = (submask - 1) & req_mask

    return (ans + MOD) % MOD

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    skills = []

    for _ in range(n):
        skills_item = input()
        skills.append(skills_item)

    requirement = input()

    result = vimWar(skills, requirement)

    fptr.write(str(result) + '\n')

    fptr.close()
