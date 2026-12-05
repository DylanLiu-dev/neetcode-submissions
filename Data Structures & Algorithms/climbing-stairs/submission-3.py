class Solution:
    def climbStairs(self, n: int) -> int:
        # dynamic programming
        # we can count it recursively but it would much less inefficient
        # the better way is memorization
        # example: 3
        # output: 3
        # example 4
        # output: cs(3) + cs(2) = 5
        # space optimized: because we only need the last two result to compute the next Solution
        # we can only use two variables to store the value
        if n <= 2:
            return n
        first, second = 1, 2
        for i in range(3, n+1):
            if i % 2 == 1:
                first = first + second
            else:
                second = first + second
        return first if n%2==1 else second
