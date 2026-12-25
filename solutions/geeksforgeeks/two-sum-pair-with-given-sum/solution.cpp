class Solution {
public:
    bool twoSum(std::vector<int>& arr, int target) {
        std::unordered_set<long long> seen;
        for (int value : arr) {
            const long long complement = static_cast<long long>(target) - value;
            if (seen.count(complement)) return true;
            seen.insert(value);
        }
        return false;
    }
};
