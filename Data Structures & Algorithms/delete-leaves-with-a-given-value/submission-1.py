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
                return

            delete(curr.left)
            delete(curr.right)
            
            if curr.left and curr.left.val == target and not curr.left.left and not curr.left.right:
                curr.left = None
            
            if curr.right and curr.right.val == target and not curr.right.left and not curr.right.right:
                curr.right = None

            

            
            

        delete(root)
        if not root.left and not root.right and root.val == target:
            return None
        
        return root
