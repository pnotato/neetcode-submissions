class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # minheap with K largest integers
        self.minHeap, self.k = nums, k
        heapq.heapify(self.minHeap)
        
        # say if we're looking for top 3 (k = 3), any values smaller than the top 3 
        # will never be returned since we do not remove values. As such
        while len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)

        # in case we have less than k elements
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
            
        return self.minHeap[0]
