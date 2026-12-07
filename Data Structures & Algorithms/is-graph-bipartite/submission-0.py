class Solution:
    def dfs(self, current_node, visited, graph, color):
        visited[current_node] = color
        for adjNode in graph[current_node]:
            if visited[adjNode] != -1:
                if visited[adjNode] == color:
                    return False
            else:
                ans = self.dfs(adjNode, visited, graph, 1 - color)
                if not ans:
                    return False
        return True

    def isBipartite(self, graph: list[list[int]]) -> bool:
        total_nodes = len(graph)
        visited = [-1] * total_nodes

        for index in range(total_nodes):
            if visited[index] == -1:
                ans = self.dfs(index, visited, graph, 0)
            if not ans:
                return False

        return True
