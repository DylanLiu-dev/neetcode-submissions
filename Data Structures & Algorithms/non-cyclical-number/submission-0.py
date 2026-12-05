class Solution:
    def cal(self, n):
        res = 0
        while n > 0:
            tmp = n % 10
            n //= 10
            res += math.pow(tmp, 2)
        return res
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            n = self.cal(n)
            if n in seen:
                return False
            seen.add(n)
        return True