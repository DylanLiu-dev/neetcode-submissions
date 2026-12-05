class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        cur = n-1
        while cur >= 0:
            if digits[cur] < 9:
                digits[cur] += 1
                return digits
            digits[cur] = 0
            cur -= 1
        res = [1]
        return res + digits