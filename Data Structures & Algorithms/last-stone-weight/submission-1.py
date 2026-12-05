class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # use a maxheap to maintain the stones
        # pop two heaviest stones and crash them for each iteration
        # push back the result stone from crash to heap
        # repeat to process until the length of heap is 1
        # example: 2 3 4
        # expected: 1
        maxheap = []
        for stone in stones:
            heapq.heappush(maxheap, -stone)
        while len(maxheap) > 1:
            first = heapq.heappop(maxheap)
            second = heapq.heappop(maxheap)
            if first-second != 0:
                heapq.heappush(maxheap, first-second)
        return -maxheap[0] if len(maxheap)>0 else 0