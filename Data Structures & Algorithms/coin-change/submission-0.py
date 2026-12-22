class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        # coins
        # amount
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for coin in coins:
            for a in range(1, amount + 1):
                if a - coin >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - coin])

        return dp[amount] if dp[amount] != amount + 1 else -1
