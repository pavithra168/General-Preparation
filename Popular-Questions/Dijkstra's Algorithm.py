#Given a weighted undirected graph and a source vertex src. We need to find the shortest path distances from the source vertex to all other vertices in the graph.

import heapq

class Solution:
    def dijkstra(self, adj: list[list[list[int]]], src: int) -> list[int]:
        V = len(adj)
        dist = [float('inf')] * V
        dist[src] = 0
        q = [(0, src)]

        while q:
            d, u = heapq.heappop(q)

            for v, wt in adj[u]:
                if dist[v] > d + wt:
                    dist[v] = d + wt
                    heapq.heappush(q, (dist[v], v))

        return dist
