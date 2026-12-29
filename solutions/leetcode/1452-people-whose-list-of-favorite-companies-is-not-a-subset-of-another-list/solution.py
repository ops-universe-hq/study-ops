class Solution:
    def peopleIndexes(self,favoriteCompanies):
        sets=list(map(set,favoriteCompanies))
        return [i for i,a in enumerate(sets) if not any(a<b for b in sets)]
