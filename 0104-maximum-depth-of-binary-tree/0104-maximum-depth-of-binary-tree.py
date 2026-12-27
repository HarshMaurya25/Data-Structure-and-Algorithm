# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        return self.depth(root, 0)
    
    def depth(self , node , level):
        if not node:
            return level
        
        level +=1
        ans = self.depth(node.left, level)
        ans = max(ans , self.depth(node.right, level))

        return ans
        