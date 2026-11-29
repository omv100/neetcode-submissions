class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for i in stones:
            heapq.heappush(heap, -i)
        while len(heap) > 1:
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)
            if second < first:
                heapq.heappush(heap, -(first-second))
        if heap:
            return -heapq.heappop(heap)
        else:
            return 0

        