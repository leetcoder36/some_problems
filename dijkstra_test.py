import networkx as nx
import random
from dijkstra import Graph, Node, dijkstra
import pprint


def random_nx_graph() -> nx.Graph:
    # Create a random graph (Erdős–Rényi model)
    n = random.randint(10, 100)  # number of nodes
    p = 0.3  # probability of edge creation
    G = nx.erdos_renyi_graph(n, p)

    # Assign random weights to edges
    for u, v in G.edges():
        G[u][v]['weight'] = random.randint(1, 10)  # weight between 1 and 10

    return G


def copy_nx_graph(nx_graph: nx.Graph) -> Graph:
    graph = Graph()

    created_nodes = {}
    for integer_node_val in nx_graph.nodes:
        node_copy = Node(integer_node_val)
        created_nodes[integer_node_val] = node_copy
        graph.add_node(node_copy)

    for u, v in nx_graph.edges():
        n1 = created_nodes[u]
        n2 = created_nodes[v]
        graph.add_edge(n1, n2, nx_graph[u][v]["weight"])

    return graph


def test_graph_copy():
    for _ in range(1000):
        nx_graph = random_nx_graph()
        our_graph = copy_nx_graph(nx_graph)
        
        assert list(nx_graph.nodes) == our_graph.get_nodes()
        assert list(nx_graph.edges) == our_graph.get_edges()

    print("Great success!!")


def dijkstra_output_to_nx_format(dijkstra_output: dict):
    distances = {}
    shortest_paths = {}
    for node, path_info in dijkstra_output.items():
        distances[node.val] = int(path_info["distance"]) if int(path_info["distance"]) == path_info["distance"] else path_info["distance"]
        path = path_info["path"]
        path = [n.val for n in path]

        shortest_paths[node.val] = path

    return distances, shortest_paths


def test_dijkstra():
    for _ in range(10000):
        nx_graph = random_nx_graph()
        our_graph = copy_nx_graph(nx_graph)

        starting_node = random.randint(0, len(nx_graph.nodes) - 1)

        distances, shortest_paths = nx.single_source_dijkstra(nx_graph, starting_node)

        our_starting_node = sorted(list(our_graph.nodes))[starting_node]
        our_distances, our_shortest_paths = dijkstra_output_to_nx_format(dijkstra(our_starting_node, our_graph))

        assert distances == our_distances

if __name__ == "__main__":
    test_dijkstra()