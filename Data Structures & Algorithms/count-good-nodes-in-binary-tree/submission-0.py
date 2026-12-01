# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def goodNode(node, maxVal):
            if not node:
                return 0


            res = 1 if node.val >= maxVal else 0
            maxVal = max(node.val, maxVal)
            res += goodNode(node.left, maxVal)
            res += goodNode(node.right, maxVal)
            return res

        
        return goodNode(root, root.val)