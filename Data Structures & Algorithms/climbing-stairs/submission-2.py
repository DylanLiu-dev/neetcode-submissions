class Solution:
    def climbStairs(self, n: int) -> int:
        # dynamic programming
        # we can count it recursively but it would much less inefficient
        # the better way is memorization
        # example: 3
        # output: 3
        # example 4
        # output: cs(3) + cs(2) = 5
        if n <= 2:
            return n
        dp = [0] * (n+1)
        dp[1], dp[2] = 1, 2
        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]
