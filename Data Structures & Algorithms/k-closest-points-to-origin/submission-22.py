class Solution:
    def get_distance(self, point) -> float:
        x, y = point[0], point[1]
        return x**2 + y**2

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        closests = []
        heapq.heapify(closests)

        for point in points:
            curr_dist = self.get_distance(point)
            
            heapq.heappush(closests, (-curr_dist, point))
            if len(closests) > k:
                heapq.heappop(closests)

        return [closest[1] for closest in closests]