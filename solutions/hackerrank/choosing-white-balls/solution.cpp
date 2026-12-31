#include <algorithm>
#include <cstdio>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

const int DENSE = 22;                    // rows up to this length use a table
int stopLen;                             // row length once all k operations are done
vector<vector<double>> table_;
unordered_map<unsigned, double> longRows; // key has a leading 1 to mark the length

double best(unsigned mask, int len) {
    if (len == stopLen) return 0.0;

    if (len <= DENSE) {
        double v = table_[len][mask];
        if (v >= 0) return v;
    } else {
        auto it = longRows.find(mask | (1u << len));
        if (it != longRows.end()) return it->second;
    }

    double gain[32];
    for (int i = 0; i < len; i++) {
        unsigned rest = ((mask >> (i + 1)) << i) | (mask & ((1u << i) - 1));
        gain[i] = ((mask >> i) & 1) + best(rest, len - 1);
    }

    double total = 0;
    for (int i = 0; i < len; i++) total += max(gain[i], gain[len - 1 - i]);
    double result = total / len;

    if (len <= DENSE) table_[len][mask] = result;
    else longRows[mask | (1u << len)] = result;
    return result;
}

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;

    stopLen = n - k;
    table_.resize(DENSE + 1);
    for (int len = 0; len <= min(n, DENSE); len++)
        table_[len].assign(1u << len, -1.0);

    unsigned start = 0;
    for (char c : s) start = start * 2 + (c == 'W');

    printf("%.10f\n", best(start, n));
}
