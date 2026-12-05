class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        sm = 0
        for i in range(n+1):
            sm += i
        for num in nums:
            sm -= num
        return sm