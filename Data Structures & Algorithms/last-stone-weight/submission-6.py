class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-weight for weight in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            heaviest_stone = -heapq.heappop(maxHeap)
            heaviest_stone_2 = -heapq.heappop(maxHeap)
            weight_diff = heaviest_stone - heaviest_stone_2

            if weight_diff > 0:
                heapq.heappush(maxHeap, -weight_diff)
  
        return -maxHeap[0] if maxHeap else 0
            