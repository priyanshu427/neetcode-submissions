# You are given an array of integers stones where stones[i] represents the weight of the ith stone.We want to run a simulation on the stones as follows: At each step we choose the two heaviest stones, with weights x and y (x <= y), and smash them together . If x == y, both stones are destroyed. If x < y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x.


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-x for x in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            x = -heapq.heappop(max_heap)
            y = -heapq.heappop(max_heap)

            if x == y:
                continue
            else:
                heapq.heappush(max_heap, -(x - y))

        return -max_heap[0] if len(max_heap) == 1 else 0


# Pattern: Max-Heap Simulation (Negated Values in heapq)
# Time: O(n log n) (O(n) heapify + up to n-1 iterations of 2 pops & 1 push at O(log n) each)
# Space: O(n) for the heap