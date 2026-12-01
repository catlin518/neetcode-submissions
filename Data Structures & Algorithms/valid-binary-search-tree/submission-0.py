# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def isValidDFS(node, lower, upper):
            if not node:
                return True
            
            if not(lower < node.val < upper):
                return False

            return(
                isValidDFS(node.left, lower, node.val)
                and
                isValidDFS(node.right, node.val, upper)    
            )

        return isValidDFS(root, float("-inf"), float("inf"))

            
