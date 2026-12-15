# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(curr, n):
            if not curr:
                return 0
            
            res = 0
            if curr.val >= n:
                res += 1

            return res + dfs(curr.left, max(curr.val, n)) + dfs(curr.right, max(curr.val, n))
        
        if not root:
            return 0
        
        return dfs(root, -10e9)