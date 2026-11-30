def backpack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n+1):
        weight = weights[i - 1]
        value = values[i - 1]
        for w in range(capacity+1):
            dp[i][w] = dp[i-1][w]
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-weight] + value)

    return dp[n][capacity]


print(backpack([30, 20, 15], [3000, 2000, 1500], 35))

# O(nW), W - максимальная вместимость