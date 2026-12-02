# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        arr = []
        def smallestDFS(node):
            if not node:
                return 0

            minVal = 1

            smallestDFS(node.left)
            arr.append(node.val)
            smallestDFS(node.right)

        smallestDFS(root)
        arr.sort()
        return arr[k - 1]