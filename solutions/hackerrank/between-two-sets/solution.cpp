#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>

int gcd(int a, int b) {
    while (b != 0) {
        int remainder = a % b;
        a = b;
        b = remainder;
    }
    return a;
}

int getTotalX(const std::vector<int>& a, const std::vector<int>& b) {
    int upper = 0;
    for (int value : b) upper = gcd(upper, value);

    int step = 1;
    for (int value : a) {
        const long long next = 1LL * (step / gcd(step, value)) * value;
        if (next > upper) return 0;
        step = static_cast<int>(next);
    }

    int count = 0;
    for (int candidate = step; candidate <= upper; candidate += step) {
        if (upper % candidate == 0) ++count;
    }
    return count;
}

int main() {
    int n, m;
    std::cin >> n >> m;
    std::vector<int> a(n), b(m);
    for (int& value : a) std::cin >> value;
    for (int& value : b) std::cin >> value;
    std::ofstream output(std::getenv("OUTPUT_PATH"));
    output << getTotalX(a, b) << '\n';
}
