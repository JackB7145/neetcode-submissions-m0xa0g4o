# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def dfs(curr):
            if curr.val < val:
                if not curr.right:
                    curr.right = TreeNode(val)
                else:
                    dfs(curr.right)
            else:
                if not curr.left:
                    curr.left = TreeNode(val)
                else:
                    dfs(curr.left)

        if not root:
            return TreeNode(val)
        dfs(root)
        return root