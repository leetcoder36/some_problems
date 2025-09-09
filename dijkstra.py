from __future__ import annotations
from typing import Optional, Iterable, Union
from collections import defaultdict
import pprint
import heapq


class Node:
    def __init__(self, val: Optional[int] = None):
        self.val = val

    def __str__(self):
        return f"Node({self.val})"
    
    def __repr__(self):
        return self.__str__()
    
    def __lt__(self, other: Node):
        return self.val < other.val


class Graph:
    def __init__(self):
        self.nodes = set()
        self.edges = []
        self.node_count = 0
        self.edge_count = 0
        self.adj = defaultdict(set)

    def add_node(self, node: Node):
        self.nodes.add(node)
        self.node_count += 1

    def add_nodes_from(self, nodes: Iterable[Node]):
        for node in nodes:
            self.add_node(node)

    def get_nodes(self):
        return sorted([n.val for n in self.nodes])
    
    def get_edges(self):
        return sorted([(e[0].val, e[1].val) for e in self.edges], key=lambda x: x[0])

    def add_edge(self, n1: Node, n2: Node, weight: Union[int, float]):

        weight = float(weight)

        if (n2, weight) in self.adj[n1] or (n1, weight) in self.adj[n2]:
            print(f"Edge of weight {weight} between {n1} and {n2} already exists!")

        self.adj[n1].add((n2, weight))
        self.adj[n2].add((n1, weight))

        self.edges.append((n1, n2))
        self.edge_count += 1

    def add_edges_from(self, edges: Iterable[dict]):
        for edge in edges:
            self.add_edge(edge["from"], edge["to"], edge["weight"])


class PriorityQueue:
    def __init__(self):
        self.heap = []
        self.removed = set()

    def push(self, item):
        heapq.heappush(self.heap, item)

    def pop(self):
        while self.heap[0] in self.removed:
            discarded_item = heapq.heappop(self.heap)
            self.removed.remove(discarded_item)
            
        item = heapq.heappop(self.heap)
        return item

    def mark_removed(self, item):
        self.removed.add(item)

    def isEmpty(self):
        return len(self.heap) == 0 or len(self.heap) == len(self.removed)
    

def dijkstra(root: Node, graph: Graph):
    if root not in graph.nodes:
        raise ValueError("Root node not found in provided graph")

    pq = PriorityQueue()
    dist = {}
    prev = {}

    pq.push((0, root))
    dist[root] = 0
    prev[root] = None
    for node in graph.nodes:
        if node is not root:
            pq.push((float("inf"), node))
            dist[node] = float("inf")

    while not pq.isEmpty():
        _, cur = pq.pop()
        dist_cur = dist[cur]

        for adjacency in graph.adj[cur]:
            neighbor = adjacency[0]
            weight = adjacency[1]

            if dist_cur + weight < dist[neighbor]:
                pq.mark_removed((dist[neighbor], neighbor))
                dist[neighbor] = dist_cur + weight
                pq.push((dist[neighbor], neighbor))
                prev[neighbor] = cur

    res = {}
    for node, distance in dist.items():
        if distance < float("inf"):
            path = [node]
            previous = prev[node]

            while previous:
                path.append(previous)
                previous = prev[previous]


            path.reverse()

            res[node] = {
                "path": path,
                "distance": distance
            }

    return res

if __name__ == "__main__":
    graph = Graph()
    
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)

    graph.add_nodes_from([n1, n2, n3])
    
    edges = [
        {
            "from": n1,
            "to": n2,
            "weight": 7
        },
        {
            "from": n2,
            "to": n3,
            "weight": 1
        },
        {
            "from": n3,
            "to": n1,
            "weight": 5
        }
    ]
    
    graph.add_edges_from(edges)

    shortest_paths = dijkstra(n1, graph)
    pprint.pprint(shortest_paths)
