# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def dfs(curr, prev, isRight):
            if not curr:
                return

            elif curr.val == key:
                newNode = curr.right if curr.right else curr.left

                if isRight:
                    prev.right = newNode
                else:
                    prev.left = newNode

                if newNode == curr.right:
                    if not curr.left:
                        return
                    prev = curr.left
                    while prev and prev.right:
                        prev = prev.right
                    prev.right = newNode.left
                    newNode.left = curr.left

            elif curr.val < key:
                dfs(curr.right, curr, True)
            
            else:
                dfs(curr.left, curr, False)

            
        dummy = TreeNode(0, root)
        dfs(root, dummy, False)
        return dummy.left
