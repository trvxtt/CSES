# converted from Python to C++ by ChatGPT

#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MOD = 1e9 + 7;
    int n, x;
    scanf("%d %d", &n, &x);

    vector<int> coins(n);
    for (int &c : coins) scanf("%d", &c);
    sort(coins.begin(), coins.end());

    vector<int> dp(x + 1, 0);
    dp[0] = 1;

    for (int i = 1; i <= x; i++) {
        for (int c : coins) {
            if (i-c >= 0) {
                dp[i] = (dp[i] + dp[i - c]) % MOD;
            }
        }
    }

    printf("%d\n", dp[x]);
    return 0;
}