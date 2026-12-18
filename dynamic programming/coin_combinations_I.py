# TLE for a few cases but works for others. Need to optimize further.

n, x = map(int, input().split())
c_arr = list(map(int, input().split()))

dp = [0] * (x+1)
dp[0] = 1

for i in range(1, x+1):
    for c in c_arr:
        if i-c >= 0:
            dp[i] = (dp[i] + dp[i-c]) % (10**9 + 7)

print(dp[x])