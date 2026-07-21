import networkx as nx


class GraphModel:
    def __init__(self):
        self.graph = nx.Graph()
        self.positions = {}
        self.next_node_id = 0

    def add_node(self, x, y):
        node = str(self.next_node_id)
        self.next_node_id += 1

        self.graph.add_node(node)
        self.positions[node] = (x, y)

        return node

    def add_edge(self, first_node, second_node):
        if first_node == second_node:
            return False

        if self.graph.has_edge(first_node, second_node):
            return False

        self.graph.add_edge(first_node, second_node)
        return True

    def has_node(self, node):
        return self.graph.has_node(node)

    def has_edge(self, first_node, second_node):
        return self.graph.has_edge(first_node, second_node)

    def get_nodes(self):
        return list(self.graph.nodes)

    def get_edges(self):
        return list(self.graph.edges)

    def get_neighbors(self, node):
        return list(self.graph.neighbors(node))

    def get_position(self, node):
        return self.positions[node]

    def clear(self):
        self.graph.clear()
        self.positions.clear()
        self.next_node_id = 0