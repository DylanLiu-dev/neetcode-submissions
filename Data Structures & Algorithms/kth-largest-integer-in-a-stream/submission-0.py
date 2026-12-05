class KthLargest:
    # 1 2 5 7
    # 2 5 7
    # +6
    # 2 5 6 7
    # trim to size k
    # 5 6 7
    # return the min element 5

    def __init__(self, k: int, nums: List[int]):
       self.k = k
       self.minheap = []
       for num in nums:
            heapq.heappush(self.minheap, num)
            if len(self.minheap) > k:
                heapq.heappop(self.minheap)

    def add(self, val: int) -> int:
        heapq.heappush(self.minheap, val)
        if len(self.minheap) > self.k:
            heapq.heappop(self.minheap)
        return self.minheap[0]    
