class Solution:
    def dfs(self, n, i, cache):
        if i >= n:
            return i == n
        if cache[i] != -1:
            return cache[i]
        cache[i] = self.dfs(n, i+1, cache)+self.dfs(n, i+2, cache)
        return cache[i]
    def climbStairs(self, n: int) -> int:
        # dynamic programming
        # we can count it recursively but it would much less inefficient
        # the better way is memorization
        # example: 3
        # output: 3
        # example 4
        # output: cs(3) + cs(2) = 5
        cache = [-1] * n
        return self.dfs(n, 0, cache)
