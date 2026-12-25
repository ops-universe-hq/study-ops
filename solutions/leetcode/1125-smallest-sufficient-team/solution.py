class Solution:
    def smallestSufficientTeam(self, req_skills: list[str], people: list[list[str]]) -> list[int]:
        n = len(req_skills)
        skill_index = {skill: i for i, skill in enumerate(req_skills)}

        # dp[mask] stores the list of person indices that form the smallest team covering 'mask'
        dp = {0: []}

        for i, person_skills in enumerate(people):
            person_mask = 0
            for skill in person_skills:
                if skill in skill_index:
                    person_mask |= (1 << skill_index[skill])

            if person_mask == 0:
                continue

            for mask, team in list(dp.items()):
                new_mask = mask | person_mask
                if new_mask == mask:
                    continue
                if new_mask not in dp or len(dp[new_mask]) > len(team) + 1:
                    dp[new_mask] = team + [i]

        return dp[(1 << n) - 1]
