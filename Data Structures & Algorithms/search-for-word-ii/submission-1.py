class TrieNode:
    def __init__(self, isEnd = False):
        self.isEnd = isEnd
        self.children = {}

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()

                curr = curr.children[c]
            
            curr.isEnd = True
        
        res = []
        seen = set()
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(i, j, curr, word):
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]) or (i, j) in seen:
                return
            c = board[i][j]
            if c not in curr.children:
                return

            node = curr.children[c]
            if node.isEnd:
                res.append(word + c)
                node.isEnd = False

            seen.add((i, j))
            for dx, dy in dirs:
                dfs(i + dx, j + dy, node, word + c)
            seen.remove((i, j))

            if not node.children and not node.isEnd:
                del curr.children[c]

        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(i, j, root, "")
        
        return res
                    

