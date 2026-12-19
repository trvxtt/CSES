def digits(n):
    dgts = []
    while n > 0:
        dgts.append(n % 10)
        n //= 10
    return dgts

n = int(input())

dp = [float('inf')] * (n+1)

for i in range(1, 10):
    if i <= n:
        dp[i] = 1

for i in range(10, n+1):
    dp[i] = min(dp[i-d] for d in digits(i)) + 1

print(dp[n])
