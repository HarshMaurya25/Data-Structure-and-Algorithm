# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        ans = float('-inf')

        def solution(node):
            nonlocal ans
            if not node:
                return 0
            
            left = solution(node.left)
            right = solution(node.right)

            ans = max(ans, max(left, right) + node.val , left + right + node.val)

            return max(max(left, right) + node.val, 0)

        solution(root)

        return ans 

        