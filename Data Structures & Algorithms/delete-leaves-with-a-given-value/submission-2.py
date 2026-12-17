# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        def delete(curr):
            if not curr:
                return None
            curr.left = delete(curr.left)
            curr.right = delete(curr.right)
            if not curr.left and not curr.right and curr.val == target:
                return None        # "delete me"
            return curr            # "keep me"

        return delete(root)