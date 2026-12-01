class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeap = nums
        heapq.heapify(minHeap)
        # 1, 2, 3, 4, 5

        while len(minHeap) > k:
            heapq.heappop(minHeap)
        
        return heapq.heappop(minHeap)