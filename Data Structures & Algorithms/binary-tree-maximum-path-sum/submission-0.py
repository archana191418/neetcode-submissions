from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        def dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            # Compute max path sum from left and right children; ignore negative paths
            left_max = max(dfs(node.left), 0)
            right_max = max(dfs(node.right), 0)

            # Update global max assuming the path splits at the current node
            res[0] = max(res[0], node.val + left_max + right_max)

            # Return max single-branch sum that can extend upward to the parent
            return node.val + max(left_max, right_max)

        dfs(root)
        return res[0]
