from collections import defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for source, target, time in times:
            graph[source].append((target, time))
        
        heap = []
        visited = set()

        heapq.heappush(heap, (0, k))

        while heap:
            time_so_far, cur_pos = heapq.heappop(heap)
            if cur_pos in visited:
                continue
            visited.add(cur_pos)
            if len(visited) == n:
                return time_so_far
            for nei, added_time in graph[cur_pos]:
                new_time = time_so_far + added_time
                heapq.heappush(heap, (new_time, nei))
        
        return -1


