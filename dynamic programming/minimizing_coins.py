n, target = map(int, input().split())
arr = list(map(int, input().split()))

dp = [float('inf')] * (target + 1)
dp[0] = 0

for i in range(target+1):
    if dp[i] == float('inf'):
        continue 

    for j in arr:
        if i + j <= target:
            dp[i + j] = min(dp[i + j], dp[i] + 1)

if dp[target] == float('inf'):
    print(-1)
else:
    print(dp[target])

