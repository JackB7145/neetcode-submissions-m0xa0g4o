# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = -10e9

        def dfs(curr):
            nonlocal res
            if not curr:
                return 0

            left = dfs(curr.left)
            right = dfs(curr.right)

            res = max(curr.val+left+right, curr.val+left, curr.val+right, curr.val, res)
            return curr.val + max(left, right, 0)

        dfs(root)
        return res