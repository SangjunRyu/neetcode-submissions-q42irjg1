# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        cnt = 0
        if root.left:
            cnt = max(cnt, self.maxDepth(root.left))
        if root.right:
            cnt = max(cnt, self.maxDepth(root.right))
        
        return cnt+1