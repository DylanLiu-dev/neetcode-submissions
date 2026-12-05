class Solution:
    def countBits(self, n: int) -> List[int]:
       # 4  100
       # 5  101
       # 6  110
       # 7  111
       # 8 1000
        dp = [0]*(n+1)
        offset = 1
        for i in range(1, n+1):
            if offset * 2 == i:
                offset = i
            dp[i] = 1 + dp[i-offset]
        return dp