# Project 2: USI Pathfinder - starter.
#
# Complete Graph, dijkstra, and campus_route below. See
# Project 2 USI Pathfinder.pdf for the assignment requirements.

import heapq
from typing import Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    # Weighted, undirected graph as an adjacency list.

    def __init__(self):
        self.adjacency = {}
        # Keep closed pairs separate so reopening an edge restores access
        # without rebuilding the adjacency list.
        self.closed_edges = set()

    def add_node(self, node):
        if node not in self.adjacency:
            self.adjacency[node] = {}
        #adds a node to the graph if it doesn't already exist.

    def add_edge(self, a, b, weight):
        # Add an undirected edge in both directions.
        if weight < 0:
            raise ValueError("edge weights must be nonnegative")
        self.add_node(a)
        self.add_node(b)
        self.adjacency[a][b] = weight
        self.adjacency[b][a] = weight

    def close_edge(self, a, b):
        # Mark the edge between a and b as closed (does not remove it from adjacency).
        self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a, b):
        # Reopen the connection between a and b.
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node):
        # Return (neighbor, weight) pairs for edges that are currently open.
        return [
            (neighbor, weight)
            for neighbor, weight in self.adjacency.get(node, {}).items()
            if frozenset((node, neighbor)) not in self.closed_edges
        ]

def dijkstra(graph, start, end):
    # Dijkstra's algorithm using a min-priority queue (heapq). Return
    # (total_travel_time, ordered_path) or None if `end` is unreachable
    # from `start`. Must skip stale priority-queue entries - a popped
    # distance that no longer matches the current best-known distance
    # for that node.
    if start not in graph.adjacency or end not in graph.adjacency:
        return None
    distances = {start: 0}
    previous = {}
    queue = [(0, start)]

    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances.get(node):
            continue
        if node == end:
            break
        for neighbor, weight in graph.neighbors(node):
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))

    if end not in distances:
        return None
    path = [end]
    while path[-1] != start:
        path.append(previous[path[-1]])
    path.reverse()
    return distances[end], path

def campus_route(map_graph, src, dest):
    # Primary entry point tying the graph and Dijkstra together. Given
    # the current state of `map_graph` (including any active closures),
    # return the shortest route from `src` to `dest`.
    return dijkstra(map_graph, src, dest)
