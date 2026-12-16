class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def distance_to_origin(point:List[int]):
            x, y = point[0], point[1]
            return math.sqrt((x**2 + y**2))
        min_heap = []
        for p in points:
            min_heap.append((distance_to_origin(p), p))
        heapq.heapify(min_heap)
        res = []
        for _ in range(k):
            res.append(heapq.heappop(min_heap)[1])
        return res
        