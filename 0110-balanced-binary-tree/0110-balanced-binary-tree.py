# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        
        l , b = self.balance(root)

        return b
    
    def balance(self, root):
        if not root:
            return 0, True
        
        l , b = self.balance(root.left)
        if not b:
            return 0 , False
            
        r , b2 = self.balance(root.right)

        if not b or not b2:
            return 0 , False
        
        if abs(l - r) > 1:
            return 0 , False
        
        return max(l, r) + 1, True