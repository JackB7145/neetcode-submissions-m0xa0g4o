class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        n = len(grid)
        vals = {v for row in grid for v in row}
        if len(vals) == 1:
            return Node(grid[0][0] == 1, True)

        h = n // 2
        node = Node(True, False)
        node.topLeft     = self.construct([row[:h] for row in grid[:h]])
        node.topRight    = self.construct([row[h:] for row in grid[:h]])
        node.bottomLeft  = self.construct([row[:h] for row in grid[h:]])
        node.bottomRight = self.construct([row[h:] for row in grid[h:]])
        return node