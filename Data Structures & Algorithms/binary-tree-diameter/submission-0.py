# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
            
        self.cnt = 0

        def dfs(root):
            if root is None:
                return 0

            left = 0
            right = 0

            if root.left:
                left = dfs(root.left)

            if root.right:
                right = dfs(root.right)

            self.cnt = max(self.cnt, left + right)

            return max(left, right) + 1

        dfs(root)

        return self.cnt