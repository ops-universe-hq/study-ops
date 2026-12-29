class Solution:
    def maximumEnergy(self, energy, k):
        for i in reversed(range(len(energy)-k)):
            energy[i] += energy[i+k]
        return max(energy)
