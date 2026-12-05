class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # bottom-up, let's define the meaning of each cell in the array is the min cost to reach the cell.
        n = len(cost)
        dp = [0] * (n+1)
        # dp[0] = cost[0]
        # dp[1] = min(dp[0], cost[1])
        for i in range(2, n+1):
            dp[i] = min(dp[i-2]+cost[i-2], dp[i-1]+cost[i-1])
        return dp[n]